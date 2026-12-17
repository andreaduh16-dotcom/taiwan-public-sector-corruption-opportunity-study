> 公開版說明：本文「來源」欄所引檔案多屬研究者私人工作區（含原始編碼、證據引文、搜尋暫存），未隨本 repository 公開；公開資料與其對應關係見 README 與 docs/PUBLIC_FILE_LIST.md。

# 方法章事實摘要：前測、探索性編碼、編碼書演變、正式編碼與 AI 輔助一致性檢查

> 性質：供本研究論文（研究所課程研究論文，非學位論文）方法章使用的整理稿，不是論文正文。各段末標註出處；檔案未載者寫「檔案未載」。
> 研究：基層公務體系人員職務接觸財物型貪瀆裁判之內容分析（貪污治罪條例§4Ⅰ①、§5Ⅰ①、§6Ⅰ③）。
> 本摘要不含被告姓名與裁判引文；僅描述性整理，不作因果推論。

## 1. 研究設計概覽

- 兩輪研究。第一輪：裁判期間 2017-08-01～2026-07-31，以事實來源判決的裁判日判斷，不看犯罪日、起訴日或確定日；搜尋於 2026 年 10 月進行。（來源：round1_public/METHODOLOGY.md；round1_public/docs/search_strategy.md）
- 第二輪：期間擴為 2016-08-01～2026-07-31（向前延伸一年），同樣以事實來源判決裁判日判斷。（來源：phase3_2/search_coverage_report.md）
- 資料庫：TaiLexi（司法院公開判決之第三方索引）。司法院裁判書系統可連線但被反爬蟲機制拒絕，無法做交叉搜尋，列為限制。（來源：phase3_2/search_coverage_report.md）
- 分析單位：actor-case 為主要編碼單位；案件（事實來源判決）、不重複自然人、裁判書為另外三種計數單位，統計須標明單位。（來源：phase3_4r/sample_expansion_report.md；phase3_4f/codebook_v3.0_final.md §1.1）
- 事實來源判決：同一犯行經多審級只算一件，選事實記載完整且未被撤銷者；各審級差異記於 `appellate_fact_difference`。（來源：round1_public/METHODOLOGY.md）
- 兩輪比較表：

| 項目 | 第一輪 | 第二輪（最終） |
|---|---|---|
| 期間 | 2017-08-01～2026-07-31 | 2016-08-01～2026-07-31 |
| 事實來源判決 | 39 件 | 73 件 |
| actor-case | 42 | 83 |
| 符合資格事件 | 檔案未載（事件層級為第二輪新增） | 89 |
| 編碼書 | v2.2 | v3.0-final（版本識別碼 v3.0-final-2026-12-18）＋修訂註記 a1、a2 |

（來源：round1_public/CHANGELOG.md；phase3_6/data_quality_report.md）

## 2. 前測

### 2.1 第一輪前測
- 以 5 件案件前測，調整變項定義（例：把法院對財物的定性與編碼者對財物來源的中性描述分成兩欄）。前測所用案件代號與逐案修訂：檔案未載。（來源：round1_public/METHODOLOGY.md；round1_public/docs/coding_quality_control.md）
- 前測後以 codebook v2.2 對 42 個 actor-case（39 案）全數編碼。（來源：round1_public/docs/coding_quality_control.md）

### 2.2 第二輪確認性試編碼（Phase 3.4r，2026-12-17）
- 依 codebook v3.0 修訂草案（r1）試編碼 9 案、10 名被告（actor-case），由 2 個 AI 子代理執行；編碼時不參考第一輪編碼值。選案涵蓋不同罪名、機會類型與邊界案例（含軍職、受託機構、多被告、同一人跨案）。（來源：phase3_4r/confirmation_pilot_report.md）
- 性質：單次編碼，用來檢查編碼書，不是編碼者間一致性檢查；結果不構成正式資料，正式編碼依定稿版重做。（來源：phase3_4r/confirmation_pilot_report.md）
- 試編碼提出 89 則問題：判準不明 24、歧義 23、選項不足 17、資訊未記載 14、規則衝突 11。其中「資訊未記載」14 則屬裁判本身限制，非編碼書問題。（來源：phase3_4r/confirmation_pilot_report.md）
- 主要修訂（寫入 r2 第 13 節）：
  - 非目標罪事件不得開為事件列（目標罪封閉清單）；
  - 縮限 H4 並訂持有關係判定順序；
  - offense_node 先依款項來源判定、合併為「收取至入帳」；
  - 行為次數、日數、罪數只計取得行為，罪數只計目標罪；
  - 發覺時點拆 G2a（機關內部確認）與 G2b（偵查機關知悉）；
  - 新增 concealment_by；
  - 補官方比照欄位附 27 類清單與比照規則。
  （來源：phase3_4r/confirmation_pilot_report.md；phase3_4r/codebook_revision_evidence.csv）
