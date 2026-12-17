#!/usr/bin/env python3
"""公開資料重現程式：僅依 data/ 下三個公開 CSV 重現主要統計表（A 官方統計、B 描述、C 交叉、D 敏感度、論文核心表）。

- 不讀取任何私人檔（證據長表、引文、姓名佇列等），也不產出引文檔。
- 分析段落由私人流程 analysis_script.py 原文複製（組成工具 build_public_release.py 存於研究者私人工作區，未公開），計算規則相同。
- 執行：python3 code/reproduce_tables.py
- 輸出：output/analysis_tables_AD.md、output/thesis_key_tables.md、output/reproducibility_check.csv；
  並與 results/ 下私人流程產出之同名表逐表比對。
需求：Python 3.9 以上，只用標準函式庫。
"""
import csv, json, re, sys, statistics, datetime as dt
from collections import Counter, defaultdict
from pathlib import Path

VERSION = "p361-analysis-v1.2-2026-12-17"  # v1.2：僅表格呈現與註記修訂，資料與統計值同 v1.1
REPRO_VERSION = "public-reproduce-v1.0"
ROOT = Path(__file__).resolve().parents[1]
DATA, RES, OUT = ROOT / "data", ROOT / "results", ROOT / "output"
OUT.mkdir(exist_ok=True)

SPECIAL = {"NONE", "NR", "NA", "UD", "UNREAD", "SRCMISS"}
MISSING = {"NR", "UD", "UNREAD", "SRCMISS", ""}   # 缺漏類（NA＝不適用另計；NONE＝確定無，為有效值）
TYPES = ["O1", "O2", "O3", "O4", "O5", "SPECIAL-H4", "MULTI"]
TYPE_LABEL = {"O1": "O1 收取至入帳", "O2": "O2 保管／預借", "O3": "O3 實物處理流程（清運、計量、領用、整理等）",
              "O4": "O4 付款轉付／核銷／發放", "O5": "O5 職務衍生接近（他人持有物，H2）",
              "SPECIAL-H4": "SPECIAL-H4 特殊持有取得", "MULTI": "MULTI 複合"}


def rd(p):
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def wr(p, rows, cols=None):
    cols = cols or (list(rows[0].keys()) if rows else [])
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def plist(v):
    """多選欄位 → list（JSON 陣列字串或分隔字串）。"""
    v = (v or "").strip()
    if v.startswith("["):
        try:
            return [str(x).strip() for x in json.loads(v)]
        except Exception:
            pass
    return [x.strip() for x in re.split(r"[;|；]", v) if x.strip()] if v else []


LOG = []   # 修正紀錄


def log(stage, rule, actor, event, field, orig, new, reason):
    LOG.append(dict(stage=stage, rule_id=rule, actor_id=actor, offense_event_id=event, field=field,
                    original_value=orig, corrected_value=new, reason=reason, program_version=VERSION))


# ───────────────────────── 數值解析（二.1／二.2） ─────────────────────────
NUM_RE = re.compile(r"^(?:新臺幣|新台幣)?\s*([0-9][0-9,]*(?:\.[0-9]+)?)\s*(?:元|次|日|天)?$")


def parse_num(raw):
    """回傳 (num, status, lower_bound)。
    status：數值 / 約略 / 非金錢 / 文字 / NR / UD / NA / UNREAD / SRCMISS / 空白。
    只有可由文字直接確認之明確數字才給 num；缺漏、約略、描述文字一律 num=None，絕不以 0 代替。"""
    s = (raw or "").strip()
    if s == "":
        return None, "空白", None
    if s in SPECIAL:
        return None, s, None
    m = NUM_RE.match(s.replace("　", " "))
    if m:
        return float(m.group(1).replace(",", "")), "數值", None
    m = re.match(r"^約?([0-9][0-9,]*)\s*餘\s*(次|日|元)?$", s) or re.match(r"^([0-9]+)餘次$", s)
    if m:
        return None, "約略", float(m.group(1).replace(",", ""))
    if s.startswith("約") or "餘" in s:
        n = re.search(r"[0-9][0-9,]*", s)
        if re.search(r"[枚件個箱包公斤噸台]", s):
            return None, "非金錢", None
        return None, "約略", float(n.group(0).replace(",", "")) if n else None
    if re.search(r"[枚件個箱包公斤噸台]", s) and not re.search(r"元", s):
        return None, "非金錢", None
    return None, "文字", None


def fmt(x):
    if x is None:
        return ""
    return str(int(x)) if float(x).is_integer() else f"{x:.2f}"



# ───────────────────────── 讀入公開資料並還原分析所需型別 ─────────────────────────
M = rd(DATA / "actor_case_public.csv")
E = rd(DATA / "offense_event_public.csv")


def num(v):
    return float(v) if v not in ("", None) else None


for e in E:
    for f in ("event_property_value_num", "act_count_stated_num", "offense_days_num", "act_count_stated_lb"):
        e[f] = num(e[f])
    e["method_codes"] = plist(e["method_codes"])
    e["concealment_list"] = plist(e["concealment_type"])
EVT = defaultdict(list)
for e in E:
    EVT[e["actor_id"]].append(e)
for m in M:
    m["n_elig_events"] = int(m["n_elig_events"])
    m["n_elig_event_groups"] = int(m["n_elig_event_groups"])
    m["elig_span_days_max"] = int(m["elig_span_days_max"]) if m["elig_span_days_max"] else None
    for f in ("actor_proceeds_target_num", "joint_offense_total_num"):
        m[f] = num(m[f])
    for f in ("legal_count_target_established", "legal_count_target_final", "legal_count_all"):
        m[f + "_num"] = parse_num(m[f])[0]
    m["_elig"] = [e for e in EVT[m["actor_id"]] if e["main_analysis"] == "yes"]
INC = [m for m in M if m["analysis_include"] == "yes"]
inc_ids = {m["actor_id"] for m in INC}
EINC = [e for e in E if e["actor_id"] in inc_ids]
EMAIN = [e for e in EINC if e["main_analysis"] == "yes"]
dedup_units = {}
for m in INC:
    key = m["joint_component"] or m["actor_id"]
    v = float(m["elig_value_sum_v2"]) if m["elig_value_sum_v2"] else None
    if key not in dedup_units:
        dedup_units[key] = v
    elif v is not None:
        dedup_units[key] = max(v, dedup_units[key] or 0) if dedup_units[key] is not None else v

CHECKS = []


def chk(name, ok, detail):
    CHECKS.append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail))


chk("事實來源判決數", len({m["fact_source_judgment"] for m in INC}) == 73, len({m["fact_source_judgment"] for m in INC}))
chk("actor-case 數", len(INC) == 83, len(INC))
chk("符合資格事件數", len(EMAIN) == 89, len(EMAIN))

# ═════════════════════════ 分析 ═════════════════════════
TABLES = {}   # name -> (sheet_group, title, list-of-dict rows, note)


def T(group, name, title, rows, note=""):
    TABLES[name] = (group, title, rows, note)


def single_dist(rows, f, label=None, order=None):
    vals = [r[f] if not isinstance(r[f], list) else r[f] for r in rows]
    n = len(rows)
    c = Counter(vals)
    miss = sum(c[k] for k in c if k in MISSING)
    na = c.get("NA", 0)
    valid = n - miss - na
    out = []
    keys = order or sorted(c, key=lambda k: (-c[k], str(k)))
    for k in keys:
        if k in MISSING or k == "NA":
            continue
        out.append({"變項": label or f, "類別": k, "筆數": c.get(k, 0), "全樣本%": f"{100 * c.get(k, 0) / n:.1f}",
                    "有效分母": valid, "有效%": f"{100 * c.get(k, 0) / valid:.1f}" if valid else "", "缺漏率%": ""})
    for k in ("NR", "UD", "UNREAD", "SRCMISS", "", "NA"):
        if c.get(k):
            out.append({"變項": label or f, "類別": f"〔{k or '空白'}〕", "筆數": c[k], "全樣本%": f"{100 * c[k] / n:.1f}",
                        "有效分母": "", "有效%": "", "缺漏率%": ""})
    out.append({"變項": label or f, "類別": "合計 n", "筆數": n, "全樣本%": "100.0", "有效分母": valid, "有效%": "",
                "缺漏率%": f"{100 * miss / n:.1f}" + (f"（另不適用 NA {na}）" if na else "")})
    return out


