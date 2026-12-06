#!/usr/bin/env python3
"""
ATM-11 0.16.0-beta Traditional Chinese (zh_tw) Build-Time Static QA Gate (Gate 1)
Generates atm11-zh-tw-project/dist/QA_REPORT.md and exits 0 only if all thresholds pass.
"""

import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path(r"c:\Users\ben\AppData\Roaming\PrismLauncher\instances\All the Mods 11 - ATM11")
MODS_DIR = WORKSPACE / "minecraft" / "mods"
EN_QUESTS_DIR = WORKSPACE / "minecraft" / "config" / "ftbquests" / "quests" / "lang" / "en_us"
EN_KG_DIR = WORKSPACE / "minecraft" / "kubegroovy" / "assets"

PROJECT_DIR = WORKSPACE / "atm11-zh-tw-project"
DIST_DIR = PROJECT_DIR / "dist"
RP_ZIP = DIST_DIR / "ATM11-zh_tw-ResourcePack.zip"
INST_ZIP = DIST_DIR / "ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip"
TW_QUESTS_DIR = PROJECT_DIR / "quests" / "config" / "ftbquests" / "quests" / "lang" / "zh_tw"
TW_KG_DIR = PROJECT_DIR / "quests" / "kubegroovy" / "assets"
STAGE4_KG_DIR = PROJECT_DIR / "stage4_kubegroovy" / "assets"
QA_REPORT_PATH = DIST_DIR / "QA_REPORT.md"

CORE_MODS = [
    "jei",
    "ftbquests",
    "ftbchunks",
    "ftblibrary",
    "framedblocks",
    "atmcompat",
    "ae2",
    "allthemodium",
    "apotheosis",
    "mekanism",
]

# Gate 1 thresholds
MIN_CORE_COV = 100.0
MIN_NON_CHISEL_COV = 98.0
MIN_CHISEL_COV = 95.0

# Accurate Java printf placeholder regex (handles %s, %1$s, % s, %.2f, %d, etc., avoids "50% growth" / "100% or less")
PRINTF_RE = re.compile(r'%(?:(\d+)\$)?([-#+0,(<]*| (?=s(?![a-zA-Z])))?(\d+)?(\.\d+)?([sSdoxXeEfgG%])')
BRACE_RE = re.compile(r'\{(\d+)(?:,[^}]+)?\}')
FTB_TAG_RE = re.compile(r'\{@pagebreak\}|\{image:[^}]+\}')

# Try OpenCC for zero-false-positive Simplified Chinese leak detection
try:
    from opencc import OpenCC
    _S2T = OpenCC("s2t")
except Exception:
    _S2T = None