- 試編碼 10 列的類型與探索階段暫定類型比較：r1 規則 7/10 相同，r2 規則重判後 10/10 相同；報告明言此不是一致性指標，因兩者出自同一研究助理、不獨立。（來源：phase3_4r/confirmation_pilot_report.md）

### 2.3 第二輪最終複驗（Phase 3.4f，2026-12-17）
- 依編碼書 fc-1 由兩名獨立 AI 編碼者（A、B）重新編碼 7 個 actor-case（K07、K11、K44、K122a、C01、K68、K106），共 8 個目標罪事件（A、B 各 8 事件）。獨立性規則：只可讀編碼書、複驗佇列、第一輪 METHODOLOGY 與判決全文，不得讀其他檔案，不填機會類型。（來源：phase3_4f/final_repilot_report.md；phase3_4f/brief_repilot.md）
- 結果：程式衍生之事件類型 A、B 完全相同；核心事件變項 13 欄 × 8 事件 = 104 格中 98 格相同（94%）；非目標罪進入事件表 0 筆。差異共 218 格（格式或欄位遺漏 163、實質且規則可解 42、細項文字 11、計數或金額 2）。（來源：phase3_4f/final_repilot_report.md）
- 差異處理：提出規則修訂 R1–R30（R25 未使用）寫入 fc-2；修訂後 42 格實質差異皆可由規則決定唯一值。（來源：phase3_4f/final_repilot_report.md）
- 性質聲明：非人類編碼者信度檢驗，一致率不得作為信度係數報告。（來源：phase3_4f/final_repilot_report.md；phase3_4f/acceptance_report_phase3_4f.md）
- 複驗中未讀範圍：C01 附表一、二及附表三中段；K106（A）約 73,600 字以後；K122a 附表四後段與附表五，皆為附表明細，總額、筆數、日數由判決本文載明。（來源：phase3_4f/final_repilot_report.md）

## 3. 搜尋與篩選

### 3.1 第一輪搜尋
- 以詞組為基礎，經第三方資料庫檢索；§4Ⅰ① 以「侵占公有財物」依年度分窗，另以「侵占公用財物」「竊取公有財物」等補查；§6Ⅰ③ 以「職務上持有 非公用私有」分四個時間窗；§5Ⅰ① 以多組擅提／截留公款詞組檢索，未找到符合判決。（來源：round1_public/docs/search_strategy.md）
- 第一輪公開文件曾以「查詢未達上限即視為完整」，第二輪修正為：單一詞組成立，多詞查詢不成立。（來源：phase3_2/search_coverage_report.md）

### 3.2 第二輪搜尋（Phase 3.2）
- 75 個不同查詢詞、678 次查詢（含年度、審級、裁判結果切窗）；命中 5,238 份文件，裁判日在期間內 4,660 份。（來源：phase3_2/search_coverage_report.md）
- 工具行為實測：單次最多回傳 50 筆；寬視窗另有 20 筆上限情形，回傳恰 20 或 50 一律視為可能未取盡；單一詞組近似精確比對，多詞查詢為抽樣性質；原詞查無時工具自動斷詞重查（登錄為 FALLBACK）。（來源：phase3_2/search_coverage_report.md；phase3_4r/research_design_decisions_updated.md）
- 查詢狀態：OK 197、SATURATED_SPLIT 93、DERIVED 72、GAP_SATURATED 190、FALLBACK 67、FAILED 38、ZERO 21。（來源：phase3_2/search_coverage_report.md）
- 與第一輪比對：第一輪 39 件事實來源判決全部在本輪 registry 找到。（來源：phase3_2/search_coverage_report.md）

### 3.3 篩選流程
| 階段 | 數量 | 單位 |
|---|---|---|
| registry 全部命中 | 5,238 | 裁判書 |
| 期間內 | 4,660 | 裁判書 |
| 摘要或標題含目標罪名樣態而進入初篩 | 614（413 有摘要、201 無摘要以全文開頭判讀） | 裁判書 |
| 初篩結果 | X 338、P1 71、P2 68、P4 123、U 14 | 裁判書 |
| 全文確認 | 新案 73 案群＋第一輪軍職 12 案群 | 案群 |
| screening_v3 納入 | 86 actor-case、74 份事實來源判決 | actor-case |

（來源：phase3_2/search_coverage_report.md）
- 86 列組成：第一輪納入 42＋第一輪排除經新規則改判納入 31＋第二輪新案 13；新增 44 列中 37 列為軍職（依 D-01、D-02、D-05）。（來源：phase3_2/search_coverage_report.md）
- 初篩由 AI 子代理讀摘要分類（P1＝非官等制且目標罪有罪者；P2＝軍職；其餘見 brief），全文確認由子代理依納入規則執行。（來源：phase3_2/brief_triage.md；phase3_2/brief_verify.md）

