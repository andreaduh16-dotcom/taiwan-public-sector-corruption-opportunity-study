# 資料字典（第二輪公開資料）

特殊值：`NR`＝判決未記載；`UD`＝有記載但無法判定；`NA`＝不適用；`UNREAD`＝未讀到；`SRCMISS`＝來源缺；`NONE`＝確定無（有效值）。空白＝缺漏或不適用（數值欄不以 0 代替）。複選欄為 JSON 陣列字串。

欄位類型：ID＝代號；CAT＝類別；MULTI＝複選；NUM＝數值；DATE＝日期；TEXT-GEN＝程式產生之說明文字；RAW＝判決所載原值字串。


## actor_case_public.csv（actor-case，84 列＝主樣本 83＋K78a）

| 欄位 | 類型 | 說明 | 不同值數 | 值域／範例 |
|---|---|---|---|---|
| `actor_id` | ID | actor-case 代號（研究內部代號，非個資）。字首來自不同編碼批次（C、K、N、V），不代表樣本來源或類型；樣本來源見 sample_source | 84 | C01～V057（字串排序） |
| `fact_source_judgment` | ID | 事實來源裁判識別碼（法院代碼,年度,字別,號,裁判日,序）。可連回司法院公開裁判書（見隱私審查 P-1） | 73 | CTDM,106,原訴,16,20180312,1～ULDM,110,軍訴,1,20220824,3（字串排序） |
| `fact_source_date` | DATE | 事實來源裁判日期 | 71 | 2016-08-10～2026-07-03（字串排序） |
| `sample_source` | CAT | 樣本來源：A 第一輪原樣本、B 第一輪排除經新規則改判納入、C 第二輪新案 | 3 | A、B、C |
| `in_round1_period` | CAT | 事實來源裁判日是否在第一輪期間（2017-08-01～2026-07-31）內 | 2 | yes、no |
| `analysis_include` | CAT | 是否納入主樣本（yes＝83 列；K78a＝no，僅供敏感度 D-K78a） | 2 | yes、no |
| `sample_status_final` | CAT | 最終樣本狀態 | 2 | 納入主樣本、排除主樣本：職務接近關係不明 |
| `exclusion_group` | CAT | 排除或敏感度分組代碼 | 2 | （空白）、sensitivity_access_unclear |
| `inclusion_change_reason` | CAT | 新增列之主因（分類規則修訂／搜尋補強／期間擴張／第一輪原樣本） | 4 | 第一輪原樣本、分類規則修訂、期間擴張、搜尋補強 |
| `flag_extension_period` | CAT | 旗標：屬延伸期間（2016-08～2017-07） | 2 | no、yes |
| `flag_rejudged_r1_excluded` | CAT | 旗標：第一輪排除後改判納入 | 2 | no、yes |
| `flag_new_search` | CAT | 旗標：第二輪新搜尋取得 | 2 | no、yes |
| `flag_rule_revision_dependent` | CAT | 旗標：依新分類規則（D-01～D-08）才納入（S4 分組依據） | 2 | no、yes |
| `military` | CAT | 是否軍職 | 2 | no、yes |
| `soldier_flag` | CAT | 是否士兵 | 2 | no、yes |
| `personnel_group` | CAT | 人事身分群（研究分類） | 6 | 軍職士官（相當委任）、非官等制（臨時人員、技工、工友等）、約聘僱、軍職士兵、委託公務員、文職委任 |
| `equivalent_level` | CAT | 原編碼之比照官等 | 16 | （空白）、非官等制、委任3、equivalent_level_uncertain / CLASS_UNVERIFIABLE、委任2、相當委任3-5（士官長未載等級）、unverifiable、委任1、委任3-5（士官長未載等級）、相當委任3、相當委任以下（士兵）、委任5… |
| `equivalent_level_final` | CAT | Phase 3.6 修正後比照官等 | 14 | 非官等制（無法比照）、約聘僱（非官等制）、相當委任3、相當委任3-5（士官長未載等級）、非官等制、相當委任2、相當委任1、相當委任以下（士兵；無官等可比照，D-02）、相當委任以下（士兵）、相當委任1–5（志願役士官未載階級，D-05）、委任5、相當委任… |
| `grade_aac_cmp` | CAT | 比照廉政署官等分類（研究者比照，非官方分類） | 4 | 無法比照、委任以下、約聘僱、委託公務員 |
| `public_official_type` | CAT | 刑法公務員類型（身分／授權／委託；UD＝判決未載） | 4 | 身分公務員、UD、委託公務員、授權公務員 |
| `acting_capacity` | CAT | 執行職務之身分（本職、臨時指派等） | 3 | 本職、臨時指派、職務代理 |
| `agency_admin_level` | CAT | 機關行政層級（類別，不含機關名稱） | 5 | 中央、直轄市、縣（市）、鄉（鎮、市）、受託民間機構 |
| `agency_cat_aac_cmp` | CAT | 比照廉政署服務機關類別 | 3 | 中央行政、地方行政、多元委託或無法比照 |
| `agency_function` | CAT | 機關功能／業務類型（研究分類） | 16 | 國防軍事、環保清潔、農林、一般行政、社政、其他、教育文化、交通運輸（非監理）、交通監理、原住民族事務、地政、民政戶政… |
| `aac_category_cmp` | CAT | 比照廉政署涉案類別（UD＝研究者比照下無法歸類，不得稱為官方分類） | 12 | 軍方事務、UD、環保、農林漁牧、社會福利、教育、工商監督管理、公路監理、民戶役地政、法務、行政事務、衛生醫療 |
| `aac_category_candidates` | DATE | 比照涉案類別候選（複選 JSON） | 22 | ["公路監理", "行政事務"]～[]（字串排序） |
| `court_target_statute` | MULTI | 法院認定成立之目標罪名（JSON 陣列） | 2 | ["貪§4Ⅰ①"]、["貪§6Ⅰ③"] |
| `conviction_status` | CAT | 有罪狀態（全部／部分有罪） | 3 | 有罪、部分有罪、有罪免刑 |
| `legal_count_target_established` | NUM | 目標罪成立罪數（主要罪數指標） | 16 | 1～9（字串排序） |
| `legal_count_target_final` | NUM | 目標罪最後論處罪數（想像競合吸收後） | 16 | 1～9（字串排序） |
| `legal_count_all` | NUM | 全部論罪罪數 | 18 | 1～9（字串排序） |
| `count_rule_all` | CAT | 全部論罪之罪數型態 | 5 | 混合、數罪併罰、單純一罪、接續犯一罪、想像競合從一重 |
| `count_rule_target` | CAT | 目標罪範圍之罪數型態 | 5 | 目標罪數罪併罰、目標罪一罪（罪數型態見全部論罪）、單純一罪、接續犯一罪、想像競合從一重 |
| `opportunity_type_actor` | CAT | actor 主類犯罪機會類型（O1–O5、SPECIAL-H4、MULTI-…） | 9 | O3、O1、O2、O4、O5、SPECIAL-H4、MULTI(O1／O4)、MULTI(O2／O4)、NO-ELIGIBLE-EVENT(UNDETERMINED-ACCESS) |
| `n_elig_events` | NUM | 符合資格事件數 | 4 | 0～3（字串排序） |
| `n_elig_event_groups` | NUM | 符合資格事件群組數（K122a 三事件為一群） | 3 | 0～2（字串排序） |
| `elig_value_sum_v2` | NUM | 符合事件財物價值加總（元；任一缺漏則空白） | 70 | 10000～9925（字串排序） |
| `elig_value_known_part` | NUM | 符合事件中已知金額部分之和（非完整值） | 70 | 10000～9925（字串排序） |
| `elig_value_status` | CAT | 財物價值完整性 | 2 | 完整、全缺 |
| `elig_act_unit` | CAT | 符合事件之行為計量單位（次／車次／筆／件；不同單位不合併） | 6 | 次、筆、件、NA、（空白）、車次 |
| `elig_acts_sum_v2` | NUM | 行為次數加總（僅單位一致時） | 27 | 1～81（字串排序） |
| `elig_acts_rule` | TEXT-GEN | 行為次數加總規則說明（程式產生） | 3 | 單位一致可加總～計量單位不一致或缺漏，不加總（NA）（字串排序） |
| `elig_acts_lb` | NUM | 行為次數下限 | 28 | 1～81（字串排序） |
| `has_ineligible_events` | CAT | actor 是否另有不符或不明事件（yes 者 actor 層級所得與罪數不入統計） | 2 | no、yes |
| `actor_level_scope` | TEXT-GEN | actor 層級數值範圍說明（程式產生） | 2 | 僅含符合事件～含未納入主分析之事件（無法分離，數值不入統計）（字串排序） |
| `elig_period_start_v2` | DATE | 符合事件期間起日（可能僅至月或年） | 72 | 2008-01-01～2024-07-26（字串排序） |
| `elig_period_end_v2` | DATE | 符合事件期間迄日 | 75 | 2010-12-31～2024-07-26（字串排序） |
| `elig_span_days_max` | NUM | 期間跨距日數（月、年精度取最大可能跨距） | 52 | 1～91（字串排序） |
| `elig_period_precision` | CAT | 期間精度（日／月／年／約略／UD） | 5 | 日、月、UD、約略、年 |
| `elig_offense_days_v2` | NUM | 犯罪日數（僅單一事件或全部起訖精度至日且不重疊時） | 18 | 1～80（字串排序） |
| `elig_offense_days_max` | NUM | 各事件犯罪日數最大值 | 18 | 1～80（字串排序） |
| `elig_offense_days_rule` | TEXT-GEN | 犯罪日數加總規則說明（程式產生） | 6 | 單一事件～無符合事件（字串排序） |
| `repeated_target_acts` | CAT | 原編碼之反覆行為 | 3 | yes、no、UD |
| `elig_repeated` | CAT | 符合事件層級反覆（次／車次 >1） | 4 | yes、no、UD、NA |
| `actor_proceeds_target` | RAW | 目標罪所得（原值字串） | 70 | 0～UD（字串排序） |
| `actor_proceeds_target_num` | NUM | 目標罪所得數值（元；非明確數字為空白） | 69 | 0～9925（字串排序） |
| `actor_proceeds_target_status` | CAT | 所得欄解析狀態 | 3 | 數值、NONE、UD |
| `joint_group_id` | ID | 共同犯罪群代碼（含裁判識別碼） | 18 | CTDM,109,訴,288,20201130,1-J1～TPHM,112,軍上訴,6,20240229,1-J1（字串排序） |
| `joint_component` | ID | 共同犯罪連通群代碼 | 17 | CTDM,109,訴,288,20201130,1-J1～TPHM,112,軍上訴,6,20240229,1-J1（字串排序） |
| `joint_n_members_in_sample` | NUM | 同群在樣本中之成員數 | 3 | 1～2（字串排序） |
| `joint_offense_total` | RAW | 判決所載共同犯罪總額（原值） | 17 | 10324～UD（字串排序） |
| `joint_offense_total_num` | NUM | 共同犯罪總額數值 | 15 | 10324～936103（字串排序） |
| `accomplice_structure` | MULTI | 共犯結構（複選） | 10 | ["NR"]、["機關內共犯（同級）", "機關外共犯"]、["機關內共犯（同級）"]、["機關外共犯"]、["機關內共犯（上下級）"]、["間接正犯（利用不知情者）"]、["機關內共犯（上下級）", "機關外共犯"]、["機關內共犯（同級）", "間接正犯（利用不知情者）"]、["機關外共犯", "間接正犯（利用不知情者）"]、["單獨"] |
| `sole_defendant_in_judgment` | CAT | 是否該裁判唯一被告 | 2 | yes、no |
| `accomplice_role` | CAT | 共犯角色（NR／UD／NA 為特殊值） | 9 | NR、單獨、持有人、UD、非持有共同正犯、NA、受指示執行者、指示者、無所得共犯 |
| `control_circumvented` | MULTI | 判決記載之被規避控制（複選；NR＝未記載） | 14 | ["NR"]、["收據聯單"]、["收據聯單", "覆核簽核"]、["清點盤點"]、["覆核簽核"]、["結帳／對帳", "收據聯單"]、["交接"]、["帳戶印鑑"]、["收據聯單", "結帳／對帳", "覆核簽核"]、["收據聯單", "結帳／對帳"]、["清點盤點", "交接"]、["結帳／對帳"]… |
| `G1_first_anomaly` | CAT | 首次異常察覺情境 | 11 | NR、例行結帳對帳清點、主管覆核、交易相對人反應（廠商、民眾、買家）、外部檢舉、巡查或查核、業務交接或代理人、被害人（同單位成員）、另案、同仁、付款端不敷 |
| `G1b_first_anomaly_by` | CAT | 首次察覺者 | 6 | NR、同仁、外部人、會計主計、主管、政風 |
| `G2a_internal_confirmation` | MULTI | 機關內部確認者（複選） | 6 | ["NR"]、["主管"]、["政風"]、["會計主計"]、["受託機構內部"]、["會計主計", "主管"] |
| `G2b_investigative_awareness` | CAT | 偵查機關知悉時點 | 3 | NR、自首時始知悉、偵查機關於自首前已知悉 |
| `G3_investigation_initiator` | CAT | 調查發動者（含機關內部調查） | 8 | NR、機關內部調查（主管、內部覆核）、廉政署、憲兵或軍事行政調查、調查局、警察、機關政風、檢察官 |
| `G3b_referral_agency` | CAT | 移送機關類別 | 5 | 廉政署、憲兵或軍事行政調查、NR、調查局、警察 |
| `G4_self_report` | MULTI | 自首、自白、坦承（複選） | 13 | ["偵審自白（貪§8Ⅱ）"]、["貪§8Ⅰ自首（獲認定）", "偵審自白（貪§8Ⅱ）"]、["貪§8Ⅰ自首（獲認定）"]、["NONE"]、["僅自白"]、["貪§8Ⅰ自首（獲認定）", "偵審自白（貪§8Ⅱ）", "向主管或政風坦承（非刑§62）"]、["貪§8Ⅰ自首（獲認定）", "刑§62 自首（獲認定）"]、["刑§62 自首（獲認定）", "貪§8Ⅰ自首（獲認定）", "偵審自白（貪§8Ⅱ）"]、["刑§62 自首（獲認定）", "貪§8Ⅰ自首（獲認定）"]、["刑§62 自首（獲認定）"]、["向主管或政風坦承（非刑§62）", "偵審自白（貪§8Ⅱ）"]、["投案但法院認已發覺", "偵審自白（貪§8Ⅱ）"]… |
| `restitution` | CAT | 繳回或返還狀況 | 7 | 全數繳回、NA、未繳回、扣押扣案、和解返還第三人、超額繳回、部分繳回 |
| `period_precision` | CAT | actor 層級原編碼期間精度（以全部事件為範圍） | 4 | 日、月、約略、年 |

