# Codebook 變更紀錄（v2.2 → v3.0 最終候選）

所有歷史版本都保留，未覆蓋。

| 版本 | 日期 | 檔案 | 摘要 |
|---|---|---|---|
| v2.2 | 第一輪 | `round1_public/CODEBOOK.md` | 第一輪正式樣本（42 筆）使用 |
| v3.0-draft | 2026-12-17 | `phase3_4/codebook_v3.0_draft.md` | 依 Phase 3.3 探索性重讀的初稿。細目見 `phase3_4/codebook_changelog_v2.2_to_v3.0.md` |
| v3.0-draft-revised（r1＋r2） | 2026-12-18 | `phase3_4r/codebook_v3.0_draft_revised.md` | 依研究者 P-01～P-07 修訂（r1），再依確認性前測增列第 13 節（r2），當時寫明「第 13 節優先於前文」。依據見 `phase3_4r/codebook_revision_evidence.csv` |
| v3.0-fc-1 | 2026-12-18 | `phase3_4f/codebook_v3.0_fc1_pre_repilot.md`（複驗編碼者所用版本） | 依「Phase 3.4 最終修訂及複驗指令」二.1–二.10 全面整合 |
| v3.0-fc-2 | 2026-12-18 | `phase3_4f/codebook_v3.0_final_candidate.md` | 依複驗解決方案 R1–R30 修訂各節 |
| **v3.0-final** | 2026-12-18 | `phase3_4f/codebook_v3.0_final.md`（`codebook_version = v3.0-final-2026-12-18`） | 依研究者「Phase 3.4 最終核定」Q1–Q5 及二.1–二.8 定稿（F1–F8） |

## fc-1：依最終修訂指令二.1–二.10

| 指令 | 變更 | 位置 |
|---|---|---|
| 二.1 | 把 r2 第 13 節逐條併入各節，刪除「第 13 節優先」的安排；歷史版本與本紀錄保留 | 全文 |
| 二.2 | 類型表、選項與程式衍生規則同步：第 9 節表格＝`opportunity_type_rules.py` 的判定步驟 0–10；類型對照見 `opportunity_type_mapping_updated.csv` | §9、程式 |
| 二.3 | 分成三欄：`court_holding_finding`（法院的法律認定）、`actual_authority`（實際職務權限）、`holding_relation`（研究者分析分類）。核心證據為 N 或 U 時，衍生 UNDETERMINED-DATA，不衍生確定類型 | §5.1、§9 |
| 二.4 | H4 改輸出 `SPECIAL-H4`，與資料不足的 `UNDETERMINED-DATA` 分開；H4 範圍縮小到「本應經正當程序進入其持有」 | §5.1、§9 |
| 二.5 | 「反覆犯行」拆為 `repeated_target_acts`（actor-case 層級；不同手法、不同事件也計入）與 `repeated_use_within_event`（事件內） | §6 |
| 二.6 | 增設事件層級 `event_access_check`（符合／不符／不明）。K38 事實（二）判為不明 | §1.2；報告第 5 節 |
| 二.7 | §5Ⅰ① 限於擅提或截留公款的原定範圍 | §1.2(4) |
| 二.8 | 金額分為五種口徑：事件涉案價值、個別所得、共同犯罪總額（以 joint_group_id 去重）、全案金額、單筆極值，並定防重複計算規則 | §4.2 |
| 二.9 | 統一特殊值：NONE／NR／NA／UD／UNREAD／SRCMISS，並對應證據狀態 E／D／N／U | §0.2、§0.3 |
| 二.10 | 類型由程式衍生，編碼者不填；程式附單元測試與決定性測試 | §9、程式 |
| 三.3 | `heaviest_statute_cmp` 明定為研究者比照規則；同刑度者並列 | §3 |
| 四 | 預先確立敏感度分析 S1–S7；S7 拆分新增來源 | §10 |

## fc-2：依複驗修訂（R1–R30）

詳見 `final_repilot_report.md` 第 4 節。新增欄位：

| 欄位 | 依據 |
|---|---|
| absorbed_by | R1 |
| legal_count_target_established、legal_count_target_final（取代 legal_count_target） | R1 |
| actor_proceeds_target、actor_proceeds_nontarget（取代 actor_proceeds） | R2 |
| indicted_target_facts_dropped | R3 |
| act_unit | R13 |
| event_amount_note | R17 |
| count_rule_parts | R18 |

新增選項：

| 欄位 | 新增選項 | 依據 |
|---|---|---|
| property_type | 款項（形態未載） | R15 |
| property_owner | 所有人不明（法院定性非公用私有） | R14 |
| restitution | 扣押扣案 | R16 |
| concealment_type | NONE | R5 |
| G1 | 巡查或查核 | R29 |
| G3 | 機關內部調查 | R9 |

改為可複選的欄位：method_type、concealment_type、concealment_by、G2a（R5、R10）。

判準修訂：R6–R8、R11、R13、R19–R23、R26–R28。

## 程式版本

| rules_version | 變更 |
|---|---|
| v3.0-fc-2026-12-18 | 初版 |
| v3.0-fc-2026-12-18b | method_type 可讀多值，overlap_flag 以「|」並列 |
| v3.0-fc-2026-12-18c | H4 事件中，court_holding_finding 為持有類者，overlap_flag 輸出 H1-court |