### 3.4 納入規則決定（研究者決定）
| 編號 | 內容 | 日期 |
|---|---|---|
| D-01 | 軍職層級依《後備軍人轉任公職考試比敘條例施行細則》§10：下士至中尉、一等士官長記為「相當委任」，再審是否主管；上尉以上以 RANK 排除；不得記為「具有委任官等」 | 2026-12-16 |
| D-02 | 士兵（二等兵至上等兵）納入主樣本，設 soldier_flag=yes | 2026-12-16 |
| D-03 | 警察僅在判決載明警階時判斷（警佐＝相當委任；警正以上 RANK）；未載者 CLASS_UNVERIFIABLE | 2026-12-16 |
| D-04 | 替代役男排除（OUT_OF_SCOPE_SUBSTITUTE_SERVICE） | 2026-12-16 |
| D-05 | 僅載「志願役士官」未載等級者視為基層納入，標 rank_grade_unstated=yes；僅載職稱而未載士官／士兵身分者維持 CLASS_UNVERIFIABLE | 2026-12-17 |
| D-06 | 清潔隊員維持第一輪標準：須個別機關官方人事或職工工作規則資料確認非官等制，否則 CLASS_UNVERIFIABLE | 2026-12-17 |
| D-07 | 林務局士級人員（技術士等）視為非官等制僱用人員，非主管即納入（第一輪 K70、K39 改納入；C28 因目標罪名僅§5Ⅰ②仍排除） | 2026-12-17 |
| D-08 | 主管認定：判決載有「綜理」「監督部屬」「率領」「指揮」等實際權責者為主管；僅有職稱未載權責者不視為主管 | 2026-12-17 |

（來源：phase3_4/research_design_decisions.md；phase3_4r/research_design_decisions_updated.md）
- 基層操作化（第一輪沿用）：須經判決認定為刑法公務員；非官等制人員非主管即納入；有官等者須確認委任或相當層級；薦任以上、選任公職、機關首長、校長排除；單純管理財物（出納、保管、收費）不算主管。（來源：round1_public/METHODOLOGY.md）
- 期間界線：事實來源判決早於 2016-08-01、僅最終台上判決在期間內者（V052、V053、V055、V058）依規則排除（DATE_FACT_SOURCE）。（來源：phase3_2/unresolved_cases_v3.md）

### 3.5 樣本數的演變
| 階段 | actor-case | 案件（事實來源判決） | 備註 |
|---|---|---|---|
| 第一輪 | 42 | 39 | 來源 A |
| screening_v3（Phase 3.2） | 86 | 74 | A 42、B 31、C 13；暫定罪名 §4Ⅰ① 61、§6Ⅰ③ 25、§5Ⅰ① 0 |
| 正式編碼納入後（Phase 3.5） | 83（待決 3） | 檔案未載（逐項見下） | 新增 44 筆中四項全部符合 39 |
| 最終主樣本（Phase 3.6） | 83 | 73 | 符合資格事件 89 |

（來源：phase3_4r/sample_expansion_report.md；phase3_5/formal_coding_report.md；phase3_6/data_quality_report.md）
- 由 86 列到 83 列的三項調整，研究者核定並由程式重算驗證（73／83／89 均 PASS）：
  - V013：與 V057 為同一事實來源判決、同一被告的重複列，保留 V057；
  - K78a：唯一事件職務接近＝不明，排除於主樣本，另作敏感度組；
  - V045：法院明載無相關勤務（職務接近不符），排除。
  （來源：phase3_5/formal_coding_report.md；phase3_6/data_quality_report.md）
- V041a、V041b 另有一個職務接近不明事件，但另有符合事件，維持納入，不明事件不計入主要統計。（來源：phase3_5/formal_coding_report.md）
- 報告明言：沒有為湊足樣本數而強制納入案件。（來源：phase3_5/formal_coding_report.md）
- 新增來源分解（最終主樣本，新增 41 筆）：分類規則修訂 28、搜尋補強 3、期間擴張 10（修訂前清冊階段為 44 筆：29／4／11）；主因判定順序為期間→B→C，不解讀為因果貢獻。（來源：phase3_6/data_quality_report.md；phase3_4f/codebook_v3.0_final.md §10）
- 不重複自然人：K46、K68 無法排除為同一人；研究者決定不強行合併，正文表不列自然人數，識別問題於研究限制說明（見第 8 節），主要分析採 actor-case。自然人數只作識別限制說明，不宣稱已完整查證（研究者 Phase 3.6.1 決定一.2）。（來源：phase3_6/data_quality_report.md）

## 4. 探索性編碼（Phase 3.3）

