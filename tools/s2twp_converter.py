#!/usr/bin/env python3
"""
High-quality Minecraft Simplified-to-Traditional Chinese (zh_cn -> zh_tw) converter
with placeholder/formatting protection and Taiwan Minecraft terminology glossary,
plus batch processor for ATM-11 Stage 1 mods (Tiers 1, 2, 4, 5).
"""

from __future__ import annotations

import csv
import itertools
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

try:
    import opencc

    _OPENCC = opencc.OpenCC("s2twp")
except Exception:
    _OPENCC = None


# Regex to protect format specifiers, Minecraft formatting codes, and ASCII placeholders.
# Order matters: longer / more specific patterns first.
_PROTECT_RE = re.compile(
    r"(?:"
    r"§[0-9a-fA-FkKlLmMnNoOrR]"  # Minecraft section formatting codes
    r"|%(?:\d+\$)?[-+# 0,(]*\d*(?:\.\d+)?[a-zA-Z%]"  # printf placeholders (%s, %d, %1$s, %.2f, %%)
    r"|\$\{[0-9a-zA-Z_.:-]+\}"  # ${var} placeholders
    r"|\{[0-9a-zA-Z_.:-]+\}"  # {0}, {amount}, {key} placeholders
    r"|\\[ntr\"\\]"  # literal escape sequences if present
    r")"
)

# Post-OpenCC Taiwan Minecraft terminology glossary.
# Keys are in Traditional Chinese (after OpenCC s2twp) so OpenCC handles char/general TW conversion first,
# then this glossary applies Minecraft-specific TW terms in longest-first order.
MC_TW_GLOSSARY: list[tuple[str, str]] = [
    # Guard math/config terms before 下界 -> 地獄
    ("上下界", "上下界"),
    ("下界值", "下限值"),
    # Nether / Hell
    ("下界合金", "獄髓"),
    ("下界之星", "地獄之星"),
    ("下界傳送門", "地獄傳送門"),
    ("下界要塞", "地獄要塞"),
    ("下界荒地", "地獄荒原"),
    ("下界石英", "地獄石英"),
    ("下界磚", "地獄磚"),
    ("下界岩", "地獄石"),
    ("下界疣", "地獄疙瘩"),
    ("下界", "地獄"),
    # End / Ender
    ("末地折躍門", "終界折躍門"),
    ("末地傳送門", "終界傳送門"),
    ("末影珍珠", "終界珍珠"),
    ("末影之眼", "終界之眼"),
    ("末影箱", "終界箱"),
    ("末影龍", "終界龍"),
    ("末影人", "終界使者"),
    ("末影蟎", "終界蟎"),
    ("末影介面", "終界介面"),
    ("末影接口", "終界介面"),
    ("末地石", "終界石"),
    ("末地城", "終界城"),
    ("末地燭", "終界燭"),
    ("末地船", "終界船"),
    ("末地", "終界"),
    ("末影", "終界"),
    # Mobs
    ("遠古守衛者", "遠古深海守衛"),
    ("守衛者", "深海守衛"),
    ("殭屍疣豬獸", "豬屍獸"),
    ("殭屍豬靈", "殭屍化豬布林"),
    ("豬靈蠻兵", "豬布林蠻兵"),
    ("豬靈", "豬布林"),
    ("疣豬獸", "豬布獸"),
    ("烈焰人", "烈焰使者"),
    ("旋風人", "旋風使者"),
    ("惡魂", "地獄幽靈"),
    ("凋靈骷髏", "凋零骷髏"),
    ("凋靈玫瑰", "凋零玫瑰"),
    ("凋靈", "凋零"),
    ("潛影貝", "界伏蚌"),
    ("潛影盒", "界伏盒"),
    ("潛影殼", "界伏殼"),
    ("劫掠獸", "劫毀獸"),
    ("溺屍", "沉屍"),
    ("流浪者", "流髑"),
    ("蠹蟲", "蠹魚"),
    ("岩漿怪", "岩漿立方怪"),
    ("美西螈", "六角恐龍"),
    ("發光魷魚", "螢光魷魚"),
    ("監守者", "伏守者"),
    ("幻翼", "夜魅"),
    # Blocks / Materials / Wood
    ("深色橡木", "黑橡木"),
    ("金合歡木", "相思木"),
    ("金合歡", "相思木"),
    ("白樺木", "樺木"),
    ("紅樹木", "紅樹林木"),
    ("詭異菌", "扭曲蕈"),
    ("詭異木", "扭曲蕈木"),
    ("緋紅菌", "緋紅蕈"),
    ("緋紅木", "緋紅蕈木"),
    ("螢石", "螢光石"),
    ("熒石", "螢光石"),
    ("黏液球", "史萊姆球"),
    ("粘液球", "史萊姆球"),
    ("黏液塊", "史萊姆方塊"),
    ("粘液塊", "史萊姆方塊"),
    ("圓石", "鵝卵石"),
    ("潮湧核心", "海靈核心"),
    ("信標", "烽火台"),
    ("工作臺", "工作台"),
    ("附魔臺", "附魔台"),
    ("釀造臺", "釀造台"),
    ("鍛造臺", "鍛造台"),
    ("製圖臺", "製圖台"),
    # Enchantments
    ("精準採集", "絲綢之觸"),
    ("亡靈殺手", "不死剋星"),
    ("節肢殺手", "節肢剋星"),
    ("水下呼吸", "水中呼吸"),
    ("水下速掘", "親水性"),
    ("深海探索者", "深海漫遊"),
    ("靈魂疾行", "靈魂疾走"),
    ("摔落保護", "輕盈"),
    ("經驗修補", "修補"),
    # Gameplay / UI / Modding terms
    ("生物群系", "生態域"),
    ("旁觀模式", "旁觀者模式"),
    ("按鍵綁定", "按鍵設定"),
    ("配置檔案", "設定檔"),
    ("配置文件", "設定檔"),
    ("精緻存儲", "精緻儲存"),
    ("整合包", "模組包"),
    ("模組包", "模組包"),
    ("用戶端", "客戶端"),
    ("算繪", "渲染"),  # OpenCC s2twp maps 渲染 -> 算繪; MC TW uses 渲染
    ("默認", "預設"),
    ("鼠標", "滑鼠"),
    ("界面", "介面"),
    ("服務器", "伺服器"),
    ("右擊", "右鍵點擊"),
    ("左擊", "左鍵點擊"),
]