# Strictly Simplified-only characters that never appear in standard Taiwan Traditional Chinese
# Used as fallback if OpenCC is unavailable, or combined with cp950 check.
STRICT_SIMP_CHARS = set(
    "为这们国学体设经动问时实进产说种对开点间义关机现车长门头见东马风电龙鸟鱼贝页飞馆饭"
    "发变话请让给从过还进远连选通达运道遗边迈迁迟迎近返追退送适逃逆透逐递途速造逢遍遇"
    "键铁铜银铝锌锡锰镁铬镍钛钨铀铅铂铸锻锤锅铲锯钻锁锋锐错锦键链销铺铸镜长闭问闲闷"
    "闹闻阀阁阅队阳阴阵阶阻阿附际陆陈降限院除险随隐隔障难离电雾震霜霞露静面页顶项顺须"
    "顽顾顿颁颂预颅领颇颈频颗题额颜愿颠类风飘飞食饥饭饮饰饱饲饵饶饺饼饿馆马驱驳驴驶驻"
    "驼驾骂骄验骏骑骗骚骤骨高鬼魅魔鱼鲁鲜鲤鲸鳄鸟鸡鸣鸭鸿鹅鹤鹰麦麻黄黑默齐齿龄龙龟"
    "击划刘则创删别刮制刷刺刻剂剑剥剧劝办务动励劳势勋匀区医华协单卖卫印却厂历压厌厕厢"
    "厦厨参双发叠变叙叠只叶号叹吓吕吗吨听启吴吸吹吻呀呆呈告呐呕员呛呜呢周味呵呼命咀咏"
    "咆咱哀品哄哇哈响哑哗哟哥哦哪哭哲哺哼唆唇唐唤唬售唯唱啃商啊啡啤啥啦啪喀喂善喇喊喔"
    "喘喜喝喧喷喻嗅嗓嗜嗡嗣嘉嘘嘛嘴嘶嘲嘿器噩噪噬严丧个丰临举义乐乔习乡书买乱争于亏云"
    "亚产亩享京亲亿仅从仑仓仪们价众优伙会伞伟传伤伦伪伯伴伸似但位低住体何余佛作你佣佩"
    "佳使来例供依侠侣侥侦侧侨侪侬侮侯侵便促俄俊俏俐俗保信俩修俯俱仓个倍倒倔候倚借倡倦"
    "债倾假伟偏做停健偶偷偿储催傲傻像僚僧僵僻儒优儿允元兄充兆先光克免兑党兰关兴兹养兼"
    "兽内冈册再写军农冠冤冬冯冰冲决况冷冻净凄准凉凌减凑凛凝几凡凤凭凯凰凳凶凸凹出击函"
)
# Refine STRICT_SIMP_CHARS to ONLY characters not encodable in Big5/cp950 (guaranteed non-TW!)
def _is_cp950(ch: str) -> bool:
    try:
        ch.encode("cp950")
        return True
    except UnicodeEncodeError:
        return False

NON_BIG5_SIMP_FALLBACK = {ch for ch in STRICT_SIMP_CHARS if not _is_cp950(ch)}


def detect_simplified_leaks(text: str):
    """Return list of strictly Simplified Chinese chars in text (non-Big5 AND converts under s2t)."""
    leaks = []
    if _S2T is not None:
        # Check CJK characters not in Big5/cp950 that OpenCC s2t actually changes
        for ch in set(text):
            if "\u4e00" <= ch <= "\u9fff" and not _is_cp950(ch):
                conv = _S2T.convert(ch)
                if conv != ch:
                    leaks.append(ch)
    else:
        for ch in set(text):
            if ch in NON_BIG5_SIMP_FALLBACK:
                leaks.append(ch)
    return sorted(leaks)


def is_untranslated_english_sentence(en_v: str, tw_v: str) -> bool:
    """Detect zh_tw[k] == en_us[k] for multi-word English sentences (> 15 chars, >= 3 ASCII words)."""
    if tw_v != en_v:
        return False
    s = en_v.strip()
    if len(s) <= 15:
        return False
    # Strip formatting tags, color codes, placeholders, URLs
    cleaned = re.sub(r'\{[^}]+\}', ' ', s)
    cleaned = re.sub(r'§.|&[0-9a-fklmnor]|&#[0-9a-fA-F]{6}', ' ', cleaned)
    cleaned = re.sub(r'https?://\S+', ' ', cleaned)
    cleaned = re.sub(r'%[0-9$]*[a-zA-Z%]', ' ', cleaned)
    words = re.findall(r'[A-Za-z]{2,}', cleaned)
    if len(words) < 3:
        return False
    # Exclude strings that are mostly Title Case proper nouns / item IDs (e.g. "All The Mods 11")
    lowercase_words = [w for w in words if w.islower()]
    if len(lowercase_words) < 2:
        return False
    return True


def parse_printf_args(text: str):
    args = []
    implicit_idx = 0
    for m in PRINTF_RE.finditer(text):
        conv = m.group(5)
        if conv == "%":
            continue
        if m.group(1):
            idx = int(m.group(1))
        else:
            implicit_idx += 1
            idx = implicit_idx
        args.append((idx, conv))
    return args


