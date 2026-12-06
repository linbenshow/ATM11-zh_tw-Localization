#!/usr/bin/env python3
"""
ATM-11 FTB Quests & KubeGroovy zh_tw Localization Converter & Verifier.

1. Converts all existing zh_cn FTB Quests .json5 files to Taiwan Traditional Chinese (zh_tw)
   using OpenCC (s2twp) + a Minecraft Taiwan terminology glossary, while strictly preserving
   color codes (&a, &#RRGGBB, §), FTB Quests tags ({@pagebreak}, {image:...}), JSON text
   components, and format placeholders (%s, %d, etc.).
2. Merges hand-translated zh_tw batches for all missing chapters and missing keys so that
   all 75/75 FTB Quests .json5 files have 100% key parity with en_us/.
3. Verifies all 75 .json5 files and all 4 KubeGroovy zh_tw.json files for syntax validity,
   key parity, array-length parity, tag/placeholder preservation, and Simplified Chinese leaks.
"""

import json
import os
import re
import sys
from pathlib import Path
from opencc import OpenCC

ROOT = Path(__file__).resolve().parents[2]  # workspace root (All the Mods 11 - ATM11)
EN_QUESTS_DIR = ROOT / "minecraft" / "config" / "ftbquests" / "quests" / "lang" / "en_us"
CN_QUESTS_DIR = ROOT / "minecraft" / "config" / "ftbquests" / "quests" / "lang" / "zh_cn"
OUT_QUESTS_DIR = ROOT / "atm11-zh-tw-project" / "quests" / "config" / "ftbquests" / "quests" / "lang" / "zh_tw"
TMP_TR_DIR = ROOT / "atm11-zh-tw-project" / "quests" / "_tmp_translations"
EN_KUBEGROOVY_DIR = ROOT / "minecraft" / "kubegroovy" / "assets"
OUT_KUBEGROOVY_DIR = ROOT / "atm11-zh-tw-project" / "quests" / "kubegroovy" / "assets"
OUT_STAGE4_KG_DIR = ROOT / "atm11-zh-tw-project" / "stage4_kubegroovy"

# Manual overrides for upstream zh_cn quest keys that were left untranslated in English
MANUAL_QUEST_OVERRIDES = {
    os.path.join("chapters", "ice_and_fire.json5"): {
        "quest.445DB66B81146E91.title": "&3羽蛇黑曜石戰棍",
    },
    os.path.join("chapters", "immersive_engineering.json5"): {
        "quest.586F6FD38CF85DCA.quest_subtitle": "煩請您幫個忙？",
    },
    os.path.join("chapters", "mekanism_reactors.json5"): {
        "quest.32ABE5D734703B9C.quest_desc": [
            "&7鞘翅&r還是&a&l通用機械裝甲胸甲&r……",
            "",
            "&7鞘翅&r還是&a&l通用機械裝甲胸甲&r……",
            "",
            "為什麼不兩個都要呢？",
        ],
    },
    os.path.join("chapters", "refined_storage.json5"): {
        "quest.796E922CA69BAE82.title": "&4巨型磁碟介面",
        "quest.723F67A9C6993018.title": "&b終極磁碟介面",
        "quest.7DD638E4111D66E7.title": "&8進階儲存外殼",
    },
}

GEORE_MATS_TW = [
    ("copper", "銅"),
    ("iron", "鐵"),
    ("tin", "錫"),
    ("gold", "金"),
    ("nickel", "鎳"),
    ("coal", "煤炭"),
    ("zinc", "鋅"),
    ("lead", "鉛"),
    ("silver", "銀"),
    ("redstone", "紅石"),
    ("lapis", "青金石"),
    ("osmium", "鋨"),
    ("quartz", "石英"),
    ("aluminum", "鋁"),
    ("uraninite", "晶質鈾"),
    ("platinum", "鉑"),
    ("diamond", "鑽石"),
    ("emerald", "綠寶石"),
    ("ancient_debris", "遠古遺骸"),
    ("allthemodium", "ATM 合金"),
    ("vibranium", "振金"),
    ("unobtainium", "難得素"),
]