# Build single compiled regex for fast single-pass longest-match glossary replacement
_GLOSSARY_DICT: dict[str, str] = {}
for _src, _dst in MC_TW_GLOSSARY:
    _GLOSSARY_DICT[_src] = _dst

_GLOSSARY_RE = re.compile(
    "|".join(re.escape(k) for k in sorted(_GLOSSARY_DICT.keys(), key=len, reverse=True))
)


def _apply_glossary(text: str) -> str:
    return _GLOSSARY_RE.sub(lambda m: _GLOSSARY_DICT[m.group(0)], text)


def convert_zh_cn_to_zh_tw(text: str) -> str:
    """
    Convert a Simplified Chinese Minecraft string to Taiwan Traditional Chinese,
    preserving all format specifiers, color codes, and placeholders.
    """
    if not text:
        return text

    # Fast path: pure ASCII needs no conversion
    if text.isascii():
        return text

    placeholders: list[str] = []

    def _stash(match: re.Match[str]) -> str:
        idx = len(placeholders)
        placeholders.append(match.group(0))
        return f"\uE000{idx}\uE001"

    protected = _PROTECT_RE.sub(_stash, text)

    if _OPENCC is not None:
        converted = _OPENCC.convert(protected)
    else:
        converted = protected

    converted = _apply_glossary(converted)

    if placeholders:
        def _restore(match: re.Match[str]) -> str:
            return placeholders[int(match.group(1))]

        converted = re.sub(r"\uE000(\d+)\uE001", _restore, converted)

    return converted


# ---------------------------------------------------------------------------
# Batch Stage 1 processor (Tiers 1, 2, 4, 5)
# ---------------------------------------------------------------------------

TARGET_TIERS = {
    "1_內建繁中完整",
    "2_內建簡中完整",
    "4_CFPA舊版參考(1.21)",
    "5_部分翻譯需補完",
}

