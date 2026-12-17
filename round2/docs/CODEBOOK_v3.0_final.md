# Codebook v3.0 定稿（final，2026-12-18）

> **狀態：FINAL（定稿）。版本識別值 `codebook_version = v3.0-final-2026-12-18`；衍生程式 `rules_version = v3.0-final-2026-12-18`。**
> 研究者於 2026-12-18 核定（Q1–Q5 及程式、規則修正指示），用於 Phase 3.5 全量正式編碼。正式資料每列須記錄 `codebook_version`。
> 定稿修訂處以〔F#〕標示（見 `codebook_changelog_final.md`）。
> 本版把 r1（第 0–12 節）與 r2（原第 13 節）**完整整合進各節**，不再有「某節優先於前文」的安排。
>
> 歷史版本保留、不覆蓋：
> - v2.2：`round1_public/CODEBOOK.md`
> - v3.0-draft：`phase3_4/codebook_v3.0_draft.md`
> - v3.0-draft-revised（r1＋r2）：`phase3_4r/codebook_v3.0_draft_revised.md`
>
> 變更紀錄：`codebook_changelog_final.md`。衍生規則程式：`opportunity_type_rules.py`（rules_version v3.0-final-2026-12-18）；格式驗證程式：`validate_coding.py`。
> fc-2：依複驗（`final_repilot_report.md`）的解決方案 R1–R30 修訂各節，修訂處以〔R#〕標示；複驗前版本存於 changelog 所列路徑。
>
> **格式規則〔R24〕：** 可複選欄位一律以 JSON 陣列輸出；單選欄位為字串；`__ev` 依 0.3 節，**每個【核】類別變項各附一欄**（如 `method_type__ev`、`duty_position__ev`），不得省略或合併為單一物件；選項文字須與本編碼書完全一致（含全形括號）。〔F5〕Phase 3.5 每批以 `validate_coding.py` 檢查；未通過者（非目標罪、非法代碼、缺欄、含姓名）不得進入正式分析資料，但原始資料與排除原因全部保留（〔F8〕）。
>
> 標記：
> - 【核】核心變項，入主要描述統計
> - 【輔】輔助質性，不入主要頻率統計
> - 【衍】由程式依規則產生，**編碼者不填**
> - 【帶】由篩選清冊（screening_v3）程式帶入，編碼者不改

---

## 0. 通用規則

### 0.1 編碼原則

1. 只編裁判明載內容。推論不得寫入類別欄，只能寫入 `coding_notes`，並標 `[推論]`。
2. **法院用語優先。** 法院的法律評價（持有、定性、既遂、罪數）照事實來源裁判；審級間不同時，以後續維持者為準。
3. **三個層次分開記錄，不得混用：**
   - **法院的法律認定**：例如「職務上持有」；
   - **裁判所載的事實**：例如實際的職務權限；
   - **研究者建立的分析分類**：例如 holding_relation、opportunity_type。
4. **兩組名稱分開，不得混用：**
   - 罪名：起訴法條、法院認定的目標罪名、研究者比照用的最重罪名；
   - 分類：官方原始分類、研究者比照分類（判決端只有比照分類）。
5. **不得以機關屬性推論層級。** 層級只依 screening_v3 已核定的 `equivalent_level`。
6. **不得強制歸類。** 規則無法決定時，照第 0.2 節的特殊值填寫。

### 0.2 特殊值（統一處理規則）

| 代碼 | 名稱 | 使用時機 | 範例 |
|---|---|---|---|
| `NONE` | 無 | 裁判**明載**不存在 | 判決明載「無犯罪所得」「單獨犯之」 |
| `NR` | 未記載 | 相關段落已讀完，裁判沒有記載 | 判決未載首次察覺者 |
| `NA` | 不適用 | 依變項定義，本列在邏輯上不需要此欄 | restitution 在本人無所得時；G4 在無自首主張時填 `NONE` 而不是 NA |
| `UD` | 無法判斷 | 裁判有記載，但互相矛盾或不足以在選項中擇一 | 法院稱「掌管而持有」，但事實未載權限依據 |
| `UNREAD` | 未讀 | 相關段落或附表**本研究未閱讀** | 長附表未逐列讀 |
| `SRCMISS` | 資料源缺漏 | 資料庫回傳的全文沒有該段落或附表，例如附表未收錄 | N06 附表 |

- **`NR`、`UNREAD`、`SRCMISS` 不得互換**，也不得改填 `NONE`。
- 統計時，這六種值一律分開列出，不得併入任何實質類別，也不得從分母中無聲刪除。

### 0.3 證據狀態 `__ev`（每個核心類別變項都附）

| 代碼 | 意義 |
|---|---|
| E | 明確記載 |
| D | 可由裁判事實直接確認，須在 note 寫出依據 |
| N | 未記載，對應 NR、UNREAD、SRCMISS |
| U | 記載矛盾或不明，對應 UD |

每個 E 或 D 值都須在證據長表留下最短支持引文（≤60 字，不含人名）及位置。

### 0.4 時間切分點

取下列三者中**最早**的一個：
- G2a：機關內部確認為本人所為；
- G2b：偵查機關知悉；
- G4：自首，或向主管、政風坦承。

