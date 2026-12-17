# 基層公務體系人員職務接觸財物型貪瀆案件之犯罪機會與廉政法遵風險（第二輪，v2.0.0）

**Opportunity Structures and Integrity-Compliance Risks in Property-Related Corruption Cases Involving Frontline Public-Sector Personnel in Taiwan — Round 2 (v2.0.0)**

> **狀態：已公開（v2.0.0，2026-12-17）。** 第一輪資料保留在 repository 根目錄（v1.0.0），本資料夾為第二輪。公開範圍依研究者核定之審查結果（見文末「公開決定」）。

論文題目全名：基層公務體系人員職務接觸財物型貪瀆案件之犯罪機會與廉政法遵風險——以官方起訴統計與裁判內容分析為中心。

License: CC BY 4.0（沿用第一輪，見 repository 根目錄 `LICENSE`）

## 概述

本研究分兩部分：

- **官方起訴統計**：整理廉政署年報起訴書分析附表（105–114 年，人次）。
- **裁判內容分析**：法院認定下列目標罪成立的有罪裁判，依 codebook v3.0-final 編碼。
  - 貪污治罪條例第4條第1項第1款
  - 同條例第5條第1項第1款
  - 同條例第6條第1項第3款

第二輪與第一輪（本 repository 根目錄，v1.0.0，39 件、42 列）的差異：

- 研究期間向前延伸一年：2016-08-01～2026-07-31，以事實來源裁判日判斷。
- 搜尋補強。
- 分類規則修訂（D-01～D-08）。
- 新增事件層級編碼與犯罪機會類型（O1–O5、SPECIAL-H4、MULTI）。

判決書是法院為了認定犯罪事實而寫的文件，不是機關內控的調查報告。所以這份資料描述的是「判決怎麼寫」，不是「機關實際怎麼運作」。本研究只作描述，不作因果推論。

## 樣本（最終分析資料版本：Phase 3.6.1）

| 項目 | 數量 |
|---|---|
| 事實來源裁判（案件） | 73 |
| actor-case（主要分析單位） | 83 |
| 符合資格事件 | 89 |

- 同一人若在不同裁判各有犯行，各計一列 actor-case。本研究不宣稱已查證不重複自然人數，原因見研究限制。
- 公開 actor 表另含 K78a 一列（`analysis_include=no`），只供「職務接近關係不明」敏感度分析 D-K78a 使用。
- 未公開的列：
  - V013：與 V057 重複的列；
  - V045：不符職務接近標準的列。

## 檔案結構

| 路徑 | 說明 |
|---|---|
| `README.md` | 本檔 |
| `DATA_DICTIONARY.md` | 公開 CSV 的欄位說明、類型與值域 |
| `CHANGELOG.md` | 第二輪版本紀錄 |
| `REPRODUCIBILITY.md` | 公開資料重現性驗證結果 |
| `data/actor_case_public.csv` | actor-case 表（84 列、75 欄，經欄位審查） |
| `data/offense_event_public.csv` | 事件表（93 列、37 欄＝上述 84 列 actor 的全部事件，含不入主分析的不明事件；`main_analysis=yes` 共 89 列） |
| `data/official_statistics_aac_public.csv` | 廉政署起訴書分析附表整併檔（105–114 年，3,260 列） |
| `data/search_log_round2.csv` | 第二輪搜尋紀錄（678 次查詢；不含裁判清單） |
| `code/reproduce_tables.py` | 僅讀 `data/` 即可重現主要統計表的程式（標準函式庫） |
| `results/analysis_tables_AD.md` | 私人流程產出的分析表 A–D（43 表），作為比對基準 |
| `results/thesis_key_tables.md` | 論文正文核心統計表 12 表 |
| `docs/METHODOLOGY_round2.md` | 研究方法整理稿 |
| `docs/SEARCH_STRATEGY_round2.md` | 搜尋策略與涵蓋報告 |
| `docs/CODEBOOK_v3.0_final.md` | 編碼書 v3.0-final（版本識別碼 v3.0-final-2026-12-18） |
| `docs/CODEBOOK_analysis_appendix_a2.md` | 分析規則附錄 a2（Phase 3.6.1 分析規則） |
| `docs/CODEBOOK_CHANGELOG.md` | 編碼書變更紀錄（含修訂註記 a1、a2） |
| `docs/PRIVACY_REVIEW.md` | 逐檔與逐欄個資及可辨識性審查 |
| `docs/privacy_review_files.csv`、`docs/privacy_review_columns.csv` | 審查明細 |
| `docs/PUBLIC_FILE_LIST.md` | 最終公開檔案清單與 SHA-256 |