def check_placeholder_compat(en_v: str, tw_v: str):
    en_p = parse_printf_args(en_v)
    tw_p = parse_printf_args(tw_v)
    en_map = {idx: conv for idx, conv in en_p}
    tw_indices = {idx for idx, _ in tw_p}
    en_indices = set(en_map.keys())
    if tw_indices != en_indices:
        return f"printf indices en={sorted(en_indices)} vs tw={sorted(tw_indices)}"
    for idx, conv in tw_p:
        en_conv = en_map.get(idx)
        if en_conv != conv and not (conv == "s" and en_conv in ("s", "d", "f")):
            return f"printf type at #{idx}: en=%{en_conv} vs tw=%{conv}"
    en_b = {int(m.group(1)) for m in BRACE_RE.finditer(en_v)}
    tw_b = {int(m.group(1)) for m in BRACE_RE.finditer(tw_v)}
    en_choice_only = {int(m.group(1)) for m in re.finditer(r'\{(\d+),choice,[^}]+\}', en_v)}
    if tw_b != en_b:
        missing_b = en_b - tw_b
        extra_b = tw_b - en_b
        if extra_b or (missing_b - en_choice_only):
            return f"brace indices en={sorted(en_b)} vs tw={sorted(tw_b)}"
    return None


def parse_json5_lenient(text: str):
    out = []
    i = 0
    n = len(text)
    in_str = False
    esc = False
    while i < n:
        ch = text[i]
        if in_str:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            i += 1
        else:
            if ch == '"':
                in_str = True
                out.append(ch)
                i += 1
            elif ch == "/" and i + 1 < n and text[i + 1] == "/":
                while i < n and text[i] != "\n":
                    i += 1
            elif ch == "/" and i + 1 < n and text[i + 1] == "*":
                i += 2
                while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                    i += 1
                i += 2
            else:
                out.append(ch)
                i += 1
    s = "".join(out)
    tokens = []
    i = 0
    n = len(s)
    in_str = False
    esc = False
    while i < n:
        ch = s[i]
        if in_str:
            tokens.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            i += 1
        else:
            if ch == '"':
                in_str = True
                tokens.append(ch)
                i += 1
            else:
                if ch.isalpha() or ch == "_":
                    j = i
                    while j < n and (s[j].isalnum() or s[j] in "_.-"):
                        j += 1
                    k = j
                    while k < n and s[k] in " \t":
                        k += 1
                    if k < n and s[k] == ":" and s[i:j] not in ("true", "false", "null"):
                        tokens.append(f'"{s[i:j]}"')
                        i = j
                        continue
                tokens.append(ch)
                i += 1
    s2 = "".join(tokens)
    s3 = re.sub(r",(\s*[}\]])", r"\1", s2)
    return json.loads(s3)


def check_balance(text: str):
    in_str = False
    esc = False
    stack = []
    for idx, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in "{[":
                stack.append(ch)
            elif ch == "}":
                if not stack or stack[-1] != "{":
                    return f"Unmatched '}}' at char {idx}"
                stack.pop()
            elif ch == "]":
                if not stack or stack[-1] != "[":
                    return f"Unmatched ']' at char {idx}"
                stack.pop()
    if in_str:
        return "Unclosed string literal"
    if stack:
        return f"Unclosed delimiters: {stack}"
    return None


def load_jar_langs():
    ns_en = {}
    ns_builtin_tw = {}
    jar_count = 0
    for jar_path in sorted(MODS_DIR.glob("*.jar")):
        jar_count += 1
        try:
            with zipfile.ZipFile(jar_path, "r") as zf:
                for name in zf.namelist():
                    m_en = re.match(r"^assets/([^/]+)/lang/en_us\.json$", name)
                    m_tw = re.match(r"^assets/([^/]+)/lang/zh_tw\.json$", name)
                    if m_en or m_tw:
                        ns = (m_en or m_tw).group(1)
                        raw = zf.read(name).decode("utf-8-sig", errors="replace")
                        try:
                            data = json.loads(raw)
                        except Exception:
                            cleaned = re.sub(r",\s*([}\]])", r"\1", raw)
                            try:
                                data = json.loads(cleaned)
                            except Exception:
                                continue
                        if isinstance(data, dict):
                            clean = {k: v for k, v in data.items() if isinstance(v, str)}
                            if m_en:
                                ns_en.setdefault(ns, {}).update(clean)
                            else:
                                ns_builtin_tw.setdefault(ns, {}).update(clean)
        except Exception:
            pass
    return ns_en, ns_builtin_tw, jar_count