切分點之前的隱匿行為入 E 組掩飾；之後的行為入 G 組。切分點不明時，掩飾欄註明「時點不明」。

---

## 1. 編碼單位、事件表與納入確認

### 1.1 層級

| 層級 | 識別碼 | 說明 |
|---|---|---|
| 案件 | `case_cluster_id` | 以事實來源裁判為準 |
| 裁判書 | `fact_source_judgment` | 同案他審級記在 `same_case_other_judgments` |
| 自然人 | `person_id`【帶】 | 同一人跨案共用；遮蔽者以「裁判＋代號」為鍵 |
| **actor-case（主表，主要單位）** | `actor_id` | |
| **目標犯罪事件（事件表）** | `offense_event_id` = `actor_id`-E1… | 見 1.2 |

### 1.2 目標犯罪事件表

**(1) 只收目標罪。** `event_target_statute` 的**封閉清單**是：貪§4Ⅰ①、貪§5Ⅰ①、貪§6Ⅰ③。

- 貪§5Ⅰ②（詐取）、§4Ⅰ⑤（收賄）、刑法詐欺、竊盜、業務侵占、詐欺得利等，**一律不得進入事件表**。
- 這些只記在主表的 `co_offenses` 與 `co_offense_note`。
- 程式在衍生類型時會檢查；遇到非目標罪會報錯，不會產生類型。
- 〔R1〕**被想像競合吸收的目標罪：** 法院於理由中明載目標罪成立，但因想像競合從一重論以非目標罪（例：K122a 事實二㈡㈣，§6Ⅰ③ 與 §4Ⅰ⑤ 從一重論收賄）者，**仍入事件表**，並填 `absorbed_by`（吸收它的罪名；未被吸收填 NA）。法院未認定目標罪成立者，不入。
- 〔R3〕起訴時為目標罪、判決改論非目標罪的事實（例：K106 事實一㈠至㈢），不入事件表；在主表 `indicted_target_facts_dropped` 記其事實編號與改論罪名，供 S4 使用。

**(2) 開列條件。** 每個 actor-case 至少有一個事件列。以下情形另開事件列：
- 同一 actor-case 有兩個以上目標罪事實；**且**
- 各事實在 `offense_node`、`holding_relation`、`property_type` 中至少一項不同。

只有次數不同而節點相同者（例如同一窗口反覆收款），不另開事件列，次數記在 E 組。
- 〔R30〕`node_detail` 或手法不同而上述三欄相同者（例：C01 收款截留與退費沖減），**不另開事件列**；以 `node_detail` 與複選 `method_type` 記錄差異。

**(3) 事件層級納入確認 `event_access_check`【核】。** 每個事件都須獨立確認，是否符合本研究「職務接觸財物」的操作性界線（第一輪 METHODOLOGY；排除理由 TYPE_NO_OCCUPATIONAL_ACCESS）：

| 值 | 定義 |
|---|---|
| `符合` | 判決載明該財物因本人職務而進入其持有、管領、經手，或使其得以接近 |
| `不符` | 判決載明財物與本人職務無關，僅因同一建物或場所而接近；或檢察官、法院明載未利用職務 |
| `不明` | 判決未載本人如何接近該財物，且財物不屬其職務範圍 |

- `不符` 的事件不入機會分析，並提報研究者。
- `不明` 的事件保留在事件表，但類型衍生為 `UNDETERMINED-ACCESS`。
- **actor-case 的納入不受影響**：只要至少一個事件為 `符合`，即依原篩選結果納入；若全部事件都是不符或不明，程式輸出 `NO-ELIGIBLE-EVENT(...)`，提報研究者決定。
- 〔F1〕**主要分析只用 `符合` 事件（研究者核定 Q1）：** 不明或不符事件保留在事件表（`main_analysis`＝no，附 `exclusion_reason`），但：
  - 不進入 actor-case 主類型衍生（例：K38 主類型為 O2，不標 MULTI）；
  - 主要犯罪機會統計中的金額、行為次數、犯罪日數、犯罪期間，**只加總 `符合` 事件**（程式由事件表計算 `elig_*` 欄位）；
  - 完整事件紀錄供敏感度分析使用。
- K38：事實（一）符合，O2；事實（二）入營用品，判決未載接近方式且非其職務範圍 → 不明（研究者核定）。

**(4) 貪§5Ⅰ① 的範圍。**
- 僅限本研究原定的「意圖得利，擅提或截留公款」，也就是公款在法定、預算或公庫程序中被擅自提取或截留不撥付。
- 不得把一般侵占或挪用歸入 §5Ⅰ①，除非法院本身論以此罪。
- 第二輪仍未找到符合判決。

---

## 2. A 組：案件、行為人、機關