- 做法：以 codebook v2.2 對重讀的裁判做開放式（探索性）編碼，非正式編碼。AI 子代理（E1–E4 四個佇列）依 brief 輸出每案的職務位置、犯罪節點、財物來源、持有關係、手法、發現與調查、控制措施等開放描述；規則為只記明載內容、推論標 [推論]、引文每段 ≤60 字、不得輸出姓名。（來源：phase3_3/brief_explore.md）
- 樣本：第一輪 39 件全數重讀；新增案件依三層分層抽樣，隨機種子 20261217：非官等制／文職 7 件全取、士官 20 件抽 6、士兵 8 件抽 3。合計 55 件、59 個 actor 列；其中 18 列為部分閱讀（主要是長附表未逐列讀）。（來源：phase3_4/research_design_decisions.md；phase3_3/codebook_evaluation_v2.2.md）
- 資料處理問題：子代理輸出的引文曾出現被告姓名，以程式對照被告名單遮蔽，名單外人名無法保證清除，故 exploratory_coding.csv 不得公開。（來源：phase3_4/research_design_decisions.md）
- 性質聲明：代理人回報的「難以編碼」以變項名粗計，只用來決定檢討順序，不是正式統計；探索判斷由 AI 輔助產出，研究者尚未覆核。（來源：phase3_3/codebook_evaluation_v2.2.md）
- 促成編碼書修訂的主要發現（描述性，非頻率統計）：
  1. `process_position` 同時承載職務分工與犯罪實行節點（14 次回報分類不合）→ 拆為 duty_position 與 offense_node。
  2. `actual_control_over_property` 鑑別力低（第一輪 40/42 為「是」）；探索 59 列中合法持有 48、職務衍生接近 5、實際控制但無持有權限 4、非持有人共犯 2 → 改為 holding_relation。
  3. 行為次數有三種口徑並存（筆數、日數、論罪罪數）→ 拆為三變項。
  4. 目標罪名單選、非目標罪不入機會編碼，使混合罪名案件機會被截斷 → 增設 co_offense 欄位與事件表。
  5. `discovery_method` 把首次發現、調查啟動、自首混為一欄（第一輪 15 列直接編「自首」；探索觀察約 20 列未記載首次發現經過）→ 拆為四個發覺變項。
  6. H 組控制機制大量未記載（32 次回報難編碼）→ 維持質性輔助；新增 control_circumvented（被規避的控制，行為面描述）。
  7. 自由文字欄（掩飾手法、首次發現線索等）可結構化。
  8. 原稿既有「五類犯罪機會」在 v2.2 公開文件中未見明文定義，請研究者提供定義。
  （來源：phase3_3/codebook_evaluation_v2.2.md；phase3_3/emerging_categories.md）
- 相反案例／無法歸類案例（A 組：與「職務上持有」前提相反；B 組：犯罪重心不在目標罪名）仍符合納入標準，不改變樣本，只用於說明分類邊界。（來源：phase3_3/negative_cases.md）
- 探索階段曾列出候選五類架構（收取後入庫前截留／保管或預借中挪用／處理流程中取走實物／轉付或核銷環節／無持有權限之職務衍生接近），註明尚未以全樣本檢驗、不得為交叉分析結果調整。（來源：phase3_3/codebook_evaluation_v2.2.md）

## 5. 編碼書演變