各版本的主類型判定步驟都相同，只有輔助旗標不同。

## final：依研究者最終核定（F1–F8）

| ID | 依據 | 變更 | 位置 |
|---|---|---|---|
| F1 | Q1、二.4 | 不明或不符事件保留在事件表（`main_analysis`＝no，附 `exclusion_reason`），但不入 actor-case 主類型，也不入主要統計的金額、次數、日數、期間。新增事件層級 `event_period_start/end`，以及程式計算的 `elig_*` 欄位。K38 主類型改為 O2 | §1.2、§6、§9、附錄 B、程式 |
| F2 | Q2 | 27 類比照：無充分依據時填 UD，另列 `aac_category_candidates`；不得稱為官方原始分類。撤回 R12「菸酒歸稅務」 | §2 |
| F3 | Q3 | 成立數須有法院認定依據（否則填 UD，不得推算）；論處數依論罪結果記錄。兩者分別呈現，均不得與官方起訴人次互換。反覆利用分析以實際行為次數及期間為主 | §3 |
| F4 | Q4 | H4 須 holding__ev 為 E 或 D 才衍生 SPECIAL-H4，否則為 UNDETERMINED-DATA | §9、程式 |
| F5 | 二.1–二.3、二.5 | 程式可解析 JSON 陣列；驗證 access、holding、node、`__ev`、method 代碼，空白或非法者回報 INVALID，不產生類型；H3 改為 `h3_flag`，不再加 -H3 後綴，也不造成 MULTI；新增 `validate_coding.py` 作為正式資料的關卡 | §0、§9、程式 |
| F6 | 二.6 | 撤回 R8「單一被告即單獨」：只有判決明載才填單獨，另增可觀察欄位 `sole_defendant_in_judgment`。撤回 R22「依人事身分推定公務員類別」：判決未載填 UD | §2、§6 |
| F7 | Q5 | S7 主因順序核可；另保留四個獨立旗標（`s7_new44_decomposition.csv`）；主因排序不解讀為因果貢獻 | §10 |
| F8 | 二.7 | 所有事件與原始編碼值都保留；排除或無效者附原因，不刪除 | §0、程式 |
| — | 修正 | 刪除 §10 一段殘留的重複表格片段（fc-2 編輯時產生），fc-2 檔案也同步修正 | §10 |

程式：`opportunity_type_rules.py` rules_version **v3.0-final-2026-12-18**。前一版存為 `opportunity_type_rules_fc2026-12-18c.py`。
- 主類型判定的改變：H3 不加後綴；H4 須有 E 或 D 證據；actor 層級只用符合事件；非法值不產生類型。
- 測試：`python3 opportunity_type_rules.py --test`、`python3 validate_coding.py --test`。

類型對照表 `opportunity_type_mapping_updated.csv` 已同步：K38 改為 O2；O3-H3 改為 O3＋h3_flag；新增 NO-ELIGIBLE-EVENT；SPECIAL-H4 規則加入證據條件。

## v3.0-final 修訂註記 a1（2026-12-17，Phase 3.6 統計前修正）

| 項目 | 修訂 | 依據 |
|---|---|---|
| accomplice_role 允許值 | 補列 NR（判決未記載）／UD（有記載但無法判定）／NA（不適用）；既有資料值不變 | 研究者指令「Phase 3.5 最終核定與 Phase 3.6 啟動」二.9 |
| count_rule | 分為 count_rule_all（全部論罪，原欄）與 count_rule_target（目標罪範圍，衍生） | 同上 二.8 |
| equivalent_level | 新增衍生欄 equivalent_level_final（依 D-01／D-02／D-05／D-07 及人事類別規則），原欄保留 | 同上 二.3 |
| 事件群組 | 新增 event_group_id（K122a-EG1） | 同上 二.7 |
| 數值欄 | 新增 *_num／*_status；缺漏、約略、非金錢不轉為 0 | 同上 二.1、二.2 |

修正逐筆紀錄：`phase3_6/data_quality_corrections_log.csv`（程式版本 p36-analysis-v1.0-2026-12-17）。

## v3.0-final 修訂註記 a2（Phase 3.6.1 定稿）

- 內容：統計分析規則附錄 `codebook_v3.0_final_analysis_appendix_a2.md`（A–I 節）。主要項目：
  - act_unit 分列及反覆犯行判斷（D）；
  - actor 層級欄位範圍與成立罪數為主要指標（B）；
  - S4 只依分類規則分組（G-1）；
  - X5 精度至日（E、G）；
  - 共同犯罪上限之缺漏規則（F-2）；
  - SPECIAL-H4 正名為「特殊持有取得」（H-1）；
  - 官方統計罪名範圍、分母與註記統一（I）。
- 不改編碼定義、允許值、類型衍生規則或任何已編碼值；codebook 本文與歷次版本均保留。
- 版本識別碼註記：codebook 及衍生程式版本字串「v3.0-final-2026-12-18」是編定時寫入的識別碼。依 repository 提交紀錄，該版實際提交於 2026-12-17（UTC）。為保持與已編碼資料一致，識別碼不更改。