| 變項 | 標記 | 允許值 | 規則 |
|---|---|---|---|
| case_cluster_id, actor_id, fact_source_judgment, fact_source_date, court, judgment_level, same_case_other_judgments | 【帶】 | | |
| appellate_fact_difference | 【核】 | 一致／不一致（說明）／僅單審／未比對 | |
| person_id, sample_source（A／B／C）, in_round1_period（yes／no）, personnel_status, equivalent_level, soldier_flag, rank_grade_unstated | 【帶】 | | 由 screening_v3 帶入 |
| inclusion_change_reason | 【帶】 | 原樣本／分類規則修訂（D-01～D-08 重判）／搜尋補強（期內新檢索）／期間擴張（2016-08-01～2017-07-31） | 供第 10 節敏感度分析 |
| agency, department, job_title | 【核】 | 照判決 | 遮蔽者註明 |
| agency_admin_level | 【核】 | 中央／直轄市／縣（市）／鄉（鎮、市）／受託民間機構／UD | 只依行政隸屬。國防部及所屬部隊屬中央 |
| agency_function | 【核】 | 一般行政／環保清潔／社政／民政戶政／地政／交通監理／交通運輸（非監理）／財稅／農林／教育文化／衛生／警政／矯正／國防軍事／原住民族事務／金融（受託）／其他 | 業務屬性，與行政層級**不同層次** |
| agency_cat_aac_cmp | 【核】研究者比照 | 中央行政／地方行政／多元委託或無法比照 | 依 agency_admin_level：中央 → 中央；直轄市、縣市、鄉鎮市 → 地方；受託民間 → 依委託機關，委託機關多元時填「多元委託或無法比照」 |
| aac_category_cmp | 【核】研究者比照 | 廉政署 27 類（附錄 A） | 依被侵占財物所屬業務歸類，不依行為人所屬機關；附 `aac_category_rule`。〔F2〕依判決所載實際業務性質及官方分類說明判斷；**無充分依據時填 UD**，並於 `aac_category_candidates`（陣列）列出候選類別，不得逕行擇一（例：菸酒查緝沒入物 → UD，候選：稅務、工商監督管理）。本欄是**研究者比照分類**，報告中不得稱為官方原始分類 |
| grade_aac_cmp | 【核】研究者比照 | 委任以下／約聘僱／委託公務員／無法比照 | 任用委任、相當委任、軍士官依 D-01 比敘、交通事業業務佐 → 委任以下；約僱、約聘、約用、定期僱用 → 約聘僱；臨時人員、清潔隊員、技術士、士兵 → 無法比照 |
| public_official_type | 【核】 | 身分公務員／授權公務員／委託公務員／UD | 〔F6〕只依判決所載法律認定填寫（如判決引刑§10Ⅱ①前段、後段或②，或明稱「依法令服務於國家機關而具有法定職務權限」）；判決未載者填 **UD**。**不得**僅憑人事身分（任用、軍職、約聘僱）推定刑法公務員之具體類別；人事身分另見 personnel_status |
| acting_capacity | 【核】 | 本職／職務代理（請假、交接、缺額）／臨時指派／UD | 〔R11〕判決用「代理」者（含原承辦人離職、退伍而缺額時之代理，例：K106） → 職務代理；判決未稱代理之事實分派 → 臨時指派 |
| supervisor_status | 【帶】 | | 不重判 |
| conviction_status | 【核】 | 有罪／有罪免刑／部分有罪 | 〔R23〕本判決就本人被訴的任一事實諭知無罪、免訴、不受理或不另為無罪諭知者 → 部分有罪 |
| （性別） | 不納入 | | P-04 |

---

## 3. B 組：法律

| 變項 | 標記 | 允許值 | 規則 |
|---|---|---|---|
| indictment_statute | 【核】 | 法條碼（如 ACU§4-1-1）／NR | 〔R3〕依判決「公訴意旨」「起訴書記載」段落填寫；判決明列法條 → `__ev`＝E；只描述罪名而未列條號 → D。判決完全未述起訴法條時才填 NR。不另讀起訴書 |
| court_target_statute | 【核】 | 貪§4Ⅰ①／§5Ⅰ①／§6Ⅰ③，可複選 | **封閉清單**；法院認定成立者 |
| target_offense_subtype | 【核】 | 侵占／竊取／擅提／截留 | 照判決 |
| statute_change | 【核】 | NONE／起訴→判決變更／審級間變更 ＋ 方向 | 指法條層次的變更。〔R3〕indictment_statute 有值時，不得填 NR：相同 → NONE；不同 → 起訴→判決變更。僅身分（如受委託公務員）更正而法條未變者 → NONE，於 note 記錄 |
| subtype_change | 【核】 | NONE／侵占↔竊取（說明） | 例：K76 |
| characterization_change | 【核】 | NONE／公有↔公用↔非公用私有（說明）／NR | 例：K68。〔R19〕以判決所述起訴定性與法院定性比較；判決未述起訴定性者 → NR，不得以法院採「有利被告」之說明推定起訴定性 |
| heaviest_statute_cmp | 【核】研究者比照 | 法條碼；同刑度且無法可靠區別者並列，例如「ACU§4-1-1 \| ACU§4-1-5」；UD | **研究者比照規則，非官方明示：** 本 actor 所有成立罪名中，法定本刑上限最重者；上限相同時比下限；仍相同者並列，**不得任意擇一** |
| co_offenses | 【核】 | 罪名列表／NONE | |
| co_offense_note | 【輔】 | 文字 | 非目標罪事實所利用的機會與節點 |
| legal_count_target_established | 【核】 | 整數／UD | 〔R1、F3〕法院認定**成立**之目標罪罪數，含被想像競合吸收者（K122a＝3）。須有法院認定依據（理由欄明載各該事實成立目標罪）；判決未逐一認定者填 UD，**不得自行推算** |
| legal_count_target_final | 【核】 | 整數 | 〔R1、F3〕依裁判論罪結果記錄：從一重後仍以目標罪**論處**之罪數（K122a＝1）。〔F3〕成立數與論處數**分別保留、分別呈現**；兩者都是法律罪數，**均不得**與官方起訴人次互換。反覆利用分析以 E 組實際行為次數及期間為主要觀察變項 |
| legal_count_all | 【核】 | 整數 | 全部論罪罪數 |
| count_rule | 【核】 | 單純一罪／接續犯一罪／集合犯／數罪併罰／按日分論／想像競合從一重／混合 | 〔R18〕適用兩種以上者一律填「混合」，構成項目另填 `count_rule_parts`（陣列，取前六項選項） |
| art12_applied | 【核】 | 全部適用／部分適用（附 `art12_note`）／未適用（法院論及而不適用）／不適用（金額逾 5 萬元，法院未論）／NR | 貪§12Ⅰ |
| sentence_summary | 【輔】 | 文字 | |
| legal_issue_notes | 【輔】 | 文字 | |

