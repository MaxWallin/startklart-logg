# Session 489b — (omkorning av 489, AVBRUTEN utloggad 07:13Z) Data: skrivskript + slutlig dry-run for skorstenarnas DoP (Premodul, Schiedel, NVI) och PDF:erna till R2. INGEN skrivning till Neon eller R2 i denna session (det gor 490 med Max godkannande). Ingen deploy.

Max beslut 2026-11-11 (chatten, klickfragor): B-487 Godkanns (DoP-listan till Neon + PDF:er till R2), NVI 3000 T450 + Combi laggs in i samma omgang Godkanns, Schiedel PERMETER SMOOTH AIR 120-200 (ingen DoP) satts till status 'utkast'.
Underlag: output/dop/dryrun_487.csv/.md, output/dop/premodul/, output/dop/schiedel/ (manifest.csv med sha256), output/dop/nvi/ (nvi_dop_file_119.pdf = NVI 3000 T450, nvi_dop_file_117.pdf = NVI 3000 T450 Combi, resultat.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under XH, XI, XJ, exakt de och inga andra.

## Regler
- Som output/spec/392_deploy_data_contura37.md ## Regler och 485 ## Regler (las dem), men INGEN skrivning: mot Neon bara SELECT, mot R2 bara list/head. Inga befintliga tester andras. Ingen UI-andring. data/regler, docs/regler, data/byggr, .claude/ rors inte.
- Kalla for varje varde = DoP-PDF:en sjalv (fil + sida). NVI: innerdiameter 125 mm star bara i norskt RISE-dokument -> far INTE anvandas; tas bara med om den star i DoP:en. Inget ur minnet, ingen gissning.
- Tillatna testandringar: inga befintliga; ny fil tests/test_skriv_dop_489.py.

## XH — baslinje
Krav output/ko/488/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). SELECT: alla rader i produkt med typ for skorsten (visa typvardet), varumarke Premodul/Schiedel/NVI: id | varumarke | modell | status | en_standard | kalla | specs-nycklar. Spara till output/korningar/489b/fore.json. Visa hur eldstadernas DoP-PDF:er ligger i R2 i dag (nyckelmonster, hur kalla/lank lagras i produkt) — grep i startklart/ och scripts/. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XI — NVI-utlasning och skrivskript
1. Las nvi_dop_file_119.pdf och _117.pdf (pdftotext): DoP-nr, datum, EN, hela produktbeteckningen, G, L, max langd, innerdiameter OM den star i DoP:en; textutdrag per PDF. Combi har samma DoP-nr som T450 enligt 486: lagras som det star + specs.flaggor 'samma_dop_nr_som_nvi3000_t450'.
2. Nytt skript scripts/skriv_dop_489.py (mall scripts/skriv_rokror_392.py): bygger andringslistan ur dryrun_487.csv + de 2 NVI-raderna + 6 Smooth AIR -> status 'utkast'. Atgarder: ny (INSERT, status 'verifierad', kalla = PDF-namn + sida, verifierad_av 'Claude session 489 / Max 2026-11-11'), uppdatera:en_standard (bara en_standard + specs-nycklar nedan), oforandrad (bara specs-nycklar), utkast (bara status). specs-nycklar: produktbeteckning (lista), g_avstand_mm_kod, l_kod, material_tolkning ('tolkning saknar kalla' dar det galler), max_skorstenslangd_m, kalla_produktbeteckning, dop_r2_nyckel. Ovriga specs-nycklar orords. utanfor_scope (flex, Isokern) rors inte.
3. R2: samma nyckelmonster som eldstadernas DoP; --dry-run listar fil | sha256 (ska stamma med manifest) | R2-nyckel | finns redan (head).
4. --dry-run standard (per rad: atgard | id | varumarke | modell | fore | efter); --apply kraver --bekrafta <antal> och exakt det antalet traffar, en transaktion, rowcount 1 per rad, R2-uppladdning fore Neon-skrivningen. Aterstallningsskript output/korningar/489b/aterstall.py (laser fore.json, bara --dry-run provas).
5. tests/test_skriv_dop_489.py med fejkade rader (ingen Neon/R2). Kor den + test_docs_storlek.
Nyckelord: produktbeteckning.

## XJ — dry-run, avslut
Kor scripts/skriv_dop_489.py --dry-run, spara till output/dop/dryrun_489.md/.csv. Forvantat: 3 oforandrade (specs), 5 uppdatera:en_standard, 7 nya Permeter 25, 2 nya NVI, 6 utkast = 23 rader + 2 utanfor (orords); avviker antalet: redovisa och STOPP. Skriv antalet som ska anges till --bekrafta. Commit (skript, test, dryrun_489, STATUS.md '## Session 489b (2026-11-11) — DoP-skrivskript och dry-run' overst, 'Senast uppdaterad: 2026-11-11 (session 489b)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 489b --bas <HEAD fran XH, alla 40 tecken> sist; rapporten aven till output/korningar/489b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