## offense_event_public.csv（事件，93 列）

| 欄位 | 類型 | 說明 | 不同值數 | 值域／範例 |
|---|---|---|---|---|
| `offense_event_id` | ID | 事件代號（actor_id-E序號） | 93 | C01-E1～V057-E1（字串排序） |
| `event_group_id` | ID | 事件群組代號 | 91 | C01-E1～V057-E1（字串排序） |
| `actor_id` | ID | actor-case 代號（研究內部代號，非個資）。字首來自不同編碼批次（C、K、N、V），不代表樣本來源或類型；樣本來源見 sample_source | 84 | C01～V057（字串排序） |
| `event_target_statute` | CAT | 事件目標罪名 | 2 | 貪§4Ⅰ①、貪§6Ⅰ③ |
| `absorbed_by` | CAT | 想像競合從一重論處之他罪（R1；NA＝無） | 2 | NA、貪§4Ⅰ⑤ |
| `event_access_check` | CAT | 職務接近關係檢核（符合／不明／不符） | 2 | 符合、不明 |
| `main_analysis` | CAT | 是否為主分析符合事件 | 2 | yes、no |
| `exclusion_reason` | CAT | 事件不入主分析之原因 | 2 | （空白）、event_access_check=不明 |
| `opportunity_type_event` | CAT | 事件犯罪機會類型 | 7 | O3、O1、O2、O4、O5、UNDETERMINED-ACCESS、SPECIAL-H4 |
| `rule_step` | CAT | 類型判定規則步驟（opportunity_type_rules） | 7 | 9、6、8、7、5、2、3 |
| `h3_flag` | CAT | H3 旗標（僅標記，不改類型） | 2 | no、yes |
| `overlap_flag` | CAT | 類型重疊旗標 | 7 | （空白）、O1、O3、O2、O4、O5、H1-court |
| `property_type` | CAT | 財物性質 | 11 | 器材物料、現金、回收物或廢棄物、款項（形態未載）、預借或暫付款、匯票支票匯款、扣押沒入物、其他、有價證券或票券、違禁物、遺失或拾得物（含動物） |
| `property_owner` | CAT | 財物所屬 | 7 | 機關、所有人不明（法院定性非公用私有）、丟棄物（依法院定性）、機關代收之民眾款、第三人私有、廠商、UD |
| `holding_relation` | CAT | 持有關係（H1–H4） | 5 | H1、H2、H4、H3、H9 |
| `court_holding_finding` | CAT | 法院對持有之認定 | 5 | 職務上持有、法院未論、非其持有（法院明載）、管領、經手 |
| `actual_authority` | CAT | 實際權限 | 6 | 經手轉交、單獨保管或處分、共同保管、無、使用（領用）、NR |
| `offense_node` | CAT | 犯行所在流程節點 | 15 | 收取至入帳、保管、清運、付款轉付、計量、無相關職務、領用、整理分類、發放、預借、核銷、產製管理… |
| `method_type` | MULTI | 犯罪方法（研究分析用語，非法定構成要件；複選） | 14 | ["M3"]、["M1"]、["M1 截留"]、["M3 取走或轉賣實物"]、["M5"]、["M6"]、["M1", "M4"]、["M2"]、["M5 自他人持有處竊取"]、["M1 截留", "M4 以不實文書使款項歸己"]、["M2 挪用"]、["M4 以不實文書使款項歸己"]… |
| `method_codes` | MULTI | 方法代碼 M1–M?（複選） | 8 | ["M3"]、["M1"]、["M5"]、["M6"]、["M1", "M4"]、["M2"]、["M4"]、["M4", "M5"] |
| `concealment_type` | MULTI | 掩飾方式（複選） | 24 | ["NR"]、["不實登載帳冊清冊"]、["其他"]、["偽造簽名或印章", "不實核銷憑證"]、["利用不知情他人"]、["未開收據"]、["NONE"]、["不實登載帳冊清冊", "偽造簽名或印章"]、["不實登載帳冊清冊", "利用不知情他人"]、["不實登載帳冊清冊", "重製或變造收據文書", "其他"]、["作廢或註銷收據聯單", "不實登載帳冊清冊"]、["作廢或註銷收據聯單", "系統資料或狀態改動", "利用不知情他人"]… |
| `concealment_by` | MULTI | 掩飾行為人 | 5 | ["NR"]、["本人"]、["本人", "共犯"]、["NA"]、["共犯"] |
| `event_property_value` | RAW | 事件財物價值（原值字串） | 76 | 10000～NR（字串排序） |
| `event_property_value_num` | NUM | 事件財物價值數值（元） | 76 | 10000～9925（字串排序） |
| `event_property_value_status` | CAT | 價值欄解析狀態 | 2 | 數值、NR |
| `event_amount_basis` | CAT | 金額依據 | 5 | 判決認定、本研究加總、判決僅載所得、附表合計（判決載）、判決載估價方法 |
| `act_count_stated` | RAW | 判決所載行為次數（原值） | 30 | 1～原文（字串排序） |
| `act_count_stated_num` | NUM | 行為次數數值 | 27 | 1～81（字串排序） |
| `act_count_stated_status` | CAT | 次數欄解析狀態 | 5 | 數值、NR、文字、約略、SRCMISS |
| `act_count_stated_lb` | NUM | 次數下限（約略值） | 2 | 10～10（字串排序） |
| `act_unit` | CAT | 計量單位 | 5 | 次、筆、件、NA、車次 |
| `offense_days` | RAW | 犯罪日數（原值） | 20 | 1～UNREAD（字串排序） |
| `offense_days_num` | NUM | 犯罪日數數值 | 18 | 1～80（字串排序） |
| `offense_days_status` | CAT | 日數欄解析狀態 | 4 | 數值、NR、SRCMISS、UNREAD |
| `event_period_start` | DATE | 事件期間起日 | 81 | 2008～SRCMISS（字串排序） |
| `event_period_end` | DATE | 事件期間迄日 | 84 | 2010～SRCMISS（字串排序） |
| `repeated_use_within_event` | CAT | 事件內反覆 | 3 | yes、no、UD |

## official_statistics_aac_public.csv

廉政署年報起訴書分析附表整併檔（105–114 年）。欄位：basis、unit（公務員人次）、year（民國年）、table（statute×total、statute×grade、statute×agency、category 等）、row_key／row_label_raw（罪名或類別）、dim、col_key、value、source_id、src_table、pdf_page、note。空白值表示原表空白或「–」，不推估。

## search_log_round2.csv

第二輪搜尋紀錄（678 次查詢）：seq、qid、agent（搜尋子代理代號）、query、year_from／year_to、court、returned、new、dup、saturated、status、note（已刪除內部工具檔名）等。不含任何裁判清單。