| 版本 | 日期 | 主要變更 | 依據 |
|---|---|---|---|
| v2.2 | 第一輪 | 第一輪正式樣本 42 筆使用 | round1_public/docs/coding_quality_control.md |
| v3.0-draft | 2026-12-17 | 22 項變更：新增 person_id、sample_source、agency_tier 等；property_type 擴充；amount 拆分；process_position 拆為 duty_position／offense_node；actual_control 改 holding_relation；number_of_acts 拆三變項；discovery_method 拆四變項；H 組維持輔助；新增 opportunity_type 衍生變項（待決）；continuation_condition 降為輔助（待決） | phase3_4/codebook_changelog_v2.2_to_v3.0.md |
| v3.0-draft-revised（r1＋r2） | 2026-12-17（提交 03:03 UTC） | 依研究者 P-01～P-07 修訂：不維持原五類而改以基礎變項（holding_relation、duty_position、offense_node、method_type）依規則衍生類型（O1–O5，另有 MULTI、UNCL 等）；核可 actor-case 為單位並新增 offense_event 子表；新增 person_id；刪除性別；P-05 有條件核可；軍事機關分層設欄；核可全量重新編碼。r2 增列第 13 節（試編碼後修訂）。審查後新增 4 項（共 26 項變更） | phase3_4r/research_design_decisions_updated.md；phase3_4r/codebook_revision_evidence.csv |
| v3.0-fc-1 | 2026-12-17（提交 03:25 UTC，與 fc-2 同批） | 依最終修訂指令二.1–二.10：併入 r2 第 13 節；類型表與程式同步；持有關係分三欄（court_holding_finding／actual_authority／holding_relation）；H4 改 SPECIAL-H4；反覆犯行拆兩欄；事件層級 event_access_check；金額五種口徑；統一特殊值 NONE／NR／NA／UD／UNREAD／SRCMISS；類型由程式衍生；預先確立敏感度分析 S1–S7 | phase3_4f/codebook_changelog_final.md |
| v3.0-fc-2 | 2026-12-17（提交 03:25 UTC） | 依複驗規則 R1–R30：罪數分 legal_count_target_established／final；所得分 target／nontarget；新增 absorbed_by、act_unit、indicted_target_facts_dropped、event_amount_note、count_rule_parts；增選項；method_type 等改可複選 | phase3_4f/codebook_changelog_final.md；phase3_4f/final_repilot_report.md |
| v3.0-final | 2026-12-17（提交 04:23 UTC） | 依研究者最終核定 F1–F8：不明／不符事件保留於事件表但不入主要統計；27 類比照無依據填 UD；成立數須有法院依據；H4 須 E 或 D 證據；程式驗證阻擋規則（validate_coding.py）；撤回「單一被告即單獨」與「依人事身分推定公務員類別」；S7 順序核可 | phase3_4f/codebook_changelog_final.md |
| v3.0-final 註記 a1 | 2026-12-17（檔案所載日期） | Phase 3.6 統計前修正：accomplice_role 補列 NR／UD／NA；count_rule 分 count_rule_all 與 count_rule_target；新增 equivalent_level_final、event_group_id；數值欄加 *_num／*_status | phase3_4f/codebook_changelog_final.md |

- 日期說明：版本識別碼中的「2026-12-18」是編定時寫入的字串；依私人 repository 提交紀錄，Phase 3.4 各版與 v3.0-final 實際提交於 2026-12-17（UTC）。識別碼為維持與已編碼資料一致而不更改。表中日期依提交紀錄。（來源：私人 repository git log；phase3_4f/codebook_changelog_final.md 修訂註記 a2）
- 分析規則附錄：修訂註記 a2（`phase3_4f/codebook_v3.0_final_analysis_appendix_a2.md`）規定 Phase 3.6.1 的統計分析規則，不改編碼定義。
- 所有歷史版本保留、未覆蓋。衍生程式 rules_version：v3.0-fc-2026-12-18（初版）→ -18b → -18c → v3.0-final-2026-12-18。（來源：phase3_4f/codebook_changelog_final.md）
- 犯罪機會類型的定義（程式判定順序）：先判事件 access 與持有證據，再依 holding_relation 與 offense_node 衍生——H2→O5；收取至入帳→O1；付款轉付／核銷／發放→O4；保管／預借→O2；實物流程→O3。H3 僅為旗標，不改類型。（來源：phase3_4f/codebook_v3.0_final.md §9）
- 原五類（收款—解繳 13、既存財物持有—保管 13、預借—領用 4、清運—整理 6、職務衍生特殊接近 3，合計 39 案）出自原稿第四章；研究者指出原分類可能混用業務流程與財物接近關係。逐案歸類為依第一輪資料推定，標 original_5type_inferred，待研究者核對。（來源：phase3_4r/research_design_decisions_updated.md）

## 6. 正式編碼程序（Phase 3.5）

- 日期與版本：2026-12-17（依提交紀錄）；codebook v3.0-final-2026-12-18；衍生程式 opportunity_type_rules.py（v3.0-final-2026-12-18）。（來源：phase3_5/formal_coding_report.md）
- 全部重新編碼：86 個 actor-case、74 件事實來源判決分 8 批（B1–B8）完成；原 42 筆依判決原文重新編碼，編碼者未取得第一輪結果；第一輪結果不得沿用。（來源：phase3_5/formal_coding_report.md；phase3_5/brief_formal.md）
- 編碼者限制：只可讀編碼書、該批佇列、第一輪 METHODOLOGY 與判決全文；不得讀其他批次輸出或先前探索檔；不填機會類型。全文以 TaiLexi get_full_text 分段讀取。（來源：phase3_5/brief_formal.md）
- 產出四種檔案：事件表、actor 表、證據長表、議題表；每個 E 或 D 值附證據引文（≤60 字）與位置。（來源：phase3_5/brief_formal.md）
- 目標罪事件 95 列：§4Ⅰ① 67、§6Ⅰ③ 28、§5Ⅰ① 0；其中 2 列為被想像競合吸收的目標罪（absorbed_by）。（來源：phase3_5/formal_coding_report.md）
- 全文閱讀狀態：complete 69 筆；relevant_sections_complete 17 筆；partial 0 筆。UNREAD（本研究未讀，如 N04、N09、K16b、K05、K122 的長附表）與 SRCMISS（資料源缺附表，如 K104、N06、C04、C01 附表一二）分開標記。（來源：phase3_5/formal_coding_report.md）
- 特殊值（六種，不得互換、統計時分開列出、不得併入實質類別）：