def multi_dist(rows, f, label=None, getter=None):
    n = len(rows)
    lists = [getter(r) if getter else plist(r[f]) for r in rows]
    miss = sum(1 for L in lists if not L or all(x in MISSING for x in L))
    nonev = sum(1 for L in lists if L and all(x == "NONE" for x in L))
    valid = n - miss
    c = Counter(x for L in lists for x in sorted(set(L)) if x not in MISSING)
    out = [{"變項": (label or f) + "〔複選〕", "類別": k, "筆數": v, "有效分母": valid,
            "有效百分比": f"{100 * v / valid:.1f}" if valid else ""} for k, v in c.most_common()]
    out.append({"變項": (label or f) + "〔複選〕", "類別": "合計 n", "筆數": n, "有效分母": valid,
                "有效百分比": f"缺漏率 {100 * miss / n:.1f}%（NR/UD 等）；確定無（NONE）{nonev}；複選百分比總和可>100"})
    return out


def q(vals):
    v = sorted(vals)
    if not v:
        return dict(n=0, median="", q1="", q3="", min="", max="")
    qs = statistics.quantiles(v, n=4, method="inclusive") if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), median=fmt(statistics.median(v)), q1=fmt(qs[0]), q3=fmt(qs[2]), min=fmt(v[0]), max=fmt(v[-1]))


def numsum(rows, key, label, n_total=None):
    vals = [r[key] for r in rows if r[key] not in (None, "")]
    vals = [float(x) for x in vals]
    d = q(vals)
    n_total = n_total if n_total is not None else len(rows)
    return {"變項": label, "n（全部）": n_total, "有效 n": d["n"], "缺漏 n": n_total - d["n"],
            "缺漏率%": f"{100 * (n_total - d['n']) / n_total:.1f}" if n_total else "", "中位數": d["median"],
            "Q1": d["q1"], "Q3": d["q3"], "最小": d["min"], "最大": d["max"]}


def actor_type(m):
    t = m["opportunity_type_actor"]
    return "MULTI" if t.startswith("MULTI") else t


for m in M:
    m["type"] = actor_type(m)
    m["statute"] = "／".join(plist(m["court_target_statute"]))
    m["value_num"] = float(m["elig_value_sum_v2"]) if m["elig_value_sum_v2"] else None
    # 二.8：含未納入主分析事件之 actor，actor 層級所得與法律罪數無法分離至符合事件 → 不入相關數值統計
    m["has_ineligible_events"] = "yes" if len(m["_elig"]) < len(EVT[m["actor_id"]]) else "no"
    sep = m["has_ineligible_events"] == "no"
    m["actor_level_scope"] = "僅含符合事件" if sep else "含未納入主分析之事件（無法分離，數值不入統計）"
    m["proceeds_num"] = m["actor_proceeds_target_num"] if sep else None
    m["lc_est_num"] = m["legal_count_target_established_num"] if sep else None
    m["lc_fin_num"] = m["legal_count_target_final_num"] if sep else None
    if not sep and m["analysis_include"] == "yes":
        log("二.8（3.6.1）actor 層級範圍", "SCOPE-INELIG", m["actor_id"], "", "actor_proceeds_target／legal_count_target_*",
            f"{m['actor_proceeds_target']}／{m['legal_count_target_established']}／{m['legal_count_target_final']}", "不入數值統計",
            "actor 另有未納入主分析之事件（職務接近不明），actor 層級所得與法律罪數無法分離至符合事件")
    m["span"] = m["elig_span_days_max"]
    m["concealed"] = ("yes" if any(x not in MISSING | {"NONE"} for e in m["_elig"] for x in e["concealment_list"])
                      else "NONE" if all(e["concealment_list"] == ["NONE"] for e in m["_elig"]) and m["_elig"] else "NR")


def span_cat(m):
    s = m["span"]
    if s is None:
        return "UD"
    if m["elig_period_precision"] in ("年", "約略", "UD"):
        pre = "（期間精度：%s）" % m["elig_period_precision"]
    else:
        pre = ""
    c = "1 單日" if s <= 1 else "2 2–30 日" if s <= 30 else "3 31–365 日" if s <= 365 else "4 逾 1 年"
    return c


for m in M:
    m["span_cat"] = span_cat(m)

# ---------- A. 官方統計 ----------
H = [h for h in rd(DATA / "official_statistics_aac_public.csv") if h["basis"] == "AAC_indictment_analysis"]
YEARS = [str(y) for y in range(105, 115)]
GR = ["G1_簡任", "G2_薦任", "G3_委任以下", "G4_約聘僱", "G5_民代/委託"]
AG = ["A1_中央行政", "A2_地方行政", "A3_中央民意", "A4_地方民意"]
TGT = {"ACU§4-1-1": "貪§4Ⅰ①", "ACU§5-1-1": "貪§5Ⅰ①", "ACU§6-1-3": "貪§6Ⅰ③"}


def hv(table, year, row, col):
    for h in H:
        if h["table"] == table and h["year"] == year and h["row_key"] == row and h["col_key"] == col:
            return float(h["value"]) if h["value"] not in ("",) else None
    return None


TGT3 = list(TGT)   # 目標罪名範圍：§4Ⅰ①、§5Ⅰ①、§6Ⅰ③（官方各表一律以此三款為「目標罪名」）
OFF_BASE = ("來源：廉政署年報起訴書分析附表；單位：起訴人次；罪名：起訴書所列最重罪（一人涉多法條以最重罪歸類）；"
            "時點：起訴年度 105–114；空白：原表空白或「–」不推估，加總與比例計算時以 0 計（非估計值）。")


def osum(tb, st_list, col, years=YEARS):
    return sum(hv(tb, y, st, col) or 0 for y in years for st in st_list)


a1 = []
for key, sts, lab in [(st, [st], TGT[st]) for st in TGT3] + [("T3", TGT3, "目標罪名合計（三款）"), ("TOTAL", ["TOTAL"], "全部法條（總計）")]:
    for y in YEARS + ["合計"]:
        yrs = YEARS if y == "合計" else [y]
        row = {"罪名": lab, "年度": y}
        for c in ["TOTAL"] + GR + AG:
            tb = "statute×total" if c == "TOTAL" else ("statute×grade" if c in GR else "statute×agency")
            vs = [hv(tb, yy, st, c) for yy in yrs for st in sts]
            row[c] = (fmt(sum(v for v in vs if v is not None)) if any(v is not None for v in vs) else "（空白）") + \
                     ("＊" if (y == "合計" or len(sts) > 1) and any(v is None for v in vs) and any(v is not None for v in vs) else "")
        a1.append(row)
T("A", "A1", "A1 目標罪名之官等與服務機關分布（105–114 年，人次）", a1,
  "罪名範圍：§4Ⅰ①、§5Ⅰ①、§6Ⅰ③ 各款、三款合計及全部法條。" + OFF_BASE + "「＊」＝加總中含原表空白格。")