MC_VER_PRIORITY = {
    "26.1": 100,
    "26.1-fabric": 99,
    "1.21": 90,
    "1.21-fabric": 89,
    "1.20": 80,
    "1.20-forge": 79,
    "1.20-fabric": 78,
    "1.19": 70,
    "1.19-fabric": 69,
    "1.18": 60,
    "1.18-fabric": 59,
    "1.16": 50,
    "1.16-fabric": 49,
    "1.12.2": 40,
}

CFPA_RAW_BASE = "https://raw.githubusercontent.com/CFPAOrg/Minecraft-Mod-Language-Package/main/"


def ver_rank(ver: str) -> int:
    return MC_VER_PRIORITY.get(ver.lower(), 10)


def safe_load_json(raw_bytes: bytes) -> dict[str, str]:
    """Load Minecraft lang JSON, tolerating BOM, comments, and trailing commas."""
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


def parse_lang_file(raw_bytes: bytes) -> dict[str, str]:
    """Parse legacy MC 1.12.2 .lang key=value file."""
    text = raw_bytes.decode("utf-8-sig", errors="replace")
    result: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        if k:
            result[k] = v
    return result


def parse_cfpa_composition(raw_bytes: bytes) -> dict[str, str]:
    """Expand CFPA zh_cn-composition*.json into flat key -> value dict."""
    text = raw_bytes.decode("utf-8-sig", errors="replace").strip()
    if not text:
        return {}
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return {}
    if not isinstance(data, dict):
        return {}
    entries = data.get("entries")
    if not isinstance(entries, list):
        return {}
    out: dict[str, str] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        templates = entry.get("templates")
        parameters = entry.get("parameters")
        if not isinstance(templates, dict) or not isinstance(parameters, list):
            continue
        param_lists = []
        valid = True
        for p in parameters:
            if isinstance(p, dict) and p:
                param_lists.append(list(p.items()))
            else:
                valid = False
                break
        if not valid or not param_lists:
            continue
        for combo in itertools.product(*param_lists):
            for k_tpl, v_tpl in templates.items():
                if not isinstance(k_tpl, str) or not isinstance(v_tpl, str):
                    continue
                k_out = k_tpl
                v_out = v_tpl
                for idx, (pk, pv) in enumerate(combo):
                    token = f"{{{idx}}}"
                    k_out = k_out.replace(token, str(pk))
                    v_out = v_out.replace(token, str(pv))
                out[k_out] = v_out
    return out