| 代碼 | 意義 |
|---|---|
| NONE | 裁判明載不存在 |
| NR | 相關段落已讀，裁判未記載 |
| NA | 邏輯上不適用 |
| UD | 裁判有記載但矛盾或不足以擇一 |
| UNREAD | 本研究未讀 |
| SRCMISS | 資料源缺漏 |

（來源：phase3_4f/codebook_v3.0_final.md §0.2）
- 證據等級：E 明確記載；D 可由裁判事實直接確認（須註明依據）；N 未記載（對應 NR、UNREAD、SRCMISS）；U 記載矛盾或不明（對應 UD）。（來源：phase3_4f/codebook_v3.0_final.md §0.3）
- 犯罪機會類型由程式依規則衍生，編碼者不填；程式附單元測試，同一輸入重跑輸出逐位元相同（複驗階段已驗證）。（來源：phase3_4f/codebook_v3.0_final.md §9；phase3_4f/acceptance_report_phase3_4f.md）
- 原始批次輸出不改；修正只寫入合併後正式表，13 項裁決修正逐項記錄原值、新值與依據（含 soldier_flag 兩列更正、行政層級更正、納入核驗等）。（來源：phase3_5/formal_coding_report.md）
- 新增 44 筆納入核驗（inclusion_verification，逐項核身分、罪名、裁判日、職務接近）：四項全符合 39、重複列 1（V013）、職務接近不明或不符且無其他符合事件 2（K78a、V045）、部分事件不明但另有符合事件而維持納入 2（V041a、V041b）。（來源：phase3_5/formal_coding_report.md）
- 編碼者提出 229 項議題（最多：indictment_statute 28、act_count_stated 15、offense_node 14），均於各列 notes 記錄處理；未出現無法編碼情形。（來源：phase3_5/formal_coding_report.md）
- 統計前資料處理（Phase 3.6）：數字格式正規化；NR／UD／NA／UNREAD／SRCMISS／約略值／非金錢一律不補零、數值欄空白並註記狀態；金額、次數、期間僅以符合資格事件計算；共同犯罪去重；犯罪日數僅在各事件精度到日且不重疊時加總；修正逐筆記錄 281 列，驗證 12 項全部 PASS。原始編碼表不覆寫，修正寫入新欄位。（來源：phase3_6/data_quality_report.md）

## 7. AI 輔助與一致性檢查

### 7.1 分工
- 研究問題、納入與排除規則、人事層級認定、爭議個案處理與最終樣本由研究者決定；裁判搜尋、初步篩選、編碼、證據整理與品質檢查有 AI 工具協助。（來源：round1_public/METHODOLOGY.md）
- 第二輪：編碼書草擬、試編碼、複驗、正式編碼與二次編碼皆由 AI 子代理執行；規則修訂與待決事項提報研究者核定（D、P、Q、F 系列決定均記於 research_design_decisions 系列檔）。（來源：phase3_4r/confirmation_pilot_report.md；phase3_4f/final_repilot_report.md；phase3_5/formal_coding_report.md）
- 第一輪全程沒有人類第二編碼者的全面複核（已知限制 10）。（來源：round1_public/docs/known_limitations.md）

### 7.2 第一輪品質控制
- 證據引文抽查 104 筆：103 筆逐字吻合、1 筆輕微出入、0 筆找不到；引文足以支持所編值者 80、部分支持 23、不支持 1。（來源：round1_public/docs/coding_quality_control.md）
- H 組 72 格全量覆核：54 格降級（36 降為未記載、18 由明確記載降為可直接確認）、無升級；發現方式 42 列全量覆核，5 列修改；編碼後修正共 67 筆。（來源：round1_public/docs/coding_quality_control.md）
- 第一輪獨立第二編碼者盲編 3 個 actor：可比較類別判斷 45 格中 40 格一致，5 格不一致且全在 H 組；表中編碼者 A 值為覆核修正後最終值，故一致率偏高；3 個 actor 不構成正式信度估計。（來源：round1_public/docs/coding_quality_control.md）

### 7.3 第二輪二次編碼（Phase 3.5）
- 抽樣：正式編碼 86 列中選 20 個 actor-case（占正式編碼列 23.3%；20 筆全部屬最終主樣本，占主樣本 83 個 actor-case 的 24.1%；事件層級 21 個）。由兩個獨立 AI 子代理（S1、S2，非人類編碼者）各編 10 筆，互不知悉對方與主編碼結果；組成 A 11、B 6、C 3。刻意涵蓋長判決（K16b、K05、K106、K122a、K122c）、混合罪名（K68、K11、K05、V006）、分類邊界（K07、K38、N07、K89、K47b、N03、K53、V032）、士兵（C10、V010）、多手法（C01）。抽樣依上列類別涵蓋而選取（檔案未載隨機抽樣程序）。（來源：phase3_5/formal_coding_report.md）
- 比對規則：只正規化格式，原值保留；報告原始一致率，未計算 κ。（來源：phase3_5/formal_coding_report.md）
- 結果（n＝20 actor 層級；事件層級 n＝21）：