a3 = []
for y in YEARS + ["合計"]:
    yrs = YEARS if y == "合計" else [y]
    for g in GR:
        tot = osum("statute×grade", ["TOTAL"], g, yrs)
        row = {"年度": y, "官等": g, "分母：該官等全部罪名起訴人次": fmt(tot)}
        for st in TGT3:
            v = osum("statute×grade", [st], g, yrs)
            row[TGT[st] + " 人次"] = fmt(v); row[TGT[st] + " %"] = f"{100 * v / tot:.1f}" if tot else ""
        v = osum("statute×grade", TGT3, g, yrs)
        row["目標罪名合計 人次"] = fmt(v); row["目標罪名合計 %"] = f"{100 * v / tot:.1f}" if tot else ""
        a3.append(row)
T("A", "A3", "A3 目標罪名占各官等全部起訴人次之比例（逐年及十年合計）", a3,
  "罪名範圍：目標罪名三款。分母：同年度、同官等之全部罪名起訴人次。" + OFF_BASE)
a3b = []
for lab, gs in (("簡任＋薦任", ["G1_簡任", "G2_薦任"]), ("委任以下＋約聘僱", ["G3_委任以下", "G4_約聘僱"]), ("民代/委託", ["G5_民代/委託"]), ("全部官等", GR)):
    tot = sum(osum("statute×grade", ["TOTAL"], g) for g in gs)
    core = sum(osum("statute×grade", TGT3, g) for g in gs)
    two = sum(osum("statute×grade", ["ACU§4-1-1", "ACU§6-1-3"], g) for g in gs)
    a3b.append({"官等群": lab, "分母：十年全部罪名起訴人次": fmt(tot), "目標罪名合計（三款）人次": fmt(core),
                "目標罪名合計 %": f"{100 * core / tot:.1f}" if tot else "", "其中 §4Ⅰ①＋§6Ⅰ③ 人次": fmt(two),
                "§4Ⅰ①＋§6Ⅰ③ %": f"{100 * two / tot:.1f}" if tot else ""})
T("A", "A3b", "A3b 目標罪名占各官等群起訴人次之比例（105–114 年合計）", a3b,
  "罪名範圍：目標罪名三款；另列樣本實際出現之 §4Ⅰ①＋§6Ⅰ③（§5Ⅰ① 十年僅 2 人次）。分母：該官等群十年全部罪名起訴人次。" + OFF_BASE)
# A2 官等×涉案類別（十年合計，全部罪名）
cats = sorted({h["row_key"] for h in H if h["table"] == "category×grade"} - {"TOTAL"})
a2 = []
for cat in cats + ["TOTAL"]:
    row = {"涉案類別": cat}
    tot = 0
    for g in GR:
        v = osum("category×grade", [cat], g)
        row[g] = fmt(v); tot += v
    row["官等合計（分母）"] = fmt(tot)
    low = osum("category×grade", [cat], "G3_委任以下") + osum("category×grade", [cat], "G4_約聘僱")
    row["委任以下＋約聘僱 %"] = f"{100 * low / tot:.1f}" if tot else ""
    a2.append(row)
a2.sort(key=lambda r: (r["涉案類別"] == "TOTAL", -float(r["官等合計（分母）"] or 0)))
T("A", "A2", "A2 官等×涉案類別（105–114 年合計，全部罪名，人次）", a2,
  "罪名範圍：全部罪名（官方未提供涉案類別×罪名交叉，本研究不重建；本表不能解讀為目標罪名之業務分布）。分母：該涉案類別各官等人次合計。" + OFF_BASE)
a2y = []
for y in YEARS:
    for cat in cats:
        row = {"年度": y, "涉案類別": cat}
        for g in GR:
            v = hv("category×grade", y, cat, g)
            row[g] = fmt(v) if v is not None else ""
        a2y.append(row)
T("A", "A2y", "A2y 官等×涉案類別（逐年明細，全部罪名，人次）", a2y, "罪名範圍：全部罪名。" + OFF_BASE + "本表空白格照原表保留。")
# A4 並列（目標罪名）
a4 = []
NS = len(INC)
smap = {"委任以下": "G3_委任以下", "約聘僱": "G4_約聘僱", "委託公務員": "G5_民代/委託", "無法比照": "（樣本：無法比照）"}
sg = Counter(smap.get(m["grade_aac_cmp"], m["grade_aac_cmp"]) for m in INC)
off_g = {g: osum("statute×grade", TGT3, g) for g in GR}
og_tot = sum(off_g.values())
for g in GR + ["（樣本：無法比照）"]:
    a4.append({"面向": "官等", "類別": g, "官方人次": fmt(off_g[g]) if g in off_g else "—（官方無此欄）", "官方分母": fmt(og_tot),
               "官方%": f"{100 * off_g[g] / og_tot:.1f}" if g in off_g else "—",
               "樣本 actor-case": sg.get(g, 0), "樣本分母": NS, "樣本%": f"{100 * sg.get(g, 0) / NS:.1f}"})
off_a = {a: osum("statute×agency", TGT3, a) for a in AG}
oa_tot = sum(off_a.values())
sa = Counter(m["agency_cat_aac_cmp"] for m in INC)
for a, lab in (("A1_中央行政", "中央行政"), ("A2_地方行政", "地方行政"), ("A3_中央民意", "中央民意"), ("A4_地方民意", "地方民意"), (None, "多元委託或無法比照")):
    a4.append({"面向": "服務機關", "類別": a or "（樣本：多元委託或無法比照）", "官方人次": fmt(off_a[a]) if a else "—（官方無此欄）",
               "官方分母": fmt(oa_tot), "官方%": f"{100 * off_a[a] / oa_tot:.1f}" if a else "—",
               "樣本 actor-case": sa.get(lab, 0), "樣本分母": NS, "樣本%": f"{100 * sa.get(lab, 0) / NS:.1f}"})
off_s = {st: osum("statute×total", [st], "TOTAL") for st in TGT3}
os_tot = sum(off_s.values())
ss = Counter(m["statute"] for m in INC)
for st in TGT3:
    a4.append({"面向": "罪名", "類別": TGT[st], "官方人次": fmt(off_s[st]), "官方分母": fmt(os_tot), "官方%": f"{100 * off_s[st] / os_tot:.1f}",
               "樣本 actor-case": ss.get(TGT[st], 0), "樣本分母": NS, "樣本%": f"{100 * ss.get(TGT[st], 0) / NS:.1f}"})
T("A", "A4", "A4 官方起訴統計與裁判樣本結構並列（目標罪名）", a4,
  "罪名範圍：官方＝目標罪名三款合計（起訴書最重罪歸類）；樣本＝法院認定成立之目標罪（court_target_statute），未使用研究者比照之最重罪欄（heaviest_statute_cmp）。"
  "官方分母＝該面向各欄人次合計（官等欄、機關欄各自加總，與總計欄可能因原表空白而不同）；樣本分母＝主樣本 actor-case 83。"
  "期間：官方 105–114 起訴年度；樣本 2016-08-01～2026-07-31 事實來源裁判日。只作結構並列，不作代表性檢驗。" + OFF_BASE)
# A5 涉案類別並列（不同罪名範圍，另表）
a5 = []
off_c = {cat: osum("category×grade", [cat], "G3_委任以下") + osum("category×grade", [cat], "G4_約聘僱") for cat in cats}
oc_tot = sum(off_c.values())
sc = Counter(m["aac_category_cmp"] for m in INC)
for cat in sorted(set(cats) | set(sc), key=lambda c: (-(sc.get(c, 0) * 1000 + off_c.get(c, 0)), c)):
    if not sc.get(cat) and off_c.get(cat, 0) < 15:
        continue
    a5.append({"涉案類別": cat, "官方：委任以下＋約聘僱 人次（全部罪名）": fmt(off_c[cat]) if cat in off_c else "—",
               "官方分母": fmt(oc_tot), "官方%": f"{100 * off_c[cat] / oc_tot:.1f}" if cat in off_c else "—",
               "樣本 actor-case（目標罪名）": sc.get(cat, 0), "樣本分母": NS, "樣本%": f"{100 * sc.get(cat, 0) / NS:.1f}"})