def main():
    failures = []
    warnings = []

    ns_en, ns_builtin_tw, jar_count = load_jar_langs()
    total_jar_en_keys = sum(len(v) for v in ns_en.values())

    # Load KubeGroovy en_us
    kg_en = {}
    for ef in sorted(EN_KG_DIR.glob("*/lang/en_us.json")):
        ns = ef.parent.parent.name
        kg_en[ns] = json.loads(ef.read_text(encoding="utf-8-sig"))

    # Inspect Resource Pack ZIP
    if not RP_ZIP.exists():
        print(f"FATAL: Missing {RP_ZIP}", file=sys.stderr)
        sys.exit(2)

    rp_ns = {}
    syntax_errors = []
    empty_errors = []
    corrupt_errors = []
    ph_errors = []
    simp_leaks = []
    en_leaks = []
    pack_mcmeta = {}
    has_pack_png = False

    # Guidebooks inside Resource Pack
    gb_patchouli_files = 0
    gb_guideme_files = 0
    gb_other_files = 0
    gb_namespaces = set()
    gb_syntax_errors = []
    gb_simp_leaks = []

    with zipfile.ZipFile(RP_ZIP, "r") as zf:
        names = zf.namelist()
        has_pack_png = "pack.png" in names
        if "pack.mcmeta" not in names:
            failures.append("ResourcePack missing pack.mcmeta")
        else:
            pack_mcmeta = json.loads(zf.read("pack.mcmeta").decode("utf-8"))
            p_obj = pack_mcmeta.get("pack", {})
            if p_obj.get("min_format") != 84:
                failures.append(f"pack.mcmeta min_format != 84: {p_obj}")

        # Validate Guidebook files inside Resource Pack (Patchouli / GuideME / Modonomicon)
        for n in sorted(names):
            if n.endswith("/"):
                continue
            parts = n.split("/")
            if len(parts) < 4 or parts[0] != "assets":
                continue
            ns = parts[1]
            # Patchouli: assets/<ns>/patchouli_books/<book>/zh_tw/**/*.json
            if "patchouli_books" in parts and "zh_tw" in parts and n.endswith(".json"):
                gb_patchouli_files += 1
                gb_namespaces.add(ns)
                try:
                    raw = zf.read(n).decode("utf-8")
                    json.loads(raw)
                    if "\ufffd" in raw:
                        gb_syntax_errors.append((n, "U+FFFD corruption"))
                    leaks = detect_simplified_leaks(raw)
                    if leaks:
                        gb_simp_leaks.append((n, "".join(leaks)))
                except Exception as e:
                    gb_syntax_errors.append((n, f"JSON error: {e}"))
            # GuideME: assets/<ns>/(ae2guide|guides|guideme|<custom>)/.../_zh_tw/**/*.md
            elif any("_zh_tw" in p for p in parts) and n.endswith(".md"):
                gb_guideme_files += 1
                gb_namespaces.add(ns)
                try:
                    raw = zf.read(n).decode("utf-8")
                    if "\ufffd" in raw:
                        gb_syntax_errors.append((n, "U+FFFD corruption"))
                    # Check YAML frontmatter delimiter balance if starts with ---
                    lines_md = raw.splitlines()
                    if lines_md and lines_md[0].strip() == "---":
                        if not any(l.strip() == "---" for l in lines_md[1:]):
                            gb_syntax_errors.append((n, "Unclosed YAML frontmatter ---"))
                    leaks = detect_simplified_leaks(raw)
                    if leaks:
                        gb_simp_leaks.append((n, "".join(leaks)))
                except Exception as e:
                    gb_syntax_errors.append((n, f"Decode error: {e}"))
            elif ("modonomicon" in parts or "books" in parts) and "zh_tw" in parts and n.endswith(".json"):
                gb_other_files += 1
                gb_namespaces.add(ns)
                try:
                    raw = zf.read(n).decode("utf-8")
                    json.loads(raw)
                except Exception as e:
                    gb_syntax_errors.append((n, f"JSON error: {e}"))

        lang_files = sorted(n for n in names if re.match(r"^assets/[^/]+/lang/zh_tw\.json$", n))
        for lf in lang_files:
            ns = lf.split("/")[1]
            try:
                data = json.loads(zf.read(lf).decode("utf-8"))
            except Exception as e:
                syntax_errors.append((lf, str(e)))
                continue
            if not isinstance(data, dict):
                syntax_errors.append((lf, f"Root type {type(data).__name__}"))
                continue
            rp_ns[ns] = data
            en_map = dict(ns_en.get(ns, {}))
            if ns in kg_en:
                en_map.update(kg_en[ns])
            for k, v in data.items():
                if not isinstance(v, str):
                    syntax_errors.append((f"{ns}:{k}", f"Non-string value {type(v).__name__}"))
                    continue
                if v == "" and en_map.get(k, "") != "":
                    empty_errors.append((ns, k))
                    continue
                if "\ufffd" in v:
                    corrupt_errors.append((ns, k))
                leaks = detect_simplified_leaks(v)
                if leaks:
                    simp_leaks.append((ns, k, "".join(leaks), v[:80]))
                if k in en_map:
                    err = check_placeholder_compat(en_map[k], v)
                    if err:
                        ph_errors.append((ns, k, err, en_map[k][:100], v[:100]))
                    if is_untranslated_english_sentence(en_map[k], v):
                        en_leaks.append((ns, k, v[:100]))

    # Coverage calculations
    ns_stats = {}
    total_eff_cov = 0
    total_rp_cov = 0
    for ns, en_map in ns_en.items():
        rp_map = rp_ns.get(ns, {})
        bi_map = ns_builtin_tw.get(ns, {})
        rp_c = sum(1 for k in en_map if k in rp_map)
        eff_c = sum(1 for k in en_map if k in rp_map or k in bi_map)
        ns_stats[ns] = (eff_c, len(en_map), rp_c)
        total_eff_cov += eff_c
        total_rp_cov += rp_c

    chisel_eff, chisel_en, _ = ns_stats.get("chisel", (0, 0, 0))
    chisel_pct = (chisel_eff / chisel_en * 100.0) if chisel_en else 100.0

    non_chisel_en = total_jar_en_keys - chisel_en
    non_chisel_eff = total_eff_cov - chisel_eff
    non_chisel_pct = (non_chisel_eff / non_chisel_en * 100.0) if non_chisel_en else 100.0
    overall_pct = (total_eff_cov / total_jar_en_keys * 100.0) if total_jar_en_keys else 100.0

    # Core mods check
    core_results = []
    for cm in CORE_MODS:
        if cm not in ns_en:
            core_results.append((cm, None, None, None, "N/A (not in pack)"))
        else:
            eff_c, en_c, _ = ns_stats[cm]
            pct = (eff_c / en_c * 100.0) if en_c else 100.0
            status = "PASS" if pct >= MIN_CORE_COV else "FAIL"
            core_results.append((cm, eff_c, en_c, pct, status))
            if status == "FAIL":
                failures.append(f"Core mod `{cm}` coverage {pct:.2f}% ({eff_c}/{en_c}) < {MIN_CORE_COV}%")

    if non_chisel_pct < MIN_NON_CHISEL_COV:
        failures.append(f"Overall non-chisel coverage {non_chisel_pct:.2f}% < {MIN_NON_CHISEL_COV}%")
    if chisel_pct < MIN_CHISEL_COV:
        failures.append(f"Chisel coverage {chisel_pct:.2f}% < {MIN_CHISEL_COV}%")

    # FTB Quests verification
    en_q_files = sorted(p.relative_to(EN_QUESTS_DIR) for p in EN_QUESTS_DIR.rglob("*.json5"))
    tw_q_files = sorted(p.relative_to(TW_QUESTS_DIR) for p in TW_QUESTS_DIR.rglob("*.json5")) if TW_QUESTS_DIR.exists() else []
    q_missing_files = sorted(set(en_q_files) - set(tw_q_files))
    q_syntax_errs = []
    q_key_mismatches = []
    q_simp_leaks = []
    q_en_leaks = []
    q_total_en = 0
    q_total_tw = 0

    for rel in en_q_files:
        tw_p = TW_QUESTS_DIR / rel
        if not tw_p.exists():
            continue
        en_raw = (EN_QUESTS_DIR / rel).read_text(encoding="utf-8")
        tw_raw = tw_p.read_text(encoding="utf-8")
        bal = check_balance(tw_raw)
        if bal:
            q_syntax_errs.append((str(rel), bal))
            continue
        try:
            en_d = parse_json5_lenient(en_raw)
            tw_d = parse_json5_lenient(tw_raw)
        except Exception as e:
            q_syntax_errs.append((str(rel), str(e)))
            continue
        q_total_en += len(en_d)
        q_total_tw += len(tw_d)
        if set(en_d.keys()) != set(tw_d.keys()):
            q_key_mismatches.append((str(rel), len(set(en_d) - set(tw_d)), len(set(tw_d) - set(en_d))))
        for k in set(en_d) & set(tw_d):
            ev, tv = en_d[k], tw_d[k]
            if isinstance(tv, str):
                leaks = detect_simplified_leaks(tv)
                if leaks:
                    q_simp_leaks.append((str(rel), k, "".join(leaks)))
                if isinstance(ev, str) and is_untranslated_english_sentence(ev, tv):
                    q_en_leaks.append((str(rel), k, tv[:100]))
            elif isinstance(tv, list) and isinstance(ev, list):
                for idx, item in enumerate(tv):
                    if isinstance(item, str):
                        leaks = detect_simplified_leaks(item)
                        if leaks:
                            q_simp_leaks.append((str(rel), f"{k}[{idx}]", "".join(leaks)))
                        if idx < len(ev) and isinstance(ev[idx], str) and is_untranslated_english_sentence(ev[idx], item):
                            q_en_leaks.append((str(rel), f"{k}[{idx}]", item[:100]))

    if q_missing_files:
        failures.append(f"FTB Quests missing {len(q_missing_files)} files")
    if q_syntax_errs:
        failures.append(f"FTB Quests syntax/balance errors: {len(q_syntax_errs)}")
    if q_key_mismatches:
        failures.append(f"FTB Quests key mismatches: {len(q_key_mismatches)}")

    # KubeGroovy verification
    kg_total_en = sum(len(d) for d in kg_en.values())
    kg_total_tw = 0
    kg_missing = []
    for ns, ed in kg_en.items():
        tf = TW_KG_DIR / ns / "lang" / "zh_tw.json"
        if not tf.exists():
            kg_missing.append(f"Missing {tf}")
            continue
        td = json.loads(tf.read_text(encoding="utf-8"))
        kg_total_tw += sum(1 for k in ed if k in td)
        miss = set(ed) - set(td)
        if miss:
            kg_missing.append(f"{ns}: missing {len(miss)} keys")
    if kg_missing:
        failures.append(f"KubeGroovy gaps: {kg_missing}")

    # Hard error gates
    if syntax_errors:
        failures.append(f"JSON syntax errors: {len(syntax_errors)}")
    if gb_syntax_errors:
        failures.append(f"Guidebook syntax/frontmatter errors: {len(gb_syntax_errors)}")
    if empty_errors:
        failures.append(f"Empty translation values: {len(empty_errors)}")
    if corrupt_errors:
        failures.append(f"Corrupted (U+FFFD) values: {len(corrupt_errors)}")
    if ph_errors:
        failures.append(f"Real placeholder mismatches: {len(ph_errors)}")
    if simp_leaks or q_simp_leaks or gb_simp_leaks:
        failures.append(f"Simplified Chinese leaks: {len(simp_leaks)} mod keys, {len(q_simp_leaks)} quest keys, {len(gb_simp_leaks)} guidebook files")

    # Top remaining gaps (non-chisel)
    remaining_gaps = []
    for ns, (eff_c, en_c, _) in ns_stats.items():
        if ns != "chisel" and eff_c < en_c:
            remaining_gaps.append((en_c - eff_c, ns, eff_c, en_c))
    remaining_gaps.sort(reverse=True)

    # Write QA_REPORT.md
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    overall_status = "PASS" if not failures else "FAIL"
    lines = [
        "# ATM-11 0.16.0-beta Traditional Chinese (`zh_tw`) QA Report (Gate 1)",
        "",
        f"- **Generated**: {now_str}",
        f"- **Gate 1 Verdict**: **{overall_status}**",
        f"- **Resource Pack**: `{RP_ZIP.name}` ({RP_ZIP.stat().st_size:,} bytes, {len(rp_ns)} namespaces, {sum(len(d) for d in rp_ns.values()):,} keys)",
        f"- **pack.mcmeta**: `{json.dumps(pack_mcmeta, ensure_ascii=False)}` | `pack.png`: `{has_pack_png}`",
        "",
        "## 1. Gate 1 Summary Thresholds",
        "",
        "| Check | Result | Target | Status |",
        "| --- | --- | --- | --- |",
        f"| Overall Mod Coverage (all {len(ns_en)} namespaces, {total_jar_en_keys:,} keys) | **{total_eff_cov:,} / {total_jar_en_keys:,} ({overall_pct:.2f}%)** | Informational | INFO |",
        f"| Overall Non-Chisel Mod Coverage ({non_chisel_en:,} keys) | **{non_chisel_eff:,} / {non_chisel_en:,} ({non_chisel_pct:.2f}%)** | >= {MIN_NON_CHISEL_COV:.1f}% | **{'PASS' if non_chisel_pct >= MIN_NON_CHISEL_COV else 'FAIL'}** |",
        f"| Chisel Coverage ({chisel_en:,} keys) | **{chisel_eff:,} / {chisel_en:,} ({chisel_pct:.2f}%)** | >= {MIN_CHISEL_COV:.1f}% | **{'PASS' if chisel_pct >= MIN_CHISEL_COV else 'FAIL'}** |",
        f"| FTB Quests (`.json5`) | **{len(tw_q_files)}/{len(en_q_files)} files, {q_total_tw:,}/{q_total_en:,} keys** | 75/75 (100.0%) | **{'PASS' if not (q_missing_files or q_syntax_errs or q_key_mismatches) else 'FAIL'}** |",
        f"| In-Game Guidebooks (Patchouli / GuideME) | **{len(gb_namespaces)} namespaces: {gb_patchouli_files} Patchouli `.json` + {gb_guideme_files} GuideME `.md` (+{gb_other_files} other)** | 0 errors | **{'PASS' if not (gb_syntax_errors or gb_simp_leaks) else 'FAIL'}** |",
        f"| KubeGroovy Static Lang | **{kg_total_tw}/{kg_total_en} keys (4/4 namespaces)** | 100.0% | **{'PASS' if not kg_missing else 'FAIL'}** |",
        f"| JSON / JSON5 / Guidebook Syntax Errors | **{len(syntax_errors) + len(q_syntax_errs) + len(gb_syntax_errors)}** | 0 | **{'PASS' if not (syntax_errors or q_syntax_errs or gb_syntax_errors) else 'FAIL'}** |",
        f"| Empty / Corrupted (`U+FFFD`) Values | **{len(empty_errors)} empty / {len(corrupt_errors)} corrupt** | 0 | **{'PASS' if not (empty_errors or corrupt_errors) else 'FAIL'}** |",
        f"| Real Placeholder Mismatches | **{len(ph_errors)}** | 0 | **{'PASS' if not ph_errors else 'FAIL'}** |",
        f"| Simplified Chinese Leaks (Non-Big5 `s2t`) | **{len(simp_leaks)} mod / {len(q_simp_leaks)} quest / {len(gb_simp_leaks)} guidebook** | 0 | **{'PASS' if not (simp_leaks or q_simp_leaks or gb_simp_leaks) else 'FAIL'}** |",
        "",
        "## 2. Core High-Frequency Mods (Target: 100.0%)",
        "",
        "| Namespace | Covered / Total | Coverage | Status |",
        "| --- | --- | --- | --- |",
    ]
    for cm, eff_c, en_c, pct, st in core_results:
        if eff_c is None:
            lines.append(f"| `{cm}` | — | — | {st} |")
        else:
            lines.append(f"| `{cm}` | {eff_c:,} / {en_c:,} | {pct:.2f}% | **{st}** |")

    lines.extend([
        "",
        "## 3. Untranslated English Sentence Leak Detector (`zh_tw == en_us`, >15 chars, >=3 words)",
        "",
        f"- **Mod Resource Pack English-identical sentences**: **{len(en_leaks)}**",
        f"- **FTB Quests English-identical sentences**: **{len(q_en_leaks)}**",
        "",
    ])
    if en_leaks:
        by_ns = Counter(ns for ns, _, _ in en_leaks)
        lines.append("Top mod namespaces with English-identical sentences:")
        for ns, cnt in by_ns.most_common(15):
            lines.append(f"- `{ns}`: {cnt}")
        lines.append("")
        lines.append("Sample mod entries (up to 15):")
        for ns, k, val in en_leaks[:15]:
            lines.append(f"- `{ns}` `{k}`: `{val}`")
        lines.append("")
    if q_en_leaks:
        lines.append("Sample FTB Quests entries (up to 15):")
        for rel, k, val in q_en_leaks[:15]:
            lines.append(f"- `{rel}` `{k}`: `{val}`")
        lines.append("")

    if remaining_gaps:
        lines.extend([
            "## 4. Remaining Non-Chisel Mod Gaps",
            "",
            "| Namespace | Missing | Covered / Total |",
            "| --- | --- | --- |",
        ])
        for miss, ns, eff_c, en_c in remaining_gaps[:25]:
            lines.append(f"| `{ns}` | {miss:,} | {eff_c:,} / {en_c:,} |")
        lines.append("")

    if failures:
        lines.extend(["## Failures Requiring Remediation", ""])
        for f in failures:
            lines.append(f"- {f}")
        lines.append("")
        if ph_errors:
            lines.append("### Placeholder Mismatch Details")
            for ns, k, err, ev, tv in ph_errors[:25]:
                lines.append(f"- `{ns}` `{k}`: {err} | EN=`{ev}` | TW=`{tv}`")
            lines.append("")
        if simp_leaks:
            lines.append("### Simplified Chinese Leak Samples (Mods)")
            for ns, k, chs, val in simp_leaks[:25]:
                lines.append(f"- `{ns}` `{k}`: chars=`{chs}` | `{val}`")
            lines.append("")
        if q_simp_leaks:
            lines.append("### Simplified Chinese Leak Samples (Quests)")
            for rel, k, chs in q_simp_leaks[:25]:
                lines.append(f"- `{rel}` `{k}`: chars=`{chs}`")
            lines.append("")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    QA_REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"=== Gate 1 QA Verdict: {overall_status} ===")
    print(f"Overall: {total_eff_cov:,}/{total_jar_en_keys:,} ({overall_pct:.2f}%)")
    print(f"Non-Chisel: {non_chisel_eff:,}/{non_chisel_en:,} ({non_chisel_pct:.2f}%)")
    print(f"Chisel: {chisel_eff:,}/{chisel_en:,} ({chisel_pct:.2f}%)")
    print(f"FTB Quests: {len(tw_q_files)}/{len(en_q_files)} ({q_total_tw:,}/{q_total_en:,} keys)")
    print(f"KubeGroovy: {kg_total_tw}/{kg_total_en}")
    print(f"Errors: syntax={len(syntax_errors)+len(q_syntax_errs)}, empty={len(empty_errors)}, corrupt={len(corrupt_errors)}, ph={len(ph_errors)}, simp={len(simp_leaks)}+{len(q_simp_leaks)}")
    print(f"Untranslated English leaks: mods={len(en_leaks)}, quests={len(q_en_leaks)}")
    print(f"Report written to: {QA_REPORT_PATH}")
    if failures:
        print("FAILURES:")
        for f in failures:
            print("  -", f)
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    main()