def build_cfpa_file_index(cfpa_git_dir: Path) -> dict[str, list[tuple[int, int, str, str]]]:
    """
    Read-only git ls-tree on cached cfpa-main repo.
    Returns: namespace -> list of (ver_rank, file_priority, kind, repo_rel_path)
    sorted highest priority first.
    file_priority: zh_cn.json (40), zh_cn-base-fix (35), zh_cn-base (30),
                   zh_cn-composition-fix (25), zh_cn-composition (20), zh_cn.lang (10)
    """
    if not (cfpa_git_dir / ".git").exists():
        return {}
    res = subprocess.run(
        ["git", "-C", str(cfpa_git_dir), "ls-tree", "-r", "--name-only", "HEAD"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    pat = re.compile(
        r"^projects/assets/([^/]+)/([^/]+)/([^/]+)/lang/"
        r"(zh_cn\.json|zh_cn-base-fix\.json|zh_cn-base\.json|"
        r"zh_cn-composition-fix\.json|zh_cn-composition\.json|zh_cn\.lang)$",
        re.IGNORECASE,
    )
    prio_map = {
        "zh_cn.json": (40, "json"),
        "zh_cn-base-fix.json": (35, "json"),
        "zh_cn-base.json": (30, "json"),
        "zh_cn-composition-fix.json": (25, "composition"),
        "zh_cn-composition.json": (20, "composition"),
        "zh_cn.lang": (10, "lang"),
    }
    idx: dict[str, list[tuple[int, int, str, str]]] = defaultdict(list)
    for line in res.stdout.splitlines():
        m = pat.match(line)
        if not m:
            continue
        ver = m.group(2)
        ns = m.group(3).lower()
        fname = m.group(4).lower()
        fprio, kind = prio_map[fname]
        idx[ns].append((ver_rank(ver), fprio, kind, line))
    for ns in idx:
        idx[ns].sort(key=lambda x: (x[0], x[1]), reverse=True)
    return idx


def fetch_cfpa_raw(rel_path: str) -> bytes | None:
    quoted = urllib.parse.quote(rel_path, safe="/")
    url = CFPA_RAW_BASE + quoted
    req = urllib.request.Request(url, headers={"User-Agent": "ATM11-zh-tw-converter/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.read()
        except Exception:
            if attempt == 2:
                return None
    return None


def extract_placeholder_signature(text: str) -> list[str]:
    """Extract printf-style format specifiers for parity checking."""
    return re.findall(r"%(?:\d+\$)?[-+# 0,(]*\d*(?:\.\d+)?[a-zA-Z%]", text)


# Explicit fixes for upstream positional format-specifier bugs
MANUAL_OVERRIDES: dict[tuple[str, str], str] = {
    ("curios", "commands.curios.set.success"): "已將 %3$s 的類型 %1$s 設定為 %2$d 個插槽",
    ("integrateddynamics", "operator.integrateddynamics.error.wrong_type"): "運算子 %1$s 在位置 %3$s 接收到了 %2$s 型別，但預期為 %4$s 型別",
}


def placeholders_compatible(en_val: str, zh_val: str) -> bool:
    """
    Check if zh_val has compatible printf placeholders with en_val.
    Allows reordered positional specifiers (%1$s, %2$s) and ignores %% vs %%.
    """
    en_ph = [p for p in extract_placeholder_signature(en_val) if p != "%%"]
    zh_ph = [p for p in extract_placeholder_signature(zh_val) if p != "%%"]
    if not en_ph and not zh_ph:
        return True
    if len(en_ph) != len(zh_ph):
        return False
    # Check multiset of conversion letters (last char)
    en_types = sorted(p[-1] for p in en_ph)
    zh_types = sorted(p[-1] for p in zh_ph)
    return en_types == zh_types


def process_stage1(workspace: Path) -> dict[str, Any]:
    audit_csv = workspace / "localization-audit" / "atm11_mods_audit.csv"
    mods_dir = workspace / "minecraft" / "mods"
    cfpa_git_dir = workspace / "localization-audit" / ".cache" / "cfpa-main"
    out_root = workspace / "atm11-zh-tw-project" / "stage1_mods"
    assets_out = out_root / "assets"
    assets_out.mkdir(parents=True, exist_ok=True)

    with open(audit_csv, "r", encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["status_tier"] in TARGET_TIERS]

    print(f"[Stage1] Loaded {len(rows)} target mods from {audit_csv.name}")
    print(f"[Stage1] OpenCC active: {_OPENCC is not None}")

    # Step 1: Extract all built-in en_us, zh_tw, zh_cn from the 202 mod JARs
    # Track both per-namespace merged dicts and per-mod ownership for summary.json
    ns_en: dict[str, dict[str, str]] = defaultdict(dict)
    ns_builtin_tw: dict[str, dict[str, str]] = defaultdict(dict)
    ns_builtin_cn: dict[str, dict[str, str]] = defaultdict(dict)
    mod_records: list[dict[str, Any]] = []

    lang_re = re.compile(r"^assets/([^/]+)/lang/([^/]+)\.json$", re.IGNORECASE)

    for r in rows:
        jar_path = mods_dir / r["jar_name"]
        mod_ns_en: dict[str, set[str]] = defaultdict(set)
        with zipfile.ZipFile(jar_path, "r") as z:
            for name in z.namelist():
                m = lang_re.match(name)
                if not m:
                    continue
                ns = m.group(1).lower()
                lang = m.group(2).lower()
                if lang not in ("en_us", "zh_cn", "zh_tw"):
                    continue
                data = safe_load_json(z.read(name))
                if lang == "en_us":
                    ns_en[ns].update(data)
                    mod_ns_en[ns].update(data.keys())
                elif lang == "zh_tw":
                    ns_builtin_tw[ns].update(data)
                elif lang == "zh_cn":
                    ns_builtin_cn[ns].update(data)
        mod_records.append(
            {
                "mod_id": r["mod_id"],
                "display_name": r["display_name"],
                "status_tier": r["status_tier"],
                "jar_name": r["jar_name"],
                "namespaces": sorted(mod_ns_en.keys()),
                "mod_ns_en_keys": mod_ns_en,
            }
        )

    # Step 2: Determine which namespaces still have missing keys after built-in zh_tw + zh_cn
    cfpa_index = build_cfpa_file_index(cfpa_git_dir)
    needed_cfpa_files: dict[str, list[tuple[int, int, str, str]]] = {}
    unique_paths_to_fetch: set[str] = set()
    # Also track paired en_us paths for same-namespace en_val -> zh_cn fallback
    paired_en_paths: dict[str, str] = {}

    # Build quick set of all files in cfpa-main so we only fetch en_us files that actually exist
    cfpa_all_files: set[str] = set()
    if (cfpa_git_dir / ".git").exists():
        res_all = subprocess.run(
            ["git", "-C", str(cfpa_git_dir), "ls-tree", "-r", "--name-only", "HEAD"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        cfpa_all_files = set(res_all.stdout.splitlines())

    for ns, en_dict in ns_en.items():
        covered = set(ns_builtin_tw.get(ns, {}).keys()) | set(ns_builtin_cn.get(ns, {}).keys())
        missing = set(en_dict.keys()) - covered
        if missing and ns in cfpa_index:
            files = cfpa_index[ns]
            top_ranks: list[int] = []
            selected = []
            for item in files:
                vr = item[0]
                if vr not in top_ranks:
                    if len(top_ranks) >= 5:
                        continue
                    top_ranks.append(vr)
                selected.append(item)
                rel_path = item[3]
                unique_paths_to_fetch.add(rel_path)
                # Find paired en_us file in same lang/ directory
                if rel_path.lower().endswith(".lang"):
                    en_candidate = rel_path.rsplit("/", 1)[0] + "/en_us.lang"
                else:
                    en_candidate = rel_path.rsplit("/", 1)[0] + "/en_us.json"
                if en_candidate in cfpa_all_files:
                    paired_en_paths[rel_path] = en_candidate
                    unique_paths_to_fetch.add(en_candidate)
            needed_cfpa_files[ns] = selected

    print(
        f"[Stage1] Fetching {len(unique_paths_to_fetch)} CFPA lang files (incl. paired en_us) "
        f"for {len(needed_cfpa_files)} namespaces via HTTPS..."
    )

    # Step 3: Download CFPA files in parallel
    fetched_blobs: dict[str, bytes] = {}
    failed_fetches: list[str] = []
    with ThreadPoolExecutor(max_workers=20) as pool:
        future_map = {pool.submit(fetch_cfpa_raw, p): p for p in sorted(unique_paths_to_fetch)}
        for fut in as_completed(future_map):
            p = future_map[fut]
            blob = fut.result()
            if blob is not None:
                fetched_blobs[p] = blob
            else:
                failed_fetches.append(p)

    print(
        f"[Stage1] Downloaded {len(fetched_blobs)}/{len(unique_paths_to_fetch)} CFPA files "
        f"(failed: {len(failed_fetches)})"
    )

    # Step 4: Parse CFPA files per namespace (highest priority first; earlier keys win)
    # Also build same-namespace en_val -> zh_cn_val fallback map for renamed keys across MC versions.
    ns_cfpa_cn: dict[str, dict[str, str]] = defaultdict(dict)
    ns_cfpa_en_to_cn: dict[str, dict[str, str]] = defaultdict(dict)
    for ns, file_list in needed_cfpa_files.items():
        merged: dict[str, str] = {}
        en_to_cn: dict[str, str] = {}
        for _vr, _fp, kind, rel_path in file_list:
            blob = fetched_blobs.get(rel_path)
            if not blob:
                continue
            if kind == "json":
                parsed = safe_load_json(blob)
            elif kind == "composition":
                parsed = parse_cfpa_composition(blob)
            elif kind == "lang":
                parsed = parse_lang_file(blob)
            else:
                parsed = {}
            for k, v in parsed.items():
                if k not in merged and isinstance(v, str) and v.strip():
                    merged[k] = v

            # Build same-namespace en_val -> zh_cn_val from paired en_us file
            en_path = paired_en_paths.get(rel_path)
            if en_path and en_path in fetched_blobs:
                en_blob = fetched_blobs[en_path]
                en_parsed = parse_lang_file(en_blob) if en_path.endswith(".lang") else safe_load_json(en_blob)
                for k, ev in en_parsed.items():
                    if k in parsed and ev and ev not in en_to_cn:
                        cv = parsed[k]
                        if isinstance(cv, str) and cv.strip():
                            en_to_cn[ev] = cv
        ns_cfpa_cn[ns] = merged
        ns_cfpa_en_to_cn[ns] = en_to_cn

    def _swap_key(k: str) -> str | None:
        if k.startswith("item."):
            return "block." + k[5:]
        if k.startswith("block."):
            return "item." + k[6:]
        return None

    # Step 5: Build final zh_tw.json per namespace
    # Priority for each key in en_us.json:
    #   1. Built-in zh_tw (exact key, then item<->block swap)
    #   2. Converted built-in zh_cn -> zh_tw (exact key, then item<->block swap)
    #   3. Converted CFPA zh_cn -> zh_tw (exact key, then item<->block swap)
    #   4. Converted same-namespace CFPA en_val -> zh_cn -> zh_tw (for keys renamed between 1.18/1.21 and 26.1.2)
    ns_final_tw: dict[str, dict[str, str]] = {}
    ns_stats: dict[str, dict[str, Any]] = {}
    placeholder_rejected = 0

    for ns in sorted(ns_en.keys()):
        en_dict = ns_en[ns]
        tw_in = ns_builtin_tw.get(ns, {})
        cn_in = ns_builtin_cn.get(ns, {})
        cfpa_in = ns_cfpa_cn.get(ns, {})
        cfpa_val_map = ns_cfpa_en_to_cn.get(ns, {})

        out_dict: dict[str, str] = {}
        c_builtin_tw = 0
        c_builtin_cn = 0
        c_cfpa = 0
        c_cfpa_val = 0
        c_missing = 0

        for key, en_val in en_dict.items():
            chosen: str | None = None
            source = ""
            swapped = _swap_key(key)

            # 0. Manual overrides for upstream format bugs
            if (ns, key) in MANUAL_OVERRIDES:
                chosen = MANUAL_OVERRIDES[(ns, key)]
                source = "builtin_tw"

            # 1. Built-in zh_tw
            for k_try in (key, swapped):
                if chosen is None and k_try and k_try in tw_in and tw_in[k_try].strip():
                    cand = tw_in[k_try]
                    if placeholders_compatible(en_val, cand):
                        chosen = cand
                        source = "builtin_tw"
                    else:
                        placeholder_rejected += 1

            # 2. Built-in zh_cn -> zh_tw
            for k_try in (key, swapped):
                if chosen is None and k_try and k_try in cn_in and cn_in[k_try].strip():
                    cand = convert_zh_cn_to_zh_tw(cn_in[k_try])
                    if placeholders_compatible(en_val, cand):
                        chosen = cand
                        source = "builtin_cn"
                    else:
                        placeholder_rejected += 1

            # 3. CFPA zh_cn -> zh_tw (exact or item<->block swap)
            for k_try in (key, swapped):
                if chosen is None and k_try and k_try in cfpa_in and cfpa_in[k_try].strip():
                    cand = convert_zh_cn_to_zh_tw(cfpa_in[k_try])
                    if placeholders_compatible(en_val, cand):
                        chosen = cand
                        source = "cfpa_cn"
                    else:
                        placeholder_rejected += 1

            # 4. Same-namespace CFPA en_val -> zh_cn -> zh_tw
            if chosen is None and en_val in cfpa_val_map:
                cand = convert_zh_cn_to_zh_tw(cfpa_val_map[en_val])
                if placeholders_compatible(en_val, cand):
                    chosen = cand
                    source = "cfpa_val"
                else:
                    placeholder_rejected += 1

            if chosen is not None:
                out_dict[key] = chosen
                if source == "builtin_tw":
                    c_builtin_tw += 1
                elif source == "builtin_cn":
                    c_builtin_cn += 1
                elif source == "cfpa_cn":
                    c_cfpa += 1
                elif source == "cfpa_val":
                    c_cfpa_val += 1
            else:
                c_missing += 1

        ns_final_tw[ns] = out_dict
        en_total = len(en_dict)
        translated = len(out_dict)
        ns_stats[ns] = {
            "en_keys": en_total,
            "translated_keys": translated,
            "coverage_pct": round(translated / en_total * 100.0, 2) if en_total else 100.0,
            "from_builtin_tw": c_builtin_tw,
            "from_builtin_cn": c_builtin_cn,
            "from_cfpa_cn": c_cfpa,
            "from_cfpa_en_val": c_cfpa_val,
            "missing_keys": c_missing,
        }

        if out_dict:
            lang_dir = assets_out / ns / "lang"
            lang_dir.mkdir(parents=True, exist_ok=True)
            out_file = lang_dir / "zh_tw.json"
            with open(out_file, "w", encoding="utf-8", newline="\n") as f:
                json.dump(out_dict, f, ensure_ascii=False, indent=2)
                f.write("\n")

    # Step 6: Build summary.json with per-mod and overall metrics
    mod_summaries = []
    total_en_all = 0
    total_tr_all = 0
    tier_totals: dict[str, dict[str, int]] = defaultdict(lambda: {"mods": 0, "en_keys": 0, "translated_keys": 0})

    for rec in mod_records:
        m_en = 0
        m_tr = 0
        for ns, keys in rec["mod_ns_en_keys"].items():
            m_en += len(keys)
            final_ns = ns_final_tw.get(ns, {})
            m_tr += sum(1 for k in keys if k in final_ns)
        pct = round(m_tr / m_en * 100.0, 2) if m_en else 100.0
        mod_summaries.append(
            {
                "mod_id": rec["mod_id"],
                "display_name": rec["display_name"],
                "status_tier": rec["status_tier"],
                "jar_name": rec["jar_name"],
                "namespaces": rec["namespaces"],
                "en_keys": m_en,
                "translated_keys": m_tr,
                "missing_keys": m_en - m_tr,
                "coverage_pct": pct,
            }
        )
        total_en_all += m_en
        total_tr_all += m_tr
        t = tier_totals[rec["status_tier"]]
        t["mods"] += 1
        t["en_keys"] += m_en
        t["translated_keys"] += m_tr

    tier_summary = {}
    for tier_name, t in sorted(tier_totals.items()):
        tier_summary[tier_name] = {
            "mods": t["mods"],
            "en_keys": t["en_keys"],
            "translated_keys": t["translated_keys"],
            "coverage_pct": round(t["translated_keys"] / t["en_keys"] * 100.0, 2) if t["en_keys"] else 100.0,
        }

    overall_pct = round(total_tr_all / total_en_all * 100.0, 2) if total_en_all else 100.0
    summary = {
        "total_mods": len(mod_summaries),
        "total_namespaces": len(ns_final_tw),
        "written_namespaces": sum(1 for d in ns_final_tw.values() if d),
        "total_en_keys": total_en_all,
        "total_translated_keys": total_tr_all,
        "total_missing_keys": total_en_all - total_tr_all,
        "overall_coverage_pct": overall_pct,
        "placeholder_rejected_candidates": placeholder_rejected,
        "failed_cfpa_fetches": failed_fetches,
        "by_tier": tier_summary,
        "namespaces": ns_stats,
        "mods": mod_summaries,
    }

    summary_path = out_root / "summary.json"
    with open(summary_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(
        f"[Stage1] DONE: {summary['total_mods']} mods ({summary['written_namespaces']} namespaces written), "
        f"{total_tr_all}/{total_en_all} keys ({overall_pct}%), "
        f"placeholder-rejected candidates: {placeholder_rejected}"
    )
    for tn, ts in tier_summary.items():
        print(f"  - {tn}: {ts['mods']} mods, {ts['translated_keys']}/{ts['en_keys']} ({ts['coverage_pct']}%)")
    return summary


if __name__ == "__main__":
    ws = Path(__file__).resolve().parents[2]
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        samples = [
            "使用%1$s点击§a红石§r下界合金块（默认值：%d%%）",
            "在末地城中寻找潜影盒与末影珍珠，并用精准采集附魔台挖掘萤石",
            "按住鼠标右键打开生物群系配置文件，上下界为{0}至{1}",
        ]
        for s in samples:
            print("IN :", s)
            print("OUT:", convert_zh_cn_to_zh_tw(s))
    else:
        process_stage1(ws)