T("A", "A5", "A5 涉案類別：官方（全部罪名）與樣本（目標罪名）並列", a5,
  "罪名範圍不同：官方＝全部罪名之委任以下＋約聘僱人次（官方無涉案類別×罪名交叉，不重建）；樣本＝目標罪名，涉案類別為研究者比照分類（F2，非官方分類），UD 17 筆照列。"
  "官方列僅列樣本有出現或官方人次 ≥15 之類別，官方分母為全部類別合計。" + OFF_BASE)

# ---------- B. 描述統計 ----------
desc = []
for f, lab in (("personnel_group", "人事身分群"), ("equivalent_level_final", "比照官等（最終）"), ("grade_aac_cmp", "官等（比照廉政署欄）"),
               ("military", "軍職"), ("soldier_flag", "士兵"), ("public_official_type", "公務員類型"),
               ("agency_admin_level", "機關層級"), ("agency_cat_aac_cmp", "機關類型（比照廉政署）"), ("agency_function", "業務類型（機關功能）"),
               ("aac_category_cmp", "涉案類別（研究者比照）"), ("statute", "目標罪名（法院認定）"), ("conviction_status", "裁判結果"),
               ("type", "犯罪機會類型（actor 主類）"), ("elig_repeated", "反覆犯行（符合事件）"), ("span_cat", "犯罪期間（符合事件跨距）"),
               ("elig_period_precision", "期間精度"), ("concealed", "犯行掩飾（任一符合事件）"),
               ("G1_first_anomaly", "首次異常察覺情境"), ("G1b_first_anomaly_by", "首次察覺者"), ("G2b_investigative_awareness", "偵查機關知悉時點"),
               ("G3_investigation_initiator", "調查發動者（判決記載之案件調查開端，含機關內部調查；非等同首次察覺者或刑事偵查機關）"), ("accomplice_role", "共犯角色"), ("restitution", "繳回情形"),
               ("count_rule_all", "罪數（全部論罪）"), ("count_rule_target", "罪數（目標罪範圍）")):
    desc += single_dist(INC, f, lab)
T("B", "B1", "B1 actor-case 層級類別變項（n=83）", desc, "百分比分母＝有效分母（排除 NR/UD/UNREAD/SRCMISS/NA）。〔〕內為缺漏類型筆數。")
mdesc = []
for f, lab in (("control_circumvented", "被規避之控制"), ("accomplice_structure", "共犯結構"), ("G2a_internal_confirmation", "機關內部確認者"),
               ("G4_self_report", "自首/自白")):
    mdesc += multi_dist(INC, f, lab)
T("B", "B2", "B2 actor-case 層級複選變項（n=83；可複選）", mdesc, "複選規則：同一 actor 同一類別只計一次；百分比總和可超過 100%。")
edesc = []
for f, lab in (("event_target_statute", "事件目標罪名"), ("property_type", "財物性質"), ("property_owner", "財物所有人"),
               ("holding_relation", "持有關係"), ("court_holding_finding", "法院持有認定"), ("offense_node", "犯罪節點"),
               ("opportunity_type_event", "事件犯罪機會類型"), ("repeated_use_within_event", "事件內反覆利用"),
               ("event_amount_basis", "金額依據")):
    edesc += single_dist(EMAIN, f, lab)
edesc += multi_dist(EMAIN, "method_codes", "犯罪方法（M 代碼）", getter=lambda e: e["method_codes"])
edesc += multi_dist(EMAIN, "concealment_type", "掩飾方式", getter=lambda e: e["concealment_list"])
T("B", "B3", "B3 符合資格事件層級變項（n=89 事件）", edesc, "事件層級：一 actor 可有多事件。方法、掩飾為複選。")
nums = [numsum(INC, "value_num", "符合事件財物價值合計（元，actor-case）"),
        numsum(INC, "proceeds_num", "目標罪個人所得（元，actor_proceeds_target；排除含不符事件之 actor）"),
        numsum([m for m in INC if m["elig_acts_sum_v2"] and m["elig_act_unit"] == "次"], "elig_acts_sum_v2", "符合事件陳述行為次數合計（僅計量單位＝次）", len(INC)),
        numsum(INC, "span", "犯罪期間跨距（日；月/年精度取最大可能跨距）"),
        numsum([m for m in INC if m["elig_offense_days_v2"]], "elig_offense_days_v2", "犯罪日數（不重疊方可加總）", len(INC)),
        numsum(INC, "lc_est_num", "目標罪成立罪數（legal_count_target_established；主要法律罪數指標）"),
        numsum(INC, "lc_fin_num", "目標罪論處罪數（legal_count_target_final）"),
        numsum([{"v": e["event_property_value_num"]} for e in EMAIN], "v", "事件財物價值（元，事件層級）", len(EMAIN)),
        numsum([{"v": v} for v in dedup_units.values()], "v", "共同犯罪去重後金額（共犯群/單獨行為人層級）", len(dedup_units))]
b6 = []
for u, n in sorted(Counter(e["act_unit"] for e in EMAIN).items(), key=lambda kv: -kv[1]):
    rs = [{"v": e["act_count_stated_num"]} for e in EMAIN if e["act_unit"] == u]
    d = numsum(rs, "v", f"陳述行為數（單位：{u}）", len(rs))
    b6.append({"計量單位": u, **{k: v for k, v in d.items() if k != "變項"}})
T("B", "B6", "B6 事件陳述行為數，依計量單位分列（事件 n=89）", b6,
  "次＝行為次數；車次＝清運車次；筆＝收款或帳務筆數；件＝物件數。不同單位不合併；actor 層級合計僅在單位一致時計算。反覆犯行判斷只以『次、車次』＞1 為依據，筆、件另依事件內反覆利用欄。")
b7 = []
for f, lab in (("lc_est_num", "成立罪數（established，主要指標）"), ("lc_fin_num", "論處罪數（final）")):
    vals = [m[f] for m in INC]
    c = Counter("排除（含不符事件）" if m["has_ineligible_events"] == "yes" else ("UD" if v is None else ("1" if v == 1 else "2–5" if v <= 5 else "6–20" if v <= 20 else ">20"))
                for m, v in zip(INC, vals))
    for k in ("1", "2–5", "6–20", ">20", "UD", "排除（含不符事件）"):
        b7.append({"指標": lab, "類別": k, "actor-case": c.get(k, 0)})
b7.append({"指標": "成立≠論處之 actor", "類別": ";".join(m["actor_id"] for m in INC if m["lc_est_num"] is not None and m["lc_est_num"] != m["lc_fin_num"]), "actor-case": sum(1 for m in INC if m["lc_est_num"] is not None and m["lc_est_num"] != m["lc_fin_num"])})
T("B", "B7", "B7 法律罪數：成立罪數與論處罪數（actor-case）", b7,
  "法律罪數為 actor 層級；K38、V041a、V041b 另有職務接近不明事件，其罪數包含未納入主分析之事實且無法分離，故排除。法律罪數不得與官方起訴人次或事件行為次數互換。")
T("B", "B4", "B4 數值變項（中位數、四分位距、範圍；缺漏不補零）", nums,
  "偏態數值以中位數、Q1–Q3、範圍表示，不報平均數。共同犯罪去重單位：同一 joint_group 只計一次（取最大值）。")