---

## 4. C 組：財物與金額

### 4.1 財物性質（事件層級）

| 變項 | 標記 | 允許值 | 規則 |
|---|---|---|---|
| property_type | 【核】 | 現金／匯票支票匯款／款項（形態未載）〔R15〕／預借或暫付款／有價證券或票券／器材物料／回收物或廢棄物／扣押沒入物／遺失或拾得物（含動物）／違禁物／其他 | 事件單選 |
| property_owner | 【核】 | 機關／機關代收之民眾款／第三人私有／廠商／丟棄物（依法院定性）／所有人不明（法院定性非公用私有）〔R14〕／混合／UD | 民眾繳至窗口之款，依法院所認被害人；受託銀行代收的公庫款 → 機關代收。〔R14〕民眾繳納之規費、罰鍰，法院認屬機關公款者 → 機關（例：C01） |
| judgment_property_characterization | 【核】 | 公款／公有財物／公用財物／非公用私有財物／其他 | 照判決 |
| property_origin_nature, property_description | 【輔】 | 文字 | |

### 4.2 金額：五種口徑分欄，防止重複計算

| 變項 | 層級 | 定義 | 規則 |
|---|---|---|---|
| `event_property_value` | 事件 | **目標罪涉案財物價值**：法院認定本事件被侵占、竊取財物的價值 | 只計目標罪；判決只載變賣所得而未認定財物價值者填 NR，並在 `amount_basis` 註明 |
| `event_amount_basis` | 事件 | 判決認定／附表合計（判決載）／本研究加總／判決載估價方法／判決僅載所得 | 〔R17〕**封閉選項，單選**；計算式、更正說明另填 `event_amount_note`。判決明載總額者 → 判決認定（即使判決同時列出算式） |
| `actor_proceeds_target` | actor-case | **個別行為人目標罪所得**〔R2〕：法院就本人目標罪事實認定的犯罪所得（沒收或追徵依據） | NONE＝判決明載無所得；判決未區分目標與非目標所得者 → UD，並註明；共同受益 → UD |
| `actor_proceeds_nontarget` | actor-case | 〔R2〕法院就本人非目標罪（如賄款、詐取）認定之所得 | 只作描述，不入目標罪金額統計（例：K122a 賄款 6 萬元、K68 非目標 400 元） |
| `joint_offense_total` ＋ `joint_group_id` | actor-case | **共同犯罪總額**：共同正犯共同侵占的總額 | 同一 joint_group_id 的各 actor 填相同值；**統計時每個 joint_group_id 只計一次** |
| `case_total_amount` | 案件 | **全案金額**：判決所涉全部金額，含非目標罪與他被告 | 只作描述；**不得**與前述各欄相加 |
| `single_amount_min` / `single_amount_max` | 事件 | 附表單筆或判決列舉各筆的最小值與最大值 | 〔R20〕判決以附表或分項（如事實二㈡㈢㈣）列出各筆金額者照填；事件只有一筆者 → 兩欄均填該額；判決未分筆者 → NR。UNREAD 或 SRCMISS 照實填 |
| `restitution` | actor-case | 全數繳回／部分繳回／超額繳回／和解返還第三人／扣押扣案（非自行繳回）〔R16〕／未繳回／NA（本人無所得）／NR | 另填 `restitution_by`：本人／共犯／他人 |

**防止重複計算的統計規則：**
- actor 層級的目標罪金額＝本人各事件 `event_property_value` 之和。
- 案件或共犯層級的金額使用 `joint_offense_total`，以 `joint_group_id` 去重。
- 兩者不得相加。
- 金額統計須註明使用哪一種口徑。

---

## 5. D 組：持有接近關係、業務流程、犯罪節點（事件層級）

### 5.1 三個層次分欄