| 變項 | 一致 | 一致率 |
|---|---|---|
| actor 機會類型（程式衍生） | 19/20 | 95% |
| 事件機會類型 | 20/21 | 95.2% |
| 事件數 | 19/20 | 95% |
| 目標罪名（court_target_statute） | 20/20 | 100% |
| 事件 access、持有關係（holding_relation） | 21/21 | 100% |
| 罪數（成立數、論處數、全部） | 20/20 | 100% |
| 涉案財物價值（事件） | 21/21 | 100% |
| 行為次數（actor 層級 act 欄位） | 檔案未載（事件層級 act_count_stated 20/21，95.2%） | — |
| 犯罪節點（offense_node） | 19/21 | 90.5% |
| 手法（複選） | 18/21 | 85.7% |
| 犯罪日數（事件） | 17/21 | 81% |
| 財物形態（property_type） | 17/21 | 81% |
| agency_function | 15/20 | 75% |
| repeated_access | 15/20 | 75% |
| count_rule | 14/20 | 70% |
| offense_node__ev | 13/21 | 61.9% |

（來源：phase3_5/second_coding_summary.json；phase3_5/formal_coding_report.md）
- 唯一的類型分歧：C10 節點（主編碼「保管」、二次「付款轉付」），依節點表裁決為保管，維持 O2。報告歸納：決定類型的變項一致性高，分歧集中於輔助或描述性變項。（來源：phase3_5/formal_coding_report.md）
- 裁決方式：依編碼書規則決定唯一值，不另作裁量；規則澄清建議 R-1（建議 absorbed_by 不同才另開列，K122a 可併為 2 列；**未採行**：依研究者 Phase 3.6 指令二.7，K122a 保留原三個事實事件列 E1–E3，另設 event_group_id＝K122a-EG1；E1、E3 被想像競合吸收（absorbed_by＝貪§4Ⅰ⑤）仍為符合資格事件，成立罪數 3、論處罪數 1）、R-2（count_rule 以 count_rule_parts 為準）、R-3（accomplice_role 補列 NR／UD）。二次編碼者與主編碼之差異是否逐項由研究者覆核：檔案未載。（來源：phase3_5/formal_coding_report.md）

### 7.4 驗證程式阻擋規則（validate_coding.py）
- 阻擋性問題（該列不得進入正式分析資料，但原列與原因保留）：NONTARGET、INVALID_CODE、MISSING_FIELD、NOT_ARRAY、NAME_LEAK、UNKNOWN_ACTOR、EVIDENCE_MISSING。（來源：phase3_4f/validate_coding.py）
- 警示（保留並報告）：EV_NO_QUOTE_LOCATION、UNREAD_PRESENT、SRCMISS_PRESENT。（來源：phase3_4f/validate_coding.py）
- 結果：10 批（含二次編碼）阻擋性問題均為 0；警示 128 項，主要是含 UNREAD 或 SRCMISS 的提示；非目標罪進入事件表 0；程式拒絕（NONTARGET／INVALID）0。（來源：phase3_5/formal_coding_report.md）
- 類型衍生程式遇非目標罪事件、空白或非法代碼時拒絕產生類型。（來源：phase3_4f/codebook_v3.0_final.md §9）

### 7.5 這些檢核不構成信度估計的限制說明
- 第一輪：3 個 actor、45 個類別格，不構成正式信度估計，不能推論整體編碼可靠度。（來源：round1_public/docs/coding_quality_control.md）
- 第二輪複驗與二次編碼皆由 AI 子代理執行，是「AI 輔助編碼一致性檢查」，不是人類編碼者信度檢驗；百分比為原始一致率，未計 κ，不得作為信度係數報告。（來源：phase3_4f/final_repilot_report.md；phase3_5/formal_coding_report.md）
- 二次編碼樣本為 20 筆刻意選取（含邊界與長判決案例），不代表全體一致性分布。（來源：phase3_5/formal_coding_report.md）
- 試編碼與探索暫定類型的一致，出自同一研究助理，非獨立（見 2.2）。（來源：phase3_4r/confirmation_pilot_report.md）

## 8. 限制（方法面）