miss = []
for f in ["personnel_group", "equivalent_level_final", "public_official_type", "agency_function", "aac_category_cmp", "statute", "type",
          "elig_repeated", "span_cat", "G1_first_anomaly", "G1b_first_anomaly_by", "G3_investigation_initiator", "accomplice_role",
          "restitution", "control_circumvented", "accomplice_structure", "G2a_internal_confirmation"]:
    vals = [m[f] for m in INC]
    mis = sum(1 for v in vals if (v in MISSING) or (isinstance(v, str) and v.startswith("[") and all(x in MISSING for x in plist(v))))
    na = sum(1 for v in vals if v == "NA")
    miss.append({"層級": "actor-case", "變項": f, "n": len(vals), "缺漏": mis, "不適用 NA": na, "有效分母": len(vals) - mis - na,
                 "缺漏率%": f"{100 * mis / len(vals):.1f}"})
for f, key in (("財物價值", "value_num"), ("個人所得", "proceeds_num"), ("期間跨距", "span")):
    mis = sum(1 for m in INC if m[key] is None)
    miss.append({"層級": "actor-case", "變項": f, "n": len(INC), "缺漏": mis, "不適用 NA": 0, "有效分母": len(INC) - mis, "缺漏率%": f"{100 * mis / len(INC):.1f}"})
for f in ["property_type", "holding_relation", "offense_node", "method_type", "concealment_type", "event_property_value", "act_count_stated", "offense_days"]:
    if f in ("event_property_value", "act_count_stated", "offense_days"):
        mis = sum(1 for e in EMAIN if e[f + "_num"] is None)
    elif f in ("method_type", "concealment_type"):
        mis = sum(1 for e in EMAIN if all(x in MISSING for x in plist(e[f])))
    else:
        mis = sum(1 for e in EMAIN if e[f] in MISSING)
    miss.append({"層級": "event", "變項": f, "n": len(EMAIN), "缺漏": mis, "不適用 NA": 0, "有效分母": len(EMAIN) - mis, "缺漏率%": f"{100 * mis / len(EMAIN):.1f}"})
T("B", "B5", "B5 各變項缺漏率及有效分母", miss, "缺漏＝NR、UD、UNREAD、SRCMISS、空白或非明確數字；『未記載』不等於『不存在』。")

# ---------- C. 交叉分析 ----------


def xtab(rows, rf, cf, rlab, clab, rget=None, cget=None, cols=None, multi_r=False, multi_c=False):
    def g(r, f, get, multi):
        v = get(r) if get else r[f]
        L = v if isinstance(v, list) else ([v] if not multi else plist(v))
        return [x for x in L] or ["UD"]
    rk, ck = Counter(), Counter()
    cell = Counter()
    nmiss_r = nmiss_c = 0
    for r in rows:
        R = g(r, rf, rget, multi_r); C_ = g(r, cf, cget, multi_c)
        if all(x in MISSING for x in R):
            nmiss_r += 1
        if all(x in MISSING for x in C_):
            nmiss_c += 1
        for a in sorted(set(R)):
            for b in sorted(set(C_)):
                cell[(a, b)] += 1
            rk[a] += 1
        for b in sorted(set(C_)):
            ck[b] += 1
    cols = cols or [k for k, _ in ck.most_common()]
    cols = [c for c in cols if ck.get(c)] + [c for c in ck if c not in cols]
    out = []
    for a, _ in sorted(rk.items(), key=lambda kv: (kv[0] in MISSING, -kv[1])):
        row = {rlab + "＼" + clab: a}
        for b in cols:
            row[b] = cell[(a, b)]
        row["列合計"] = rk[a]
        out.append(row)
    tot = {rlab + "＼" + clab: "欄合計"}
    for b in cols:
        tot[b] = ck[b]
    tot["列合計"] = len(rows)
    out.append(tot)
    out.append({rlab + "＼" + clab: f"n={len(rows)}；列變項缺漏 {nmiss_r}（{100 * nmiss_r / len(rows):.1f}%）；欄變項缺漏 {nmiss_c}（{100 * nmiss_c / len(rows):.1f}%）"
                + ("；列可複選" if multi_r else "") + ("；欄可複選（合計可>n）" if multi_c else "")})
    return out


TC = [t for t in TYPES]
ET = ["O1", "O2", "O3", "O4", "O5", "SPECIAL-H4"]
T("C", "C1a", "C1a 目標罪名 × 犯罪機會類型（actor-case，n=83）", xtab(INC, "statute", "type", "罪名", "類型", cols=TC))
T("C", "C1b", "C1b 事件目標罪名 × 事件犯罪機會類型（事件，n=89）", xtab(EMAIN, "event_target_statute", "opportunity_type_event", "罪名", "類型", cols=ET))
T("C", "C2a", "C2a 業務類型（機關功能）× 犯罪機會類型（actor-case）", xtab(INC, "agency_function", "type", "業務", "類型", cols=TC))
T("C", "C2b", "C2b 涉案類別（研究者比照，非官方分類）× 犯罪機會類型", xtab(INC, "aac_category_cmp", "type", "涉案類別", "類型", cols=TC))
T("C", "C3", "C3 人事身分群 × 犯罪機會類型（actor-case）", xtab(INC, "personnel_group", "type", "人事身分", "類型", cols=TC))
T("C", "C4a", "C4a 財物性質 × 犯罪方法（事件；方法複選）", xtab(EMAIN, "property_type", "method_codes", "財物性質", "方法", cget=lambda e: e["method_codes"], multi_c=True))
T("C", "C4b", "C4b 犯罪節點 × 犯罪方法（事件；方法複選）", xtab(EMAIN, "offense_node", "method_codes", "犯罪節點", "方法", cget=lambda e: e["method_codes"], multi_c=True))
T("C", "C5", "C5 犯罪機會類型 × 反覆犯行（符合事件）", xtab(INC, "type", "elig_repeated", "類型", "反覆", cols=["yes", "no", "UD"]))


def by_type_num(key, label, rows=INC):
    out = []
    for t in TC + ["全部"]:
        rs = rows if t == "全部" else [m for m in rows if m["type"] == t]
        if not rs:
            continue
        d = numsum(rs, key, label, len(rs))
        out.append({"類型": t, **{k: v for k, v in d.items() if k != "變項"}})
    return out


T("C", "C6a", "C6a 犯罪機會類型 × 犯罪期間跨距（日）", by_type_num("span", "期間跨距"),
  "月/年精度以最大可能跨距計（上限）；精度分布見 B1。")
T("C", "C6b", "C6b 犯罪機會類型 × 期間分類", xtab(INC, "type", "span_cat", "類型", "期間", cols=["1 單日", "2 2–30 日", "3 31–365 日", "4 逾 1 年", "UD"]))
T("C", "C7a", "C7a 犯罪機會類型 × 符合事件財物價值（元）", by_type_num("value_num", "財物價值"),
  "actor-case 層級；共同犯罪成員各自計其所涉事件金額（非個人分得額），群組去重結果見 B4 及 joint_group_dedup.csv。")
T("C", "C7b", "C7b 犯罪機會類型 × 目標罪個人所得（元）", by_type_num("proceeds_num", "個人所得"))


def vcat(m):
    v = m["value_num"]
    return "UD" if v is None else "1 ≤1萬" if v <= 10000 else "2 1萬–10萬" if v <= 100000 else "3 10萬–100萬" if v <= 1000000 else "4 >100萬"


for m in M:
    m["value_cat"] = vcat(m)
T("C", "C7c", "C7c 犯罪機會類型 × 財物價值級距", xtab(INC, "type", "value_cat", "類型", "價值", cols=["1 ≤1萬", "2 1萬–10萬", "3 10萬–100萬", "4 >100萬", "UD"]))
c8 = []
for k in ("yes", "NR", "NONE"):
    rs = [m for m in INC if m["concealed"] == k]
    if rs:
        d = numsum(rs, "span", "期間跨距", len(rs))
        c8.append({"掩飾": {"yes": "有掩飾記載", "NR": "未記載掩飾（≠無掩飾）", "NONE": "判決明載無掩飾"}[k], **{kk: v for kk, v in d.items() if kk != "變項"},
                   "反覆 yes": sum(m["elig_repeated"] == "yes" for m in rs)})