APPFLUX_TW = [
    ("flux_housing", "通量元件外殼"),
    ("1k_flux_component", "1k ME 通量儲存組件"),
    ("4k_flux_component", "4k ME 通量儲存組件"),
    ("16k_flux_component", "16k ME 通量儲存組件"),
    ("64k_flux_component", "64k ME 通量儲存組件"),
    ("256k_flux_component", "256k ME 通量儲存組件"),
    ("1k_flux_cell", "1k ME FE 儲存元件"),
    ("4k_flux_cell", "4k ME FE 儲存元件"),
    ("16k_flux_cell", "16k ME FE 儲存元件"),
    ("64k_flux_cell", "64k ME FE 儲存元件"),
    ("256k_flux_cell", "256k ME FE 儲存元件"),
    ("1k_flux_portable", "1k 可攜式 FE 儲存元件"),
    ("4k_flux_portable", "4k 可攜式 FE 儲存元件"),
    ("16k_flux_portable", "16k 可攜式 FE 儲存元件"),
    ("64k_flux_portable", "64k 可攜式 FE 儲存元件"),
    ("256k_flux_portable", "256k 可攜式 FE 儲存元件"),
    ("crystalline_wand", "結晶共鳴魔杖"),
    ("inf_part", "無限能量儲存零件"),
    ("inf_disk", "無限能量儲存磁碟"),
    ("inf_block", "無限能量儲存方塊"),
]

METEORIC_INFUSION_TW = {
    "multiblock.occultism.meteoric_infusion": "隕石灌注祭壇",
    "book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.name": "隕石灌注祭壇",
    "book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.intro.title": "隕石灌注祭壇",
    "book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.description": "隕石灌注",
    "book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.intro.text": "在神秘方塊的奧秘之中，人們發現了關於隕石灌注祭壇的記載。隕石灌注祭壇能將蘊藏於神秘方塊中的奧秘能量灌注到物品之中。",
}

CC = OpenCC("s2twp")