- 司法可見性：僅含進入刑事程序且有公開判決的案件；未被發現、未移送或無公開判決者不在資料內。（來源：round1_public/docs/known_limitations.md）
- 判決書不是內控調查報告；「未記載」不等於不存在，H 組各欄「未記載」不得用以計算「沒有稽核的案件比例」。（來源：round1_public/docs/known_limitations.md）
- 無未犯罪對照組，不能作因果推論。（來源：round1_public/docs/known_limitations.md）
- 搜尋涵蓋：以詞組為基礎經第三方資料庫，無法以司法院系統交叉驗證；多詞查詢為抽樣性質；190 次查詢屬 GAP_SATURATED（其中 159 次為多詞抽樣查詢）；不主張窮盡。（來源：phase3_2/search_coverage_report.md）
- 初篩依賴 AI 摘要品質；4,046 份期間內裁判書因摘要不含目標罪名樣態或無摘要且標題不含「貪污」未進入初篩，可能漏掉摘要未寫明法條者；201 份無摘要判決僅讀全文開頭與結尾；超長判決（10 萬字以上）只讀前段，警階、軍階可能在後段。第一輪軍職 11 列依第一輪全文紀錄重判，未重讀全文。（來源：phase3_2/search_coverage_report.md）
- §5Ⅰ① 在本搜尋策略及資料庫範圍內未取得符合判決（此句只描述本次搜尋，不表示實務無此類案件）。（來源：round1_public/docs/known_limitations.md；phase3_4r/sample_expansion_report.md）
- 特殊人事體系（警察、矯正、海巡、調查、醫事等）判決常未載官等，大量案件因資料不足而 CLASS_UNVERIFIABLE；樣本人事組成不代表所有基層犯罪者。第一輪有 84 個 actor 曾因此排除。（來源：round1_public/docs/known_limitations.md）
- 研究期間不同於第一輪（9 年 vs 10 年）；第二輪樣本新增大量軍職（士官 27、士兵 7，主樣本人事身分群），結果須分組或做敏感度分析（S1–S7）。（來源：phase3_2/search_coverage_report.md；phase3_6/data_quality_report.md；phase3_4f/codebook_v3.0_final.md §10）
- 部分判決附表未完整收入資料庫或本研究未逐列讀取（SRCMISS／UNREAD）；逐筆金額、日期、單筆極值在這些案件為缺漏，不補零。（來源：phase3_5/formal_coding_report.md；phase3_6/data_quality_report.md）
- 期間精度：主樣本 83 個 actor-case 依符合事件起訖日計算之期間精度為：
  - 日 54；
  - 月 21；
  - 約略 3；
  - 年 1；
  - 無法判定 4。

  月、年精度的期間跨距以該月或該年首日至末日計，是最大可能跨距；只保留精度至日者（X5）期間中位數為 17 日，全樣本為 60 日。actor 層級編碼欄 `period_precision` 的分布（日 57、月 14、約略 11、年 1）以全部事件為範圍，與只計符合事件的精度不同，不可混用。犯罪日數只在多事件起日與迄日精度都到日且不重疊時才加總。（來源：phase3_6_1/analysis_actor_table.csv；codebook 修訂註記 a2 E 節）
- 裁判確定狀態未逐案核實；審級鏈存在不等於判決確定。（來源：phase3_2/search_coverage_report.md；round1_public/docs/known_limitations.md）
- 17 列（20.5%）涉案類別 aac_category_cmp＝UD，屬研究者比照分類下無法歸類者，不得稱為官方分類；public_official_type＝UD 共 5 列，不推定。（來源：phase3_6/data_quality_report.md）
- AI 輔助的誤讀風險無法排除，且未經人類第二編碼者全面複核。（來源：round1_public/docs/known_limitations.md；phase3_4f/final_repilot_report.md）
- 跨案自然人識別：本研究以 actor-case 為分析單位，同一人若在不同案件各有犯行會各計一列。被告姓名多經遮蔽（○），遮名字串相同者依機關與職務判為不同人；K46 與 K68 未遮名同名、同一地方法院，但無其他識別資訊，無法確認是否同一人。因此不宣稱已完整查證自然人數，正文統計不使用自然人數。（來源：phase3_6/data_quality_report.md）
- 去識別化有限：公開資料保留法院、裁判字號與日期，使用者仍可辨識個案；探索性編碼檔與證據長表不得公開。（來源：round1_public/docs/known_limitations.md；phase3_4/research_design_decisions.md）

## 9. 檔案未載項目備忘
- 第一輪 5 件前測的案件代號與逐案修訂內容。
- Phase 3.5 階段的案件數：Phase 3.5 報告只列 actor-case；Phase 3.6 核定為 73 件事實來源判決（研究者 Phase 3.6.1 決定一.1 核定）。
- 二次編碼者與主編碼差異是否經研究者逐項覆核。
- 二次編碼「行為次數」actor 層級一致率（僅有事件層級 act_count_stated）。
- 第一輪符合資格事件數（第一輪無事件表）。
