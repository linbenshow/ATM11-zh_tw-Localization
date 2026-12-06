#!/usr/bin/env python3
"""
Phase 2 Gap Audit & Extractor for ATM-11 0.16.0-beta (MC 26.1.2 NeoForge).
Scans all mod JARs in minecraft/mods/*.jar against merged zh_tw from:
  - atm11-zh-tw-project/stage1_mods/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage3_major/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage3_minor/assets/*/lang/zh_tw.json
  - built-in JAR assets/*/lang/zh_tw.json
Splits every remaining untranslated en_us key into:
  - atm11-zh-tw-project/stage4_gaps_extract/group_a_core.json
  - atm11-zh-tw-project/stage4_gaps_extract/group_b_large.json
  - atm11-zh-tw-project/stage4_gaps_extract/chisel_missing.json
  - atm11-zh-tw-project/stage4_gaps_extract/gap_summary.json
"""

from __future__ import annotations

import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

GROUP_A_CORE_NAMESPACES = {
    "jei",
    "ftbchunks",
    "ftbquests",
    "ftblibrary",
    "ftbteams",
    "ftbessentials",
    "ftbultimine",
    "framedblocks",
    "atmcompat",
    "routers",
    "morered",
    "mcwfurnitures",
    "mcwdoors",
    "mcwroofs",
    "mcwwindows",
    "logisticsnetworks",
    "forcecraft",
    "reliquary",
    "silentgear",
    "regions_unexplored",
    "betterblockz",
    "starcatcher",
    "undergarden",
    "thaumaturge",
    "epitaphs",
    "mahoutsukai",
    "curios",
    "jade",
    "journeymap",
    "ae2",
    "refinedstorage",
    "enderio",
    "mekanism",
    "sophisticatedbackpacks",
    "sophisticatedstorage",
    "sophisticatedcore",
    "waystones",
    "allthemodium",
    "alltheores",
    "allthetweaks",
}


def safe_load_json(raw_bytes: bytes) -> dict[str, str]:
    text = raw_bytes.decode("utf-8-sig", errors="replace").strip()
    if not text:
        return {}
    data: Any = None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        cleaned = re.sub(r"^\s*//.*$", "", text, flags=re.MULTILINE)
        cleaned = re.sub(r",\s*([}\]])", r"\1", cleaned)
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError:
            pairs = re.findall(
                r'"([^"\\]*(?:\\.[^"\\]*)*)"\s*:\s*"([^"\\]*(?:\\.[^"\\]*)*)"', cleaned
            )
            data = dict(pairs)
    if not isinstance(data, dict):
        return {}
    return {str(k): str(v) for k, v in data.items() if isinstance(v, (str, int, float))}


def main() -> None:
    workspace = Path(__file__).resolve().parents[2]
    mods_dir = workspace / "minecraft" / "mods"
    proj_dir = workspace / "atm11-zh-tw-project"
    out_dir = proj_dir / "stage4_gaps_extract"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Scan all JARs in minecraft/mods/*.jar for en_us and built-in zh_tw
    ns_en: dict[str, dict[str, str]] = defaultdict(dict)
    ns_covered_keys: dict[str, set[str]] = defaultdict(set)

    lang_re = re.compile(r"^assets/([^/]+)/lang/([^/]+)\.json$", re.IGNORECASE)
    jar_files = sorted(mods_dir.glob("*.jar"))
    for jp in jar_files:
        try:
            with zipfile.ZipFile(jp, "r") as z:
                for name in z.namelist():
                    m = lang_re.match(name)
                    if not m:
                        continue
                    ns = m.group(1).lower()
                    lang = m.group(2).lower()
                    if lang == "en_us":
                        ns_en[ns].update(safe_load_json(z.read(name)))
                    elif lang == "zh_tw":
                        data = safe_load_json(z.read(name))
                        for k, v in data.items():
                            if v.strip():
                                ns_covered_keys[ns].add(k)
        except zipfile.BadZipFile:
            continue

    # 2. Merge existing generated zh_tw from stage1_mods, stage3_major, stage3_minor
    for stage_name in ("stage1_mods", "stage3_major", "stage3_minor"):
        stage_assets = proj_dir / stage_name / "assets"
        if not stage_assets.exists():
            continue
        for f in stage_assets.glob("*/lang/zh_tw.json"):
            ns = f.parts[-3].lower()
            data = safe_load_json(f.read_bytes())
            for k, v in data.items():
                if v.strip():
                    ns_covered_keys[ns].add(k)

    # 3. Compute remaining missing keys per namespace
    group_a: dict[str, dict[str, str]] = {}
    group_b: dict[str, dict[str, str]] = {}
    chisel_missing: dict[str, str] = {}

    total_en = 0
    total_missing = 0

    for ns in sorted(ns_en.keys()):
        en_dict = ns_en[ns]
        total_en += len(en_dict)
        covered = ns_covered_keys.get(ns, set())
        missing = {k: v for k, v in en_dict.items() if k not in covered}
        if not missing:
            continue
        total_missing += len(missing)
        if ns == "chisel":
            chisel_missing = missing
        elif ns in GROUP_A_CORE_NAMESPACES:
            group_a[ns] = missing
        else:
            group_b[ns] = missing

    # Write output JSONs
    def _dump(path: Path, obj: Any) -> None:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
            f.write("\n")

    _dump(out_dir / "group_a_core.json", group_a)
    _dump(out_dir / "group_b_large.json", group_b)
    _dump(out_dir / "chisel_missing.json", chisel_missing)

    a_keys = sum(len(d) for d in group_a.values())
    b_keys = sum(len(d) for d in group_b.values())
    c_keys = len(chisel_missing)

    summary = {
        "total_jars_scanned": len(jar_files),
        "total_namespaces": len(ns_en),
        "total_en_keys": total_en,
        "total_missing_keys": total_missing,
        "group_a_core": {
            "namespaces": len(group_a),
            "keys": a_keys,
            "per_namespace": {ns: len(d) for ns, d in sorted(group_a.items(), key=lambda x: -len(x[1]))},
        },
        "group_b_large": {
            "namespaces": len(group_b),
            "keys": b_keys,
            "per_namespace": {ns: len(d) for ns, d in sorted(group_b.items(), key=lambda x: -len(x[1]))},
        },
        "chisel_missing": {
            "keys": c_keys,
            "unique_en_values": len(set(chisel_missing.values())),
        },
    }
    _dump(out_dir / "gap_summary.json", summary)

    print(f"[GapAudit] Scanned {len(jar_files)} JARs, {len(ns_en)} namespaces, {total_en} en_us keys")
    print(f"[GapAudit] Total remaining missing keys: {total_missing}")
    print(f"  - group_a_core.json  : {len(group_a)} namespaces, {a_keys} keys")
    print(f"  - group_b_large.json : {len(group_b)} namespaces, {b_keys} keys")
    print(f"  - chisel_missing.json: {c_keys} keys ({len(set(chisel_missing.values()))} unique en values)")


if __name__ == "__main__":
    main()