| 變項 | 層次 | 允許值 | 規則 |
|---|---|---|---|
| `court_holding_finding` | **法院的法律認定** | 職務上持有／管領／經手／非其持有（法院明載）／法院未論 | 照判決用語，附引文。〔R28〕須見於**理由欄**之法律評價（如「係職務上持有之物」）；僅事實欄描述職務者 → 法院未論 |
| `actual_authority` | **裁判所載事實** | 單獨保管或處分／共同保管／經手轉交／使用（領用）／無／NR | 依事實欄與證據論述所載的實際職務權限，不依法院結論反推。〔R28〕窗口收款、代收後應入帳或繳庫者 → 經手轉交；判決明載本人另負保管責任（保管庫存、零用金）者 → 單獨保管或處分 |
| `holding_relation` | **研究者分析分類** | 見下表 | 依前兩欄，並依判定順序歸類 |

`holding_relation` 的判定順序為 **H3 → H4 → H2 → H1 → H9**：

| 值 | 定義 | 判準 |
|---|---|---|
| H3 共犯中他人持有 | 本人對該財物無持有，由共同正犯持有 | 判決的共犯論述（例：K49 隊長持有） |
| H4 特殊持有取得 | 依職務流程，該財物本應經正當程序進入本人或本單位持有，但本人以偽造、冒用等手段完成取得 | 例：K07 偽刻印章提領連隊款。**詐領原不屬其持有之款，屬非目標罪，不屬 H4**。〔R4〕法院同時認定「職務上持有」者仍為 H4；程式另輸出 overlap_flag＝`H1-court`，供敏感度分析（K07-E2） |
| H2 職務衍生接近 | 本人因職務得接近，但財物由他人持有或保管 | court_holding_finding＝非其持有，或事實載保管人為他人 |
| H1 職務上持有 | 本人依職務（含代理、指派）持有、管領或經手 | 須 court_holding_finding 或 actual_authority **至少一項為 E 或 D** |
| H9 不明 | 上列皆無法判定 | |

- 〔R7〕`holding_relation__ev` 取**支持該分類之欄位**中證據較強者（例：H1 依 actual_authority＝E 成立，而 court_holding_finding＝法院未論 → E）；兩欄互相矛盾（法院認持有而事實載他人保管）時 → U。E＝判決明文描述本人持有或保管；D＝由職稱、業務描述推得。
- 若法院稱「持有」，但 actual_authority＝NR 且事實未載權限依據，`holding_relation`＝H1，`__ev`＝U（例：N07）。

### 5.2 業務流程與犯罪節點

- `duty_position`（可複選）：本人在正常業務流程中負責的環節。
  - 依判決所載職務內容填寫。
  - 判決只以「職務上持有、經手」描述其職務者，可據以填寫，`__ev`＝D，並註明。
- `offense_node`（事件單選）：財物脫離應有流向的那一步。依下表**先判款項或財物來源**：

| 財物來源與犯行時點 | offense_node |
|---|---|
| 由機關外部（民眾、廠商、受補助者、同袍繳費）交付，應入機關帳戶或轉交指定對象，在**入帳、繳庫、轉交前**脫離 | **收取至入帳**（細項另填 `node_detail`：收款／受理交存／登帳／繳庫解繳／退費沖減／代收轉交） |
| 由機關撥出、應付給外部對象，在付出前脫離 | **付款轉付** |
| 由機關撥出、由本人保管或使用的款物（預借、零用金、周轉金、庫存、扣押物） | **保管** 或 **預借** |
| 同上，犯行在核銷時以不實憑證使應繳回的結餘歸己 | **核銷** |
| 發放給受領人的款物 | **發放** |
| 實物流程 | **清運**（含收取後至過磅或分類前的暫置）、整理分類、計量、銷毀、領用、財物移交、產製管理、執勤看守 |
| 本人無相關職務 | **無相關職務**（只在 H2 或 event_access_check≠符合時使用） |

- 共犯案件中，offense_node 填全案共同節點；本人的具體行為記入 `actor_act_text`。
- `offense_node__ev`：E／D／N／U。
- `node_same_as_duty`【衍】：yes／no／部分。

---

## 6. E 組：犯罪實行