T("C", "C8a", "C8a 犯行掩飾 × 犯罪持續期間（actor-case）", c8, "『未記載』組不能解讀為無掩飾；比較僅描述，非因果。")
T("C", "C8b", "C8b 犯行掩飾 × 期間分類", xtab(INC, "concealed", "span_cat", "掩飾", "期間", cols=["1 單日", "2 2–30 日", "3 31–365 日", "4 逾 1 年", "UD"]))
T("C", "C8c", "C8c 掩飾方式（複選）× 犯罪機會類型（事件）", xtab(EMAIN, "concealment_type", "opportunity_type_event", "掩飾方式", "類型",
                                                     rget=lambda e: e["concealment_list"], multi_r=True, cols=ET))
T("C", "C9a", "C9a 首次異常察覺情境 × 犯罪機會類型", xtab(INC, "G1_first_anomaly", "type", "首次察覺", "類型", cols=TC))
T("C", "C9b", "C9b 首次察覺者 × 犯罪機會類型", xtab(INC, "G1b_first_anomaly_by", "type", "察覺者", "類型", cols=TC))
T("C", "C9c", "C9c 調查發動者（G3，含機關內部調查）× 犯罪機會類型", xtab(INC, "G3_investigation_initiator", "type", "發覺", "類型", cols=TC))
T("C", "C9d", "C9d 被規避之控制（複選）× 犯罪機會類型", xtab(INC, "control_circumvented", "type", "控制", "類型", multi_r=True, cols=TC))
T("C", "C10a", "C10a 軍職／非軍職 × 犯罪機會類型", xtab(INC, "military", "type", "軍職", "類型", cols=TC))
T("C", "C10b", "C10b 軍職／非軍職 × 財物性質（事件）", xtab(EMAIN, "military", "property_type", "軍職", "財物性質",
                                                 rget=lambda e: [next(m["military"] for m in M if m["actor_id"] == e["actor_id"])]))
T("C", "C10c", "C10c 軍職／非軍職 × 犯罪節點（事件）", xtab(EMAIN, "military", "offense_node", "軍職", "犯罪節點",
                                                 rget=lambda e: [next(m["military"] for m in M if m["actor_id"] == e["actor_id"])]))
c10 = []
for k in ("yes", "no"):
    rs = [m for m in INC if m["military"] == k]
    for key, lab in (("value_num", "財物價值"), ("span", "期間跨距")):
        d = numsum(rs, key, lab, len(rs))
        c10.append({"軍職": k, **d})
    v = [m["elig_repeated"] for m in rs if m["elig_repeated"] in ("yes", "no")]
    c10.append({"軍職": k, "變項": f"反覆犯行 yes：{sum(x == 'yes' for x in v)}／有效 {len(v)}（{100 * sum(x == 'yes' for x in v) / len(v):.1f}%）", "n（全部）": len(rs),
                "有效 n": len(v), "缺漏 n": len(rs) - len(v)})
T("C", "C10d", "C10d 軍職／非軍職 數值比較", c10)

# ---------- D. 敏感度 ----------
SENS = []
# 自然人核對：遮名（○）者以機關/職務判斷為不同人；K46 與 K68 未遮名同名、同一地院，無法排除同一人 → 自然人數以下限–上限表示
POSSIBLE_SAME = {"K68": "K46"}


def summ(name, rows, note=""):
    ids = {m["actor_id"] for m in rows}
    ev = [e for e in E if e["actor_id"] in ids and e["main_analysis"] == "yes"]
    c = Counter(m["type"] for m in rows)
    vals = [m["value_num"] for m in rows if m["value_num"] is not None]
    spans = [m["span"] for m in rows if m["span"] is not None]
    r = {"分析組": name, "actor-case": len(rows), "事實來源判決（案件）": len({m["fact_source_judgment"] for m in rows}),
         "不重複自然人（下限–上限）": f"{len({POSSIBLE_SAME.get(m['actor_id'], m['actor_id']) for m in rows})}–{len(rows)}", "符合事件": len(ev)}
    for t in TC:
        r[t + " %（全樣本）"] = f"{100 * c.get(t, 0) / len(rows):.1f}" if rows else ""
    r["§4Ⅰ① %（全樣本）"] = f"{100 * sum(m['statute'] == '貪§4Ⅰ①' for m in rows) / len(rows):.1f}" if rows else ""
    r["反覆有效 n"] = sum(m["elig_repeated"] in ("yes", "no") for m in rows)
    r["反覆 yes %（有效）"] = (lambda v: f"{100 * sum(x == 'yes' for x in v) / len(v):.1f}" if v else "")([m["elig_repeated"] for m in rows if m["elig_repeated"] in ("yes", "no")])
    r["財物價值中位數"] = q(vals)["median"]; r["價值 Q1–Q3"] = f"{q(vals)['q1']}–{q(vals)['q3']}"; r["價值有效 n"] = len(vals)
    r["期間跨距中位數（日）"] = q(spans)["median"]; r["期間有效 n"] = len(spans)
    r["首次察覺缺漏率 %（NR）"] = f"{100 * sum(m['G1_first_anomaly'] in MISSING for m in rows) / len(rows):.1f}" if rows else ""
    r["說明"] = note
    SENS.append(r)


summ("主樣本", INC, "n=83")
summ("S1 軍職", [m for m in INC if m["military"] == "yes"])
summ("S1 非軍職", [m for m in INC if m["military"] == "no"])
summ("S2 排除士兵", [m for m in INC if m["soldier_flag"] != "yes"])
summ("S3 排除軍職", [m for m in INC if m["military"] != "yes"])
summ("S4 依第一輪分類規則即可納入（flag_rule_revision_dependent=no）", [m for m in INC if m["flag_rule_revision_dependent"] == "no"],
     "3.6.1 修正：只依分類規則分組，期間另見 S5；含 A、B 之 C04 與 C 中不依 D-01～D-08 者")
summ("S4 依新分類規則才納入（flag_rule_revision_dependent=yes）", [m for m in INC if m["flag_rule_revision_dependent"] == "yes"],
     "含期間擴張且亦依新規則者")
summ("S5 第一輪期間（九年）", [m for m in INC if m["in_round1_period"] == "yes"])
summ("S5 延伸期間（2016-08～2017-07）", [m for m in INC if m["in_round1_period"] == "no"])
summ("S6 第一輪原樣本（A）", [m for m in INC if m["sample_source"] == "A"])
summ("S6 新增（B＋C）", [m for m in INC if m["sample_source"] in "BC"])
for rsn in ("分類規則修訂", "搜尋補強", "期間擴張"):
    summ(f"S7 主因：{rsn}", [m for m in INC if m["inclusion_change_reason"] == rsn])
for fl in ("flag_extension_period", "flag_rejudged_r1_excluded", "flag_new_search", "flag_rule_revision_dependent"):
    summ(f"S7 旗標 {fl}=yes", [m for m in INC if m["flag_extension_period" if False else fl] == "yes"], "獨立旗標，可重疊；不解讀為因果貢獻")
K78A = [m for m in M if m["actor_id"] == "K78a"]
for m in K78A:
    m["type"] = "UNDETERMINED-ACCESS"; m["value_num"] = None