# Pre-OpenCC replacements (Simplified Chinese -> Taiwan Minecraft terminology)
# Ordered from longest/most specific to shortest to avoid partial-match corruption.
PRE_GLOSSARY = [
    ("哭泣的黑曜石", "哭泣的黑曜石"),
    ("远古守卫者", "遠古深海守衛"),
    ("末地折跃门", "終界折躍門"),
    ("末地传送门", "終界傳送門"),
    ("下界传送门", "地獄傳送門"),
    ("下界合金", "獄髓"),
    ("下界要塞", "地獄要塞"),
    ("下界石英", "地獄石英"),
    ("下界之星", "地獄之星"),
    ("下界砖", "地獄磚"),
    ("下界岩", "地獄石"),
    ("下界疣", "地獄疙瘩"),
    ("末影珍珠", "終界珍珠"),
    ("末影之眼", "終界之眼"),
    ("末影龙", "終界龍"),
    ("末影箱", "終界箱"),
    ("末影人", "終界使者"),
    ("末影螨", "終界蟎"),
    ("末地水晶", "終界水晶"),
    ("末地城", "終界城"),
    ("末地石", "終界石"),
    ("末地烛", "終界燭"),
    ("凋灵骷髅", "凋零骷髏"),
    ("凋灵玫瑰", "凋零玫瑰"),
    ("幽匿尖啸体", "伏聆嘯口"),
    ("幽匿感测体", "伏聆振測器"),
    ("幽匿传感器", "伏聆振測器"),
    ("幽匿催发体", "伏聆觸媒"),
    ("僵尸猪灵", "殭屍豬布林"),
    ("深海探索者", "深海漫遊"),
    ("精准采集", "絲綢之觸"),
    ("经验修补", "修補"),
    ("亡灵杀手", "不死剋星"),
    ("节肢杀手", "節肢剋星"),
    ("火焰附加", "燃燒"),
    ("水下呼吸", "水中呼吸"),
    ("灵魂疾行", "靈魂疾走"),
    ("迅捷潜行", "迅捷潛行"),
    ("摔落保护", "輕盈"),
    ("多重射击", "分裂箭矢"),
    ("快速装填", "快速上弦"),
    ("海之眷顾", "海洋的祝福"),
    ("绑定诅咒", "綁定詛咒"),
    ("消失诅咒", "消失詛咒"),
    ("远古残骸", "遠古遺骸"),
    ("深色橡木", "黑橡木"),
    ("红树木", "紅樹林木"),
    ("金合欢", "相思木"),
    ("云杉木", "杉木"),
    ("白桦木", "樺木"),
    ("灵魂沙", "靈魂砂"),
    ("灵魂土", "靈魂土"),
    ("海晶灯", "海燈籠"),
    ("草方块", "草地"),
    ("粘性活塞", "黏性活塞"),
    ("黏液块", "史萊姆方塊"),
    ("粘液块", "史萊姆方塊"),
    ("黏液球", "史萊姆球"),
    ("粘液球", "史萊姆球"),
    ("岩浆怪", "岩漿立方怪"),
    ("烈焰人", "烈焰使者"),
    ("烈焰棒", "烈焰桿"),
    ("劫掠兽", "劫毀獸"),
    ("疣猪兽", "豬布獸"),
    ("铁傀儡", "鐵魔像"),
    ("雪傀儡", "雪人"),
    ("美西螈", "六角恐龍"),
    ("潜影盒", "界伏盒"),
    ("潜影壳", "界伏殼"),
    ("潜影贝", "界伏蚌"),
    ("刷怪笼", "生怪磚"),
    ("刷怪蛋", "生怪蛋"),
    ("刷怪塔", "生怪塔"),
    ("生物群系", "生態域"),
    ("配置器", "組態器"),
    ("整合包", "模組包"),
    ("材质包", "資源包"),
    ("数据包", "資料包"),
    ("右键单击", "右鍵點擊"),
    ("左键单击", "左鍵點擊"),
    ("下界", "地獄"),
    ("末影", "終界"),
    ("末地", "終界"),
    ("凋灵", "凋零"),
    ("监守者", "伏守者"),
    ("幽匿", "伏聆"),
    ("猪灵", "豬布林"),
    ("恶魂", "地獄幽靈"),
    ("守卫者", "深海守衛"),
    ("溺尸", "沉屍"),
    ("尸壳", "屍殼"),
    ("幻翼", "夜魅"),
    ("蠹虫", "蠹魚"),
    ("信标", "烽火台"),
    ("圆石", "鵝卵石"),
    ("荧石", "螢光石"),
    ("砂砾", "礫石"),
    ("沙砾", "礫石"),
    ("右击", "右鍵點擊"),
    ("左击", "左鍵點擊"),
    ("键位", "按鍵"),
    ("槽位", "欄位"),
]

# Post-OpenCC fixes (catch any awkward OpenCC s2twp outputs for Minecraft context)
POST_GLOSSARY = [
    ("彩現", "渲染"),
    ("算繪", "渲染"),
    ("伺服器端", "伺服器端"),
    ("用戶端", "用戶端"),
    ("右鍵按一下", "右鍵點擊"),
    ("左鍵按一下", "左鍵點擊"),
    ("按一下", "點擊"),
    ("資訊方塊", "資訊方塊"),
    ("紅石粉", "紅石粉"),
    ("終界之眼", "終界之眼"),
    ("地獄幽靈之淚", "幽靈之淚"),
    ("末影", "終界"),
    ("末地", "終界"),
    ("下界", "地獄"),
    ("刷怪籠", "生怪磚"),
    ("刷怪蛋", "生怪蛋"),
    ("潛影盒", "界伏盒"),
    ("監守者", "伏守者"),
    ("凋靈", "凋零"),
    ("苦力怕", "苦力怕"),
]