| 變項 | 層級 | 標記 | 允許值 | 規則 |
|---|---|---|---|---|
| method_type | 事件 | 【核】可複選〔R5〕 | M1 截留／M2 挪用／M3 取走或轉賣實物／M4 以不實文書使款項歸己／M5 自他人持有處竊取／M6 低報計量或數量／M9 其他 | M1 與 M2 的判準：判決載本人在切分點前有補回、循環歸墊者 → M2；否則 → M1。method 不改變機會類型。〔R5〕同一事件兼有兩種以上手法者複選（例：C01＝M1、M4），不擇一；取得與侵占分離時（先正當取得、後另行起意侵占），填侵占時之手法 |
| offense_method | 事件 | 【輔】 | 文字 | |
| concealment_type | 事件 | 【核】可複選〔R5〕 | NONE（判決明載未隱匿）／作廢或註銷收據聯單／未開收據／重製或變造收據文書／偽造簽名或印章／不實核銷憑證／不實登載帳冊清冊／挪後補前／系統資料或狀態改動／利用不知情他人／其他／NR | 限切分點前的**隱匿**行為；取得財物所用的不實文書屬 method，不重複記入 |
| concealment_by | 事件 | 【核】可複選 | 本人／共犯／他人（非共犯）／NA／NR | 例：K46 主管為其掩蓋。〔R6〕concealment_type＝NONE → NA；concealment_type＝NR → NR；有隱匿行為 → 依判決填行為人 |
| event_period_start, event_period_end | 事件 | 【核】 | YYYY-MM-DD／YYYY-MM／YYYY／NR | 〔F1〕本事件取得行為之期間 |
| crime_period_start, crime_period_end | actor-case | 【核】 | YYYY-MM-DD／YYYY-MM／YYYY／NR | 全部目標罪事件之期間；〔F1〕主要分析改用程式由 `符合` 事件計算之 `elig_period_start/end` |
| period_precision | actor-case | 【核】 | 日／月／年／約略 | |
| **act_count_stated** | 事件 | 【核】 | 整數／原文／NR／UNREAD | **實際行為次數：** 取得、侵占、竊取行為的筆數。聯繫、簽收、變賣、交付價金都**不計**。多個附表照判決組成記錄，不自行去重（附表可能重疊者於 note 註明，例：C01）。〔R13〕另填 `act_unit`（筆／次／車次／件）；物品件數不等於行為次數（K44 一次移置 8 瓶＝1）；先正當收取、後一次侵占者計侵占行為（K106＝1） |
| **offense_days** | 事件 | 【核】 | 整數／NR／UNREAD | **犯罪日數：** 取得行為的不同日期數。附表只有簽收、聯繫或變賣日期者 → NR；〔R27〕判決只載期間而無日期者 → NR，期間記於 crime_period |
| （法律罪數） | actor-case | | 見 B 組 legal_count_target_established／_final 與 legal_count_all | 三種數字**不得互換或互推** |
| **repeated_target_acts** | actor-case | 【核】 | yes／no／UD | **actor-case 層級的反覆目標犯罪行為：** 本人全部目標罪事件的取得行為合計 ≥2 次 → yes。**不論是否同一手法或同一事件**。〔R26〕非目標罪事實（含起訴為目標罪、判決改論非目標罪者）**不計** |
| **repeated_use_within_event** | 事件 | 【核】 | yes／no／UD | **同一事件或機會結構內的反覆利用：** 同一事件（同節點、同持有關係）的取得行為 ≥2 次 → yes。〔R21〕act_count_stated＝1 → no；act_count_stated 為 NR／UNREAD → UD |
| repeated_access | actor-case | 【核】 | yes／no／NR | 判決明載本人在職期間可反覆接觸同類財物。〔R26〕須有明文（如「負責歷次銷毀作業」）；由職務性質推得者 → NR，並於 note 說明 |
| accomplice_structure | actor-case | 【核】 | 單獨／機關內共犯（同級）／機關內共犯（上下級）／機關外共犯／間接正犯（利用不知情者）／NR | 可複選。〔F6〕只有判決明載單獨犯行（或明載無共犯）時才填「單獨」（`__ev`＝E）。**不得**因本判決只有一名被告即認定單獨；此情形填 NR，另於 `sole_defendant_in_judgment`＝yes 記錄可觀察事實 |
| sole_defendant_in_judgment | actor-case | 【核】 | yes／no | 〔F6〕事實來源判決之被告是否只有本人（可觀察事實，不等於單獨犯行） |
| accomplice_role | actor-case | 【核】 | 持有人／非持有共同正犯／指示者／受指示執行者／無所得共犯／單獨 | |
| accomplice_official_status | actor-case | 【核】 | 均為公務員／含非公務員／NA | |
| actor_act_text | actor-case | 【輔】 | 文字 | |
| motive_text | actor-case | 【輔】 | 文字 | 限法院認定者 |

---

## 7. F 組：持續原因與控制機制（輔助質性）

- 犯罪期間、反覆犯行、實際權限、反覆接觸、掩飾等**可觀察事實**，已列在 D、E 組，屬核心變項。
- 下列**解釋性資訊**不入主要頻率統計，不得作成比例，也不得因犯罪期間長而推論監督不足：

| 變項 | 標記 | 規則 |
|---|---|---|
| continuation_reason_text | 【輔】 | 只記法院明文對犯行得以持續的說明 |
| H 組 6 面向 × formal／actual／content | 【輔】 | 同 v2.2 的硬性規定 |
| control_circumvented | 【核】（行為描述） | 選項：結帳／對帳、收據聯單、清點盤點、覆核簽核、計量、交接、帳戶印鑑、NR。記錄判決明載本人以何種行為使何項控制不生作用。可作描述次數，但不得反推該控制在其他案件不存在 |

---

## 8. G 組：發覺、調查、自首（actor-case 層級；事件差異記 `g_event_note`）

