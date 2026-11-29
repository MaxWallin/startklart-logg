# Session 456 — De 15 tester som foll i deploysviten 454 (produktion kor redan 444-455): utred, ratta verkliga fel, uppdatera tester som laser beteende Max har andrat. Dagtid pa main. Ingen deploy.

Underlag: output/korningar/454/rapport.md (SL: 15 failed, 3518 passed, 9 skipped) och svit-loggen under output/korningar/454/ eller output/svit/454*. Fallna:
- tests/test_kontrollplan_facit_406.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd, ::test_kontrollplan_eldstad_invandig_saknar_takskydd
- tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[sadeltak_nock|sadeltak_mitt|sadeltak_takfot|sadeltak_vagg|valmat_valmning|valmat_mittlinje|pulpettak_mitt|platt_mitt]
- tests/test_ag3_pulpettak_gavel.py::test_ag3_ost_vast_rektangel_fyra_horn, ::test_ag3_nord_sud_rektangel_fyra_horn
- tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
- tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart
- tests/test_rivning_fotosteg_230.py::test_browser_bilder_steg_natverkslast_oforandrat
Beslut av Max 2026-11-08 08:58 (1): last tester far uppdateras till det nya, bara dar en andring Max godkant (449-455) kraver det. Max veckograns ar nastan slut: effektivt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ST, SU, SV, exakt de och inga andra.

## Regler
Som 449 ## Regler (output/spec/449_skorsten_fasad_bransch_rivning_ko.md). data/regler rors inte. Nekas ett verktyg eller spärras en åtgärd av en hook: STOPP, ingen omvag. Ett test far andras BARA om ST visar att det laser beteende som en av Max godkanda andringar (449: hojdreglage 1,0, fasadlayout, branschstandard, rivningens area ur vald byggnad/tom; 450/451/455: kontrollplanens layout) medvetet andrat — och bara assert/indata som direkt beror av det. Allt annat ar ett verkligt fel som rattas i koden.

## ST — baslinje och klassning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, bd66412 eller senare). Kor de 6 testfilerna med lokal server, visa felmeddelandena. Kor dem aven pa 7df6f96 (fore 449) i en worktree eller git stash-fri checkout i /tmp (inte i arbetskatalogen) for att se vilken session som bröt varje test (git bisect run tillats mellan 7df6f96 och HEAD). Klassa varje fallet test: VERKLIGT FEL (koden gor fel) eller LASER GODKAND ANDRING (citera beslutet) eller INSTABILT (gron vid tre omkorningar i rad med lokal server — redovisa). Skriv BASLINJE.

## SU — rattning
Ratta varje VERKLIGT FEL i koden (t.ex. textoverlapp i fasadritningen efter 449:s nya layout: ingen textruta far overlappa en annan pa nagon takform/placering; takskyddsraden i kontrollplanen efter 450-455: raden ska finnas for utanpaliggande och saknas for invandig som fore; pulpettak-gavelns fyra horn). Uppdatera tester bara enligt Regler och redovisa fil:rad gammal -> ny med beslutet. Rivning: med vald byggnad ska flodet ge samma resultat som fore 449; utan byggnad ar tomt + krav (Max beslut) — testerna far ge area via vald byggnad eller faltet. Nyckelord: rattning.

## SV — tester, bilder, avslut
Kor de 6 filerna + test_kontrollplan_layout_450 + test_kalltext_451 + test_kolumnbredd_455 + test_fasadlayout_449 + test_lahall_vyer_449 + test_rivning_area_449 + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_456/: fasadritning for sadeltak_nock och pulpettak_mitt (de fall som overlappade), kontrollplan utanpaliggande (takskyddsraden). Oppna med Read och beskriv.
Commit med STATUS.md i SAMMA commit ('## Session 456 (2026-11-08) — Femton fallna tester efter deploy 454' overst, 'Senast uppdaterad: 2026-11-08 (session 456)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 456 --bas <HEAD fran ST, alla 40 tecken> sist; rapporten aven till output/korningar/456/rapport.md. Skriv ordet granska.