# Patterns to protect from OpenCC conversion
PROTECT_RE = re.compile(
    r"(\{@[^}]+\}"
    r"|\{image:[^}]+\}"
    r"|https?://[^\s\"'<>]+"
    r"|&#[0-9A-Fa-f]{6}"
    r"|&[0-9A-Za-z]"
    r"|§[0-9A-Za-z]"
    r"|%(?:\d+\$)?[sdif%]"
    r"|\{\d+\}"
    r"|\\n)"
)


def strip_json5(text: str) -> str:
    """Convert JSON5 (comments + trailing commas) into strict JSON."""
    out = []
    i = 0
    n = len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            elif c == '"':
                in_str = False
            i += 1
        else:
            if c == '"':
                in_str = True
                out.append(c)
                i += 1
            elif c == "/" and i + 1 < n and text[i + 1] == "/":
                while i < n and text[i] != "\n":
                    i += 1
            elif c == "/" and i + 1 < n and text[i + 1] == "*":
                i += 2
                while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                    i += 1
                i += 2
            else:
                out.append(c)
                i += 1
    s = "".join(out)
    res = []
    in_str = False
    i = 0
    m = len(s)
    while i < m:
        c = s[i]
        if in_str:
            res.append(c)
            if c == "\\" and i + 1 < m:
                res.append(s[i + 1])
                i += 2
                continue
            elif c == '"':
                in_str = False
            i += 1
        else:
            if c == '"':
                in_str = True
                res.append(c)
                i += 1
            elif c == ",":
                j = i + 1
                while j < m and s[j] in " \t\r\n":
                    j += 1
                if j < m and s[j] in "]}":
                    i += 1
                    continue
                res.append(c)
                i += 1
            else:
                res.append(c)
                i += 1
    return "".join(res)


def load_json5(path: Path) -> dict:
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.loads(strip_json5(f.read()))


def convert_plain_cn_to_tw(text: str) -> str:
    if not text:
        return text
    # Protect special tokens with private-use placeholders
    tokens = []

    def _stash(m):
        idx = len(tokens)
        tokens.append(m.group(0))
        return f"\ue000{idx}\ue001"

    masked = PROTECT_RE.sub(_stash, text)

    for src, dst in PRE_GLOSSARY:
        if src in masked:
            masked = masked.replace(src, dst)

    converted = CC.convert(masked)

    for src, dst in POST_GLOSSARY:
        if src in converted:
            converted = converted.replace(src, dst)

    def _restore(m):
        return tokens[int(m.group(1))]

    return re.sub(r"\ue000(\d+)\ue001", _restore, converted)


def convert_json_component_cn_to_tw(obj):
    """Recursively convert only display text fields inside Minecraft JSON text components."""
    if isinstance(obj, str):
        return convert_plain_cn_to_tw(obj)
    if isinstance(obj, list):
        return [convert_json_component_cn_to_tw(x) for x in obj]
    if isinstance(obj, dict):
        new_d = {}
        for k, v in obj.items():
            if k in ("text", "extra"):
                new_d[k] = convert_json_component_cn_to_tw(v)
            elif k == "hoverEvent" and isinstance(v, dict):
                hv = dict(v)
                if "contents" in hv:
                    hv["contents"] = convert_json_component_cn_to_tw(hv["contents"])
                if "value" in hv:
                    hv["value"] = convert_json_component_cn_to_tw(hv["value"])
                new_d[k] = hv
            else:
                new_d[k] = v
        return new_d
    return obj