| 變項 | 允許值 | 定義 |
|---|---|---|
| G1 `first_anomaly` | 交易相對人反應（廠商、民眾、買家）／被害人（同單位成員）／業務交接或代理人／例行結帳對帳清點／巡查或查核〔R29〕／付款端不敷／主管覆核／同仁／監視錄影／系統或帳戶異常／外部檢舉／另案／NR | **首次異常察覺：** 有人察覺短少或異常，但尚未確認是犯罪 |
| G1b `first_anomaly_by` | 主管／同仁／會計主計／政風／外部人／系統／NR | |
| G2a `internal_confirmation` | 主管／政風／會計主計／受託機構內部／NONE／NR | **機關內部確認**本人所為。〔R10〕可複選，依判決所載時序排列；第一個確認者列第一 |
| G2b `investigative_awareness` | 偵查機關於自首前已知悉／自首時始知悉／NR | 以法院對自首要件的論斷為準 |
| G3 `investigation_initiator` | 機關內部調查（主管、內部覆核）〔R9〕／機關政風／廉政署／調查局／警察／憲兵或軍事行政調查／檢察官／NR | 第一個啟動刑事或行政調查的單位。〔R9〕本人向檢察官自首而此前無任何調查者 → 檢察官（`__ev`＝D）；機關主管先行查核詢問 → 機關內部調查 |
| G3b `referral_agency` | 同上 | 「案經○○移送」只記在這一欄，不得當作 G1 |
| G4 `self_report` | NONE／刑§62 自首（獲認定）／貪§8Ⅰ自首（獲認定）／投案但法院認已發覺／向主管或政風坦承（非刑§62）／偵審自白（貪§8Ⅱ）／僅自白／NR | 可複選；照法院論斷 |
| G_text | 文字 | 依時序描述 G1 → G4 |
| post_discovery_behavior | 【輔】文字 | 切分點之後的其他行為 |

**規則：** 「自首」不得推定 G1、G2 為未發生；判決未載者填 NR。

---

## 9. 犯罪機會類型（【衍】由 `opportunity_type_rules.py` 產生）

**編碼者不填類型**，只填基礎變項。程式依下列順序判定**每個事件**：

| 順序 | 條件 | 輸出 |
|---|---|---|
| 0 | event_target_statute 不在封閉清單；或〔F5〕event_access_check、holding_relation、offense_node、兩個 `__ev`、method_type 任一為空白或非法代碼 | **NONTARGET／INVALID**（拒絕產生類型，保留原列與原因） |
| 1 | event_access_check＝不符 | `EXCLUDED-ACCESS`（提報研究者） |
| 2 | event_access_check＝不明 | `UNDETERMINED-ACCESS` |
| 3 | holding_relation＝H4 | holding__ev ∈ {E, D} → `SPECIAL-H4`（特殊持有取得，**與資料不足分開**）；〔F4〕H4 證據為 N 或 U → `UNDETERMINED-DATA` |
| 4 | holding_relation＝H9，或 holding__ev ∈ {N, U}，或 offense_node 為 NR／UD／UNREAD／SRCMISS，或 node__ev ∈ {N, U} | `UNDETERMINED-DATA`（核心證據不明，不衍生確定類型） |
| 5 | holding_relation＝H2 | `O5` 職務衍生接近 |
| 6 | node＝收取至入帳 | `O1` 收取—入帳前截留 |
| 7 | node ∈ {付款轉付, 核銷, 發放} | `O4` 轉付—核銷環節 |
| 8 | node ∈ {保管, 預借} | `O2` 持有保管中挪用 |
| 9 | node ∈ 實物流程 | `O3` 實物處理流程中取走 |
| 10 | 其他 | `UNDETERMINED-RULE`（規則未涵蓋，提報） |

補充輸出：
- 〔F5〕H3 只是共犯關係旗標（`h3_flag`＝yes），**不改變基礎類型**，也不使相同基礎類型被判為 MULTI。
- actor-case 層級：
  - 〔F1〕只用 `main_analysis`＝yes（access＝符合）的事件；
  - 所有事件類型相同 → 該類型；
  - 不同 → `MULTI`，並列出各類型；
  - 含 UNDETERMINED-DATA、UNDETERMINED-RULE 或 SPECIAL-H4 者照實並列；
  - 沒有 `符合` 事件者 → `NO-ELIGIBLE-EVENT(...)`，提報研究者。
- 〔F5〕method_type 接受 JSON 陣列、字串陣列或分號分隔字串。
- 重疊旗標 `overlap_flag`：
  - 依 method 指向他類時記錄（例：node＝保管、method＝M4 → 候選 O4）；
  - 〔R5〕method 複選時，各 method 指向的他類都列出（以「|」分隔）；
  - 〔R4〕H4 且法院認定職務上持有 → `H1-court`；
  - 只供敏感度分析，**不改主類**。

類型定義、代表案例、反例、重疊案例與原五類對照，見 `opportunity_type_mapping_updated.csv`。

---

## 10. 預先確立的敏感度分析（正式編碼後執行；由程式計算）

**統一規則：**
- 每個比較都報告 actor-case 數、案件數、不重複自然人數。
- 只做描述比較，不做因果或犯罪率推論。