summ("D-K78a 主樣本＋職務接近不明（K78a）", INC + K78A, "K78a 事件 access＝不明；併入時類型記 UNDETERMINED-ACCESS")
# 不明 access 事件（含主樣本中非符合事件）
ua = [e for e in E if e["opportunity_type_event"] == "UNDETERMINED-ACCESS"]
# 極端值
vals_sorted = sorted([m for m in INC if m["value_num"] is not None], key=lambda m: -m["value_num"])
top = {m["actor_id"] for m in vals_sorted[:max(1, round(len(vals_sorted) * 0.05))]}
summ("X1 排除財物價值前 5% 極端值", [m for m in INC if m["actor_id"] not in top], "排除：" + ";".join(sorted(top)))
spans_sorted = sorted([m for m in INC if m["span"] is not None], key=lambda m: -m["span"])
tops = {m["actor_id"] for m in spans_sorted[:max(1, round(len(spans_sorted) * 0.05))]}
summ("X2 排除期間跨距前 5% 極端值", [m for m in INC if m["actor_id"] not in tops], "排除：" + ";".join(sorted(tops)))
summ("X3 排除期間精度為年/約略/UD", [m for m in INC if m["elig_period_precision"] in ("日", "月")])
summ("X5 僅保留期間精度至日", [m for m in INC if m["elig_period_precision"] == "日"], "起訖日均精確至日之 actor")
summ("X4 排除 MULTI 與 SPECIAL-H4", [m for m in INC if m["type"] not in ("MULTI", "SPECIAL-H4")])
# 分析單位
units = []
units.append({"單位": "actor-case", "n": len(INC), **{t: sum(m["type"] == t for m in INC) for t in TC}})
units.append({"單位": "符合資格事件", "n": len(EMAIN), **{t: sum(e["opportunity_type_event"] == t for e in EMAIN) for t in TC}})
grp = {}
for e in EMAIN:
    grp.setdefault(e["event_group_id"], e["opportunity_type_event"])
units.append({"單位": "事件群組（K122a 三事實併為一）", "n": len(grp), **{t: sum(v == t for v in grp.values()) for t in TC}})
judg = defaultdict(set)
for m in INC:
    judg[m["fact_source_judgment"]].add(m["type"])
units.append({"單位": "案件（事實來源判決；同案多型態者各類計一次）", "n": len(judg), **{t: sum(t in s for s in judg.values()) for t in TC}})
jt = {}
for m in INC:
    jt.setdefault(m["joint_component"] or m["actor_id"], set()).add(m["type"])
units.append({"單位": "共同犯罪群去重（同群計一次）", "n": len(jt), **{t: sum(t in s for s in jt.values()) for t in TC}})
T("D", "D1", "D1 敏感度分析總表（S1–S7、K78a、極端值）", SENS,
  "每組報告 actor-case、案件、自然人與符合事件數。V013 重複列已排除；K46 與 K68 同名且同一地方法院（不同機關、不同年度），無法排除為同一自然人，故自然人數以下限–上限表示。比較僅為描述。")
T("D", "D2", "D2 分析單位比較：犯罪機會類型分布", units, "案件層級與共同犯罪群層級可同時含多類型，故類型合計可大於 n。")
T("D", "D3", "D3 職務接近關係不明事件（獨立列示）",
  [{"offense_event_id": e["offense_event_id"], "actor_id": e["actor_id"], "actor 是否在主樣本": "是" if e["actor_id"] in inc_ids else "否",
    "event_target_statute": e["event_target_statute"], "holding_relation": e["holding_relation"], "offense_node": e["offense_node"],
    "property_type": e["property_type"], "event_property_value": e["event_property_value"], "act_count_stated": e["act_count_stated"]} for e in ua],
  "此類事件不入主分析統計（F1）；所屬 actor 若另有符合事件則仍在主樣本。")
s7t = []
for rsn in ("分類規則修訂", "搜尋補強", "期間擴張"):
    rs = [m for m in M if m["inclusion_change_reason"] == rsn]
    s7t.append({"主因": rsn, "S7 原分解列數（含排除）": len(rs), "最終主樣本": sum(m["analysis_include"] == "yes" for m in rs),
                "排除（V013/K78a/V045）": ";".join(m["actor_id"] for m in rs if m["analysis_include"] != "yes"),
                "其中亦依分類規則修訂": sum(m["flag_rule_revision_dependent"] == "yes" and m["analysis_include"] == "yes" for m in rs),
                "其中 B": sum(m["sample_source"] == "B" and m["analysis_include"] == "yes" for m in rs),
                "其中 C": sum(m["sample_source"] == "C" and m["analysis_include"] == "yes" for m in rs)})
d5 = []
for gname, rows in (("主樣本", INC), ("S6 A", [m for m in INC if m["sample_source"] == "A"]), ("S6 B＋C", [m for m in INC if m["sample_source"] in "BC"]),
                    ("S1 軍職", [m for m in INC if m["military"] == "yes"]), ("S1 非軍職", [m for m in INC if m["military"] == "no"]),
                    ("X3 期間精度日/月", [m for m in INC if m["elig_period_precision"] in ("日", "月")]),
                    ("X5 期間精度日", [m for m in INC if m["elig_period_precision"] == "日"])):
    for t in ("O1", "O2", "O3", "O4", "O5"):
        rs = [m for m in rows if m["type"] == t]
        sp = q([m["span"] for m in rs if m["span"] is not None]); vv = q([m["value_num"] for m in rs if m["value_num"] is not None])
        rp = [m["elig_repeated"] for m in rs if m["elig_repeated"] in ("yes", "no")]
        d5.append({"分析組": gname, "類型": t, "n": len(rs), "期間中位數（日）": sp["median"], "期間有效 n": sp["n"],
                   "價值中位數": vv["median"], "價值有效 n": vv["n"],
                   "反覆 yes/有效": f"{sum(x == 'yes' for x in rp)}/{len(rp)}"})
T("D", "D5", "D5 類型別主要指標之穩定性（子樣本比較）", d5, "n 小於 5 之格僅供參考。")
d6 = []
for rd_ in ("no", "yes"):
    for per in ("yes", "no"):
        rs = [m for m in INC if m["flag_rule_revision_dependent"] == rd_ and m["in_round1_period"] == per]
        d6.append({"依新分類規則才納入": rd_, "在第一輪期間內": per, "actor-case": len(rs),
                   "案件": len({m["fact_source_judgment"] for m in rs}), "來源 A/B/C": "／".join(str(sum(m["sample_source"] == x for m in rs)) for x in "ABC"),
                   "actor": ";".join(sorted(m["actor_id"] for m in rs)) if 0 < len(rs) <= 12 else ""})
T("D", "D6", "D6 分類規則 × 期間：納入條件交叉（主樣本 n=83）", d6, "分類規則變更（S4）與期間擴張（S5）分開呈現；兩者可同時成立。")
T("D", "D4", "D4 新增來源分解（最終主樣本重算）", s7t, "主因排序僅為分類慣例，不解讀為因果貢獻。")


def md_table(rows):
    if not rows:
        return "（無資料）\n"
    cols = []
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    s = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    for r in rows:
        s += "| " + " | ".join(str(r.get(c, "")).replace("|", "／").replace("\n", " ") for c in cols) + " |\n"
    return s




md = [f"# 分析表 A–D（公開資料重現；{VERSION}／{REPRO_VERSION}）\n", "由 `code/reproduce_tables.py` 依公開資料產生。\n"]
for name, (g, title, rows, note) in TABLES.items():
    if name == "A2y":
        continue
    md.append(f"\n## {title}\n")
    if note:
        md.append(f"> {note}\n")
    md.append(md_table(rows))
(OUT / "analysis_tables_AD.md").write_text("\n".join(md), encoding="utf-8")