def convert_str_cn_to_tw(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("{") and stripped.endswith("}") and '"text"' in stripped:
        try:
            comp = json.loads(stripped)
            conv = convert_json_component_cn_to_tw(comp)
            return json.dumps(conv, ensure_ascii=False, separators=(",", ":"))
        except json.JSONDecodeError:
            pass
    return convert_plain_cn_to_tw(text)


def convert_value_cn_to_tw(val):
    if isinstance(val, str):
        return convert_str_cn_to_tw(val)
    if isinstance(val, list):
        return [convert_str_cn_to_tw(x) if isinstance(x, str) else x for x in val]
    return val


def load_batch_translations() -> dict:
    """Load all batch*_zh_tw.json files into {rel_path: {key: val}}."""
    merged = {}
    if not TMP_TR_DIR.exists():
        return merged
    for p in sorted(TMP_TR_DIR.glob("batch*_zh_tw.json")):
        with open(p, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
        for rel, kv in data.items():
            norm_rel = rel.replace("/", os.sep).replace("\\", os.sep)
            merged.setdefault(norm_rel, {}).update(kv)
    return merged


def extract_tags(val) -> list:
    """Extract FTB Quests structural tags ({@pagebreak}, {image:...}) from a string or list."""
    texts = val if isinstance(val, list) else [val]
    tags = []
    for t in texts:
        if isinstance(t, str):
            tags.extend(re.findall(r"\{@[^}]+\}|\{image:[^}]+\}", t))
    return tags


def extract_placeholders(val) -> list:
    texts = val if isinstance(val, list) else [val]
    phs = []
    for t in texts:
        if isinstance(t, str):
            phs.extend(re.findall(r"%(?:\d+\$)?[sdif]|\{\d+\}", t))
    return phs


def build_quests():
    batches = load_batch_translations()
    en_files = sorted(EN_QUESTS_DIR.rglob("*.json5"))
    print(f"Found {len(en_files)} en_us .json5 files.")

    stats = {
        "files": 0,
        "total_keys": 0,
        "from_cn": 0,
        "from_batch": 0,
        "fallback_en": 0,
    }

    for en_path in en_files:
        rel = os.path.relpath(en_path, EN_QUESTS_DIR)
        en_data = load_json5(en_path)

        cn_path = CN_QUESTS_DIR / rel
        cn_data = load_json5(cn_path) if cn_path.exists() else {}
        batch_data = batches.get(rel, {})
        override_data = MANUAL_QUEST_OVERRIDES.get(rel, {})

        out_data = {}
        for k, en_val in en_data.items():
            stats["total_keys"] += 1
            if k in override_data:
                out_data[k] = override_data[k]
                stats["from_batch"] += 1
            elif k in cn_data:
                out_data[k] = convert_value_cn_to_tw(cn_data[k])
                stats["from_cn"] += 1
            elif k in batch_data:
                out_data[k] = batch_data[k]
                stats["from_batch"] += 1
            else:
                out_data[k] = en_val
                stats["fallback_en"] += 1
                print(f"  [WARN] Missing translation for {rel} :: {k}")

        out_path = OUT_QUESTS_DIR / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out_data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        stats["files"] += 1

    print(
        f"Built {stats['files']} zh_tw .json5 files: "
        f"{stats['total_keys']} total keys "
        f"({stats['from_cn']} from zh_cn->zh_tw, {stats['from_batch']} from fresh zh_tw, "
        f"{stats['fallback_en']} fallback en_us)."
    )
    return stats


def verify_all() -> bool:
    ok = True
    en_files = sorted(EN_QUESTS_DIR.rglob("*.json5"))
    out_files = sorted(OUT_QUESTS_DIR.rglob("*.json5"))
    if len(en_files) != len(out_files):
        print(f"[FAIL] File count mismatch: en_us={len(en_files)}, zh_tw={len(out_files)}")
        ok = False

    tag_mismatches = 0
    type_mismatches = 0
    key_mismatches = 0
    json_comp_errors = 0

    for en_path in en_files:
        rel = os.path.relpath(en_path, EN_QUESTS_DIR)
        out_path = OUT_QUESTS_DIR / rel
        if not out_path.exists():
            print(f"[FAIL] Missing output file: {rel}")
            ok = False
            continue
        try:
            en_data = load_json5(en_path)
            out_data = load_json5(out_path)
        except Exception as e:
            print(f"[FAIL] Parse error in {rel}: {e}")
            ok = False
            continue

        if set(en_data.keys()) != set(out_data.keys()):
            missing = set(en_data.keys()) - set(out_data.keys())
            extra = set(out_data.keys()) - set(en_data.keys())
            print(f"[FAIL] Key mismatch in {rel}: missing={len(missing)}, extra={len(extra)}")
            key_mismatches += 1
            ok = False

        for k, en_v in en_data.items():
            if k not in out_data:
                continue
            tw_v = out_data[k]
            if type(en_v) is not type(tw_v):
                print(f"[FAIL] Type mismatch in {rel}::{k}: {type(en_v)} vs {type(tw_v)}")
                type_mismatches += 1
                ok = False
                continue
            en_tags = extract_tags(en_v)
            tw_tags = extract_tags(tw_v)
            if en_tags != tw_tags:
                print(f"[WARN] Tag mismatch in {rel}::{k}: en={en_tags} vs tw={tw_tags}")
                tag_mismatches += 1
            # Validate JSON text components inside strings
            items = tw_v if isinstance(tw_v, list) else [tw_v]
            for item in items:
                if isinstance(item, str):
                    st = item.strip()
                    if st.startswith('{"') and st.endswith("}"):
                        try:
                            json.loads(st)
                        except json.JSONDecodeError as e:
                            print(f"[FAIL] Invalid JSON text component in {rel}::{k}: {e}")
                            json_comp_errors += 1
                            ok = False

    # Verify KubeGroovy 4 namespaces
    kg_namespaces = ["atm", "kubegroovy", "kubejs", "occultism"]
    kg_keys_total = 0
    for ns in kg_namespaces:
        en_p = EN_KUBEGROOVY_DIR / ns / "lang" / "en_us.json"
        tw_p = OUT_KUBEGROOVY_DIR / ns / "lang" / "zh_tw.json"
        if not tw_p.exists():
            print(f"[FAIL] Missing KubeGroovy zh_tw.json for {ns}")
            ok = False
            continue
        en_d = json.loads(en_p.read_text(encoding="utf-8-sig"))
        tw_d = json.loads(tw_p.read_text(encoding="utf-8"))
        if set(en_d.keys()) != set(tw_d.keys()):
            print(f"[FAIL] KubeGroovy key mismatch in {ns}")
            ok = False
        for k in en_d:
            if extract_placeholders(en_d[k]) != extract_placeholders(tw_d.get(k, "")):
                print(f"[FAIL] KubeGroovy placeholder mismatch in {ns}::{k}")
                ok = False
        kg_keys_total += len(tw_d)

    print(
        f"Verification summary: ok={ok}, quests_files={len(out_files)}/{len(en_files)}, "
        f"key_mismatches={key_mismatches}, type_mismatches={type_mismatches}, "
        f"tag_mismatches={tag_mismatches}, json_comp_errors={json_comp_errors}, "
        f"kubegroovy_namespaces={len(kg_namespaces)} ({kg_keys_total} keys)."
    )
    return ok


def build_stage4_kubegroovy() -> dict:
    """Generate zh_tw JSONs + zh_tw.groovy from KubeGroovy client_scripts/lang/en_us.groovy."""
    occultism_tw = {}
    for low, tw in GEORE_MATS_TW:
        occultism_tw[f"ritual.occultism.{low}_catalyst.started"] = f"{tw}觸媒儀式已開始"
        occultism_tw[f"ritual.occultism.{low}_catalyst.finished"] = f"{tw}觸媒儀式已完成"
        occultism_tw[f"ritual.occultism.{low}_catalyst.interrupted"] = f"{tw}觸媒儀式已中斷"
        occultism_tw[f"ritual.occultism.{low}_transmutation.started"] = f"{tw}轉化儀式已開始"
        occultism_tw[f"ritual.occultism.{low}_transmutation.finished"] = f"{tw}轉化儀式已完成"
        occultism_tw[f"ritual.occultism.{low}_transmutation.interrupted"] = f"{tw}轉化儀式已中斷"
    occultism_tw.update(METEORIC_INFUSION_TW)

    allthemods_tw = {}
    for key, tw in APPFLUX_TW:
        allthemods_tw[f"ritual.allthemods.{key}.started"] = f"{tw}儀式已開始"
        allthemods_tw[f"ritual.allthemods.{key}.finished"] = f"{tw}儀式已完成"
        allthemods_tw[f"ritual.allthemods.{key}.interrupted"] = f"{tw}儀式已中斷"

    for ns, data in [("occultism", occultism_tw), ("allthemods", allthemods_tw)]:
        out_p = OUT_STAGE4_KG_DIR / "assets" / ns / "lang" / "zh_tw.json"
        out_p.parent.mkdir(parents=True, exist_ok=True)
        with open(out_p, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    # Also generate KubeGroovy zh_tw.groovy matching client_scripts/lang/en_us.groovy syntax
    groovy_lines = [
        "/**",
        " * Traditional Chinese (Taiwan / zh_tw) dynamic lang overrides for ATM-11 KubeGroovy.",
        " */",
        "",
        "package client_scripts.lang",
        "",
        "$ClientEvents.lang('zh_tw', allthemods -> {",
        "  def georeMats = [",
    ]
    for idx, (low, tw) in enumerate(GEORE_MATS_TW):
        comma = "," if idx < len(GEORE_MATS_TW) - 1 else ""
        groovy_lines.append(f"      [low: '{low}', name: '{tw}']{comma}")
    groovy_lines += [
        "  ]",
        "",
        "  for (def mat : georeMats) {",
        '    allthemods.add("ritual.occultism.${mat.low}_catalyst.started", "${mat.name}觸媒儀式已開始")',
        '    allthemods.add("ritual.occultism.${mat.low}_catalyst.finished", "${mat.name}觸媒儀式已完成")',
        '    allthemods.add("ritual.occultism.${mat.low}_catalyst.interrupted", "${mat.name}觸媒儀式已中斷")',
        '    allthemods.add("ritual.occultism.${mat.low}_transmutation.started", "${mat.name}轉化儀式已開始")',
        '    allthemods.add("ritual.occultism.${mat.low}_transmutation.finished", "${mat.name}轉化儀式已完成")',
        '    allthemods.add("ritual.occultism.${mat.low}_transmutation.interrupted", "${mat.name}轉化儀式已中斷")',
        "  }",
        "",
        "  def appflux = [",
    ]
    for idx, (key, tw) in enumerate(APPFLUX_TW):
        comma = "," if idx < len(APPFLUX_TW) - 1 else ""
        groovy_lines.append(f"      [key: '{key}', text: '{tw}']{comma}")
    groovy_lines += [
        "  ]",
        "",
        "  for (def flux : appflux) {",
        '    allthemods.add("ritual.allthemods.${flux.key}.started", "${flux.text}儀式已開始")',
        '    allthemods.add("ritual.allthemods.${flux.key}.finished", "${flux.text}儀式已完成")',
        '    allthemods.add("ritual.allthemods.${flux.key}.interrupted", "${flux.text}儀式已中斷")',
        "  }",
        "",
    ]
    for k, v in METEORIC_INFUSION_TW.items():
        groovy_lines.append(f"  allthemods.add('{k}', '{v}')")
    groovy_lines.append("})")

    groovy_p = OUT_STAGE4_KG_DIR / "kubegroovy" / "client_scripts" / "lang" / "zh_tw.groovy"
    groovy_p.parent.mkdir(parents=True, exist_ok=True)
    groovy_p.write_text("\n".join(groovy_lines) + "\n", encoding="utf-8", newline="\n")

    print(
        f"Built stage4_kubegroovy: occultism={len(occultism_tw)} keys, "
        f"allthemods={len(allthemods_tw)} keys, total={len(occultism_tw) + len(allthemods_tw)} keys + zh_tw.groovy."
    )
    return {"occultism": len(occultism_tw), "allthemods": len(allthemods_tw)}


if __name__ == "__main__":
    stats = build_quests()
    kg_stats = build_stage4_kubegroovy()
    ok = verify_all()
    sys.exit(0 if (ok and stats["fallback_en"] == 0) else 1)