| # | 比較 | 定義 |
|---|---|---|
| S1 | 軍職 vs 非軍職 | agency_function＝國防軍事，或 personnel_status 為軍職 |
| S2 | 全部 vs 排除士兵 | soldier_flag＝yes 者排除 |
| S3 | 全部 vs 排除軍職 | 同 S1 |
| S4 | 新舊納入標準 | 依第一輪標準仍會納入者（sample_source＝A，及 C 中不依 D-01～D-08 者） vs 依新標準才納入者 |
| S5 | 九年 vs 十年期間 | in_round1_period |
| S6 | 原 42 筆 vs 新增 44 筆 | sample_source＝A vs B＋C |
| S7 | **新增來源分解** | 依 `inclusion_change_reason` 把新增 44 筆拆為三部分：<br>(a) 分類規則修訂（D-01～D-08 重判）<br>(b) 搜尋補強（期內新檢索）<br>(c) 期間擴張<br>交叉情形另列。**不得把全部新增案件歸因於期間延長**。〔F7〕另保留四個獨立旗標：`flag_extension_period`、`flag_rejudged_r1_excluded`、`flag_new_search`、`flag_rule_revision_dependent`，呈現多重條件共同影響納入；主因排序只是分類慣例，**不解讀為因果貢獻** |

依現有清冊（2026-12-18，`phase3_2/screening_v3.csv`）由程式分解（`s7_new44_decomposition.csv`），3.5 會再核驗。主因判定順序：事實來源判決日早於 2017-08-01 → 期間擴張；否則 B → 分類規則修訂；否則 C → 搜尋補強。另以「亦依分類規則修訂」標示同時依 D-01～D-08 才得納入者（軍職、士兵、D-07）：

| 主因 | B 第一輪排除後重判 | C 第二輪新檢索 | 合計 | 其中亦依分類規則修訂 |
|---|---|---|---|---|
| (a) 分類規則修訂（期間內） | 29 | 0 | 29 | — |
| (b) 搜尋補強（期間內） | 0 | 4 | 4 | 4 |
| (c) 期間擴張（2016-08～2017-07） | 2 | 9 | 11 | 7 |
| 合計 | 31 | 13 | 44 | |

讀法：新增 44 筆中，僅 11 筆（25%）可歸因於期間延長；29 筆為分類規則修訂；期間內新檢索 4 筆亦全部依新分類規則才符合。依第一輪分類規則且在第一輪期間內、純因搜尋補強而新增者為 0。


---

## 11. 證據長表與完整性

- 證據長表欄位：`actor_id`、`offense_event_id`、`variable`、`value`、`ev`、`quote`（≤60 字，不含人名）、`location`、`judgment_id`。
- 完整性等級 `full_text_verification_status`：complete／relevant_sections_complete／partial。正式編碼須達前兩級。
- `sections_note` 須逐一寫明 UNREAD、SRCMISS 的範圍。

---

## 12. v2.2 → v3.0 對照

摘要如下；完整對照見 `codebook_changelog_final.md` 與 `phase3_4r/codebook_revision_evidence.csv`。

| v2.2 | v3.0 |
|---|---|
| process_position | duty_position ＋ offense_node（＋ node_detail） |
| actual_control_over_property | court_holding_finding ＋ actual_authority ＋ holding_relation |
| number_of_acts | act_count_stated（＋act_unit）＋ offense_days ＋ legal_count_target_established／_final ＋ legal_count_all ＋ count_rule |
| repeated_offense | repeated_target_acts ＋ repeated_use_within_event |
| amount_or_value、proceeds_amount | event_property_value ＋ actor_proceeds_target／_nontarget ＋ joint_offense_total ＋ case_total_amount |
| discovery_method | G1、G2a、G2b、G3、G3b、G4 |
| continuation_condition | continuation_reason_text（輔）；可觀察事實移入 D、E |
| （原五類，論文本文） | opportunity_type【衍】 |

---

## 附錄 A：廉政署涉案類別（27 類，113 年版名稱）

工商監督管理、金融保險、稅務、關務、電信監理、公路監理、運輸觀光氣象、司法、法務、警政、消防、營建、民戶役地政、移民與海岸巡防、環保、衛生醫療、社會福利、教育、農林漁牧、河川及砂石管理、軍方事務、外交事務、國家安全情報、國有財產管理、國營事業、行政事務、其他。

## 附錄 B：事件表與主表欄位分層

| 事件表 | 主表（actor-case） |
|---|---|
| offense_event_id, event_target_statute, absorbed_by〔R1〕, event_fact_ref, event_access_check, property_type, property_owner, judgment_property_characterization, event_property_value, event_amount_basis, event_amount_note〔R17〕, single_amount_min/max, court_holding_finding, actual_authority, holding_relation（含 __ev）, duty_position, offense_node（含 __ev）, node_detail, method_type, concealment_type, concealment_by, act_count_stated, act_unit〔R13〕, offense_days, event_period_start/end〔F1〕, repeated_use_within_event, 【衍】opportunity_type_event, h3_flag, overlap_flag, main_analysis, exclusion_reason | codebook_version〔F〕；其餘各欄（A、B、G 組，含 aac_category_candidates〔F2〕、sole_defendant_in_judgment〔F6〕、 legal_count_target_established／_final、count_rule_parts、indicted_target_facts_dropped〔R1、R3、R18〕；actor_proceeds_target／_nontarget〔R2〕、joint_*、case_total_amount、restitution；crime_period、repeated_target_acts、repeated_access、accomplice_*），以及【衍】opportunity_type_actor、elig_property_value_sum、elig_act_count_sum、elig_offense_days_sum、elig_period_start/end〔F1〕 |