## 重現

```bash
python3 code/reproduce_tables.py
```

程式需要 Python 3.9 以上，只用標準函式庫。輸出寫到 `output/`：

- `analysis_tables_AD.md`
- `thesis_key_tables.md`
- `reproducibility_check.csv`

程式會與 `results/` 逐表比對，全部一致時結束碼為 0。本程式不讀取任何私人檔案，也不產出引文檔。驗證結果見 `REPRODUCIBILITY.md`。

## 不公開的資料

以下資料保留在研究者私人 repository：

- 被告姓名；
- 判決引文與逐變項證據長表；
- 候選與排除裁判清冊；
- 研究者原稿；
- 二次編碼工作檔；
- 代表案例檔（含職稱及事實段落索引）；
- 歷次編碼書草稿與試編碼紀錄。

## 研究限制（摘要）

- **司法可見性**：
  - 樣本只含法院認定目標罪成立的有罪裁判。
  - 不起訴、緩起訴、行政處理、未發現的事件不在樣本內。
  - 起訴目標罪但判決改論他罪的事實不入事件表（R3）。
  - 目標罪成立、因想像競合從一重論以他罪者仍在事件表（R1；K122a-E1、E3，absorbed_by＝貪§4Ⅰ⑤）。
- **跨案自然人識別**：
  - 分析單位為 actor-case。裁判書姓名多經遮蔽，無法以姓名完整比對。
  - K46 與 K68 無法確認是否同一人。
  - 正文表不列自然人數。
- **記載缺漏**：
  - 發現、掩飾、控制規避等變項有 30–70% 未記載。
  - NR＝判決未記載，不表示不存在。
- **期間精度**：
  - 符合事件期間精度：日 54、月 21、約略 3、年 1、UD 4。
  - 月、年精度以最大可能跨距計算。
- **口徑不同**：官方統計與裁判樣本的期間、單位、罪名歸類、時點都不同，只作結構並列。
- **其他**：搜尋依第三方索引（TaiLexi），未能以司法院系統交叉驗證；裁判確定狀態未逐案核實。

## 公開決定（研究者核定，2026-12-17）

1. **P-1 裁判識別碼（已決定，2026-12-17）**：研究者決定**保留** `fact_source_judgment`、`joint_group_id`、`joint_component` 三欄，與第一輪公開法院、字號、日期的做法一致。本資料源自司法院公開裁判書；本 repository 不另公開被告姓名、判決引文或其他個人資料。
2. **P-2 方法稿中的論文性質用語（已決定，2026-12-17）**：維持「研究所課程研究論文，非學位論文」。
3. **P-3 文字結論稿（已決定，2026-12-17）**：`empirical_findings_v3.1.md` 不公開，保留為論文撰寫與研究分析之內部參考文件；本資料夾只公開統計表。

## 引用

目前沒有正式發表資訊，也沒有 DOI。建議暫以下列格式引用第二輪資料，作者欄請依正式署名調整：

> 杜雅涵. (2026). *taiwan-public-sector-corruption-opportunity-study* (Version 2.0.0) [Data set]. GitHub. https://github.com/andreaduh16-dotcom/taiwan-public-sector-corruption-opportunity-study/tree/3d490602d7a2ba51e5f0c606fa4013ccb5c039dd/round2

版本識別：

| 項目 | 值 |
|---|---|
| 資料版本 | v2.0.0（commit `3d490602d7a2ba51e5f0c606fa4013ccb5c039dd`） |
| 分析資料版本 | Phase 3.6.1（研究者核定之最終分析資料版本） |
| 編碼書 | v3.0-final（版本識別碼 v3.0-final-2026-12-18）＋修訂註記 a1、a2 |
| 分析程式 | p361-analysis-v1.2-2026-12-17；公開重現程式 public-reproduce-v1.0 |
| 第一輪 | v1.0.0（commit `1e725209baac544b5b89bd2a4091f6c6b4e75563`，repository 根目錄） |

論文中引用數字時，建議註明「v2.0.0、Phase 3.6.1」，並以上列 commit 連結（不以 main 分支連結），因 main 分支日後可能更新。