# ---------- 論文正文核心表 ----------
def pick_rows(name, pred=None, cols=None):
    rows = TABLES[name][2]
    rows = [r for r in rows if (pred(r) if pred else True)]
    if cols:
        rows = [{c: r.get(c, "") for c in cols} for r in rows]
    return rows


A1_KEEP = lambda r: r["年度"] == "合計"
B1_KEEP = lambda r: r["變項"] in ("人事身分群", "目標罪名（法院認定）", "業務類型（機關功能）", "犯罪機會類型（actor 主類）")
D1_KEEP = lambda r: r["分析組"].split(" ")[0] in ("主樣本", "S3", "S4", "S5", "X1", "X2", "X5", "D-K78a")
TYPE_SUM = []
for t in ("O1", "O2", "O3", "O4", "O5", "SPECIAL-H4", "MULTI"):
    rs = [m for m in INC if m["type"] == t]
    sp = q([m["span"] for m in rs if m["span"] is not None]); vv = q([m["value_num"] for m in rs if m["value_num"] is not None])
    rp = [m["elig_repeated"] for m in rs if m["elig_repeated"] in ("yes", "no")]
    TYPE_SUM.append({"類型": TYPE_LABEL[t], "actor-case": len(rs), "§4Ⅰ①／§6Ⅰ③": f"{sum(m['statute'] == '貪§4Ⅰ①' for m in rs)}／{sum(m['statute'] == '貪§6Ⅰ③' for m in rs)}",
                     "軍職": sum(m["military"] == "yes" for m in rs),
                     "反覆 yes／有效": f"{sum(x == 'yes' for x in rp)}／{len(rp)}",
                     "期間中位數（日）［有效 n］": f"{sp['median']}［{sp['n']}］", "期間 Q1–Q3": f"{sp['q1']}–{sp['q3']}",
                     "財物價值中位數（元）［有效 n］": f"{vv['median']}［{vv['n']}］", "價值 Q1–Q3": f"{vv['q1']}–{vv['q3']}"})
THESIS = [
    ("表 1　目標罪名占各官等群起訴人次之比例（廉政署起訴書分析，105–114 年合計）", pick_rows("A3b"), TABLES["A3b"][3]),
    ("表 2　目標罪名之官等與服務機關分布（105–114 年合計，人次）", pick_rows("A1", A1_KEEP), TABLES["A1"][3]),
    ("表 3　官方起訴統計與裁判樣本之結構並列（目標罪名）", pick_rows("A4"), TABLES["A4"][3]),
    ("表 4　裁判樣本基本結構（actor-case，n=83）", pick_rows("B1", B1_KEEP), TABLES["B1"][3]),
    ("表 5　目標罪名 × 犯罪機會類型（actor-case）", pick_rows("C1a"), "罪名為法院認定成立之目標罪。"),
    ("表 6　業務類型 × 犯罪機會類型（actor-case）", pick_rows("C2a"), "業務類型為機關功能（agency_function）。"),
    ("表 7　人事身分群 × 犯罪機會類型（actor-case）", pick_rows("C3"), ""),
    ("表 8　各犯罪機會類型之反覆、期間與財物價值（actor-case）", TYPE_SUM,
     "期間為符合事件跨距（月、年精度取最大可能跨距）；財物價值為符合事件所涉金額（共同犯罪者非個人分得額）；中位數旁［］為有效 n；SPECIAL-H4、MULTI 各 2 人，僅供參考。"),
    ("表 9　財物性質 × 犯罪方法（事件，n=89；方法可複選）", pick_rows("C4a"), "方法名稱為研究分析用語，非法定構成要件。"),
    ("表 10　首次異常察覺情境 × 犯罪機會類型（actor-case）", pick_rows("C9a"), "NR＝判決未記載，不表示不存在。"),
    ("表 11　調查發動者 × 犯罪機會類型（actor-case）", pick_rows("C9c"), "調查發動者為判決記載之案件調查開端，含機關內部調查；不等同首次察覺者或刑事偵查機關。"),
    ("表 12　敏感度分析摘要", [{k: v for k, v in r.items() if not k.startswith("不重複自然人")} for r in pick_rows("D1", D1_KEEP)],
     "每組報告 actor-case、案件（事實來源裁判）與符合事件數；跨案自然人識別問題見研究限制。類型%＝占該組全部 actor-case；反覆%、價值與期間中位數以有效 n 計（各列附有效 n）。比較僅為描述。"),
]
tk = [f"# 論文正文核心統計表（{VERSION}）\n",
      "僅列適合直接納入論文正文之表；完整表見 analysis_tables.md 與 xlsx。由 analysis_script.py 產生。主樣本：73 件事實來源裁判／83 actor-case／89 符合資格事件。\n"]
for title, rows, note in THESIS:
    tk.append(f"\n## {title}\n")
    tk.append(md_table(rows))
    if note:
        tk.append(f"\n註：{note}\n")
(OUT / "thesis_key_tables.md").write_text("\n".join(tk), encoding="utf-8")


# ───────────────────────── 與 results/ 比對 ─────────────────────────
def sections(p):
    """以『## 標題』切段；第一段（含版本字串之檔頭）不比對。"""
    if not p.exists():
        return None
    parts = re.split(r"\n(?=## )", p.read_text(encoding="utf-8"))
    return {s.split("\n", 1)[0]: s.strip() for s in parts[1:]}


# 已知且預期之差異：D4 有兩欄計入未公開之排除列（V013 重複列、V045 不符職務接近），公開資料不含這兩列，
# 故這兩欄不比對，其餘欄須完全一致。
PARTIAL = {"## D4 新增來源分解（最終主樣本重算）": ["S7 原分解列數（含排除）", "排除（V013/K78a/V045）"]}


def drop_cols(sec, cols):
    out = []
    idx = None
    for line in sec.split("\n"):
        if line.startswith("|"):
            cells = line.strip("|").split(" | ")
            if idx is None:
                idx = [i for i, c in enumerate(cells) if c.strip() in cols]
            if not line.startswith("|---"):
                cells = [c for i, c in enumerate(cells) if i not in idx]
                line = "|" + " | ".join(cells) + "|"
            else:
                line = "|" + "---|" * (len(cells) - len(idx))
        out.append(line)
    return "\n".join(out)


rep = []
for fn in ("analysis_tables_AD.md", "thesis_key_tables.md"):
    a, b = sections(OUT / fn), sections(RES / fn)
    if b is None:
        rep.append(dict(file=fn, table="(results 檔不存在)", result="SKIP")); continue
    for k in sorted(set(a) | set(b)):
        if k in PARTIAL and k in a and k in b and a[k] != b[k]:
            ok = drop_cols(a[k], PARTIAL[k]) == drop_cols(b[k], PARTIAL[k])
            rep.append(dict(file=fn, table=k.lstrip("# "), result=("MATCH_EXCEPT_EXCLUDED_ROW_COLUMNS" if ok else "DIFF")))
            continue
        rep.append(dict(file=fn, table=k.lstrip("# "), result="MATCH" if a.get(k) == b.get(k) else
                        ("MISSING_IN_OUTPUT" if k not in a else "MISSING_IN_RESULTS" if k not in b else "DIFF")))
for c in CHECKS:
    rep.append(dict(file="(sample checks)", table=c["check"], result=c["result"] + f"（{c['detail']}）"))
with open(OUT / "reproducibility_check.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["file", "table", "result"], lineterminator="\n"); w.writeheader(); w.writerows(rep)
cnt_ = Counter(r["result"].split("（")[0] for r in rep)
print("tables", len(TABLES), dict(cnt_))
bad = [r for r in rep if r["result"] not in ("MATCH", "MATCH_EXCEPT_EXCLUDED_ROW_COLUMNS") and not r["result"].startswith("PASS")]
for r in bad:
    print("NOT MATCH:", r)
sys.exit(1 if bad else 0)
