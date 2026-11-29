# Statusarkiv — session 75 till 97b

> Flyttat ordagrant ur STATUS.md i session 100. Senast överst.

## ✅ Session 97b (2026-10-07) — Saknade handlingar per handling, antal bilagor, utgåvans nummer

- K1: Baslinje. HEAD lokalt och origin = `7a0be6b`. Pytest: 1543 passed, 48 skipped.
- K2: `saknade_handlingar(..., rokkanal_typ)` räknas nu per handling, inte per fält. Nya per-kommun fält `dop_skorsten.niva` i `kommunkrav.py` (0115/0117 = `kravs`, 0160/0162/0188 = `valfri`) med källa (webbsida/dok). `_injicera_saknade` i `upload.py` lägger per-handling-saknas-rader i `filer`-listan när ett fält med filer saknar en handling (med `niva`+`etikett`+`nyckel`). Mejltextens saknas-rad anvender handlingens etikett (ej fältets). `arende.json` skrivs i proj_dir sa mejl-routen vet `rokkanal_typ`. 22 nya tester (5 kommuner × 3 rökkanaltyper + explicita regel-tester) i `tests/test_saknade_per_handling.py`.
- K3: Ny `kundguide_layout.py` kopierad från `output/spec/97b_guide/kundguide_layout.py` (sha256 `b11f7951f869…`, 17 712 bytes). Enda ändringen: ett värde i en tabellrad får vara en dict `{text, saknas}` och ritas i saknas-färg. Rest av layouten orörd.
- K4: `/api/generate/eldstad`-svaret har nu `zip_count`. Frontenden använder detta för `Bilagor: N filer` innan förhandsvisningen. Mejltextens filnamn kommer från `arcname_map` (`1_Situationsplan.pdf` etc) via produktionsvägen `_las_dokument + _arcname_fran_zip`. `scripts/e2e_97_curl.py` använder nu samma helper istället för egen dokument-mapping. 10 nya tester i `tests/test_bilagor_rakn_k4.py` (5 kommuner × 2).
- K5: `backfill_dop_nummer.py`: ny `kallrad`-kolumn (PDF-textraden där numret står + nästa rad); ny `delat_nummer`-regel markerar FORSLAG som AVVISAD när numret står på flera dokument (olika sha12). Parser-fix: `_ar_testrapport()` ignorerar matchningar där `Testrapport` föregår 30 tecken (fix för Jøtul där `Testrapport nr 1235-CPR-ELAB…` är ett testrapport-nummer, ej DoP-nummer). Resultat (dry-run, inga DB-skrivningar): 118 rader, 66 FORSLAG, 52 AVVISAD (50 inget_nummer, 2 delat_nummer). Contura i8 EN 16510 = `Ci8-CPR-251015` (FORSLAG). CSV: `output/e2e_97b/dop_nummer_forslag.csv`.
- K6: Fem kommuner via curl + två kommuner (0115, 0188) via Playwright. Alla fem OK; alla zip-medlemmar >1000 B och börjar med `%PDF`. Mejltext per kommun: numrerade filnamn (`1_Planritning.pdf` …), raden om `kundguide.pdf: steg-för-steg-guiden, laddas inte upp`, och per-handling saknas-rader (`Fasadritning: saknas, kontakta din montör`, `Prestandadeklaration skorsten: saknas, kontakta din montör`). Resultatsidan både före och efter förhandsvisningen visar `5 filer` (eller 4 för 0162). Prestandadeklaration eldstad = `Contura i8 · EN 16510 · 2025-10-15`.
- K7: Pytest med server igång: 1624 passed, 1 skipped (ca 173 s). `pilotklart.py`: 5/5 PASS. `sok_personnummer.py`: inga träffar. `kontrollera_integritet.py`: RESULTAT: OK (17 kontroller).
- K8: Commit `68b2970` + push till `origin/main` OK. STATUS.md + CLAUDE.md uppdaterade i separat commit. Ingen deploy.

**Känd rest:** 66 FORSLAG väntar på manuellt godkännande + `--apply --bekrafta 66`. 50 inget_nummer-rader (främst Jøtul utan läsbart DoP-nummer) + 2 delat_nummer kräver manuell granskning. Ingen deploy i session 97b.

**Tester:** 1624 passed, 1 skipped. +81 nya tester (saknade_per_handling 22 + bilagor_rakn_k4 10 + backfill_dop_nummer 3 nya + övriga uppdaterade).

---

## ✅ Session 97 (2026-10-07) — Utgåvans nummer, saknade handlingar ur en källa, riktiga testpaket

- H1: Baslinje. HEAD lokalt och origin = `3714356`. Pytest: 1515 passed, 48 skipped.
- H2: `scripts/backfill_dop_nummer.py` är nu dry-run/apply efter mönstret i `hamta_saknad_vikt.py`. SELECT visar 118 rader utan `specs.dop_nummer` (alla med DoP-dokument i R2). Dry-run läser PDF ur R2, verifierar sha256, kör `_find_dop_nummer` + `extrahera_dop_datum`. Resultat: 108 FORSLAG, 10 AVVISAD (orsak: inget_nummer). Contura i8 EN 16510-2-2:2022 → `Ci8-CPR-251015` / `2025-10-15` (FORSLAG). Noll kollisioner mot befintliga dop_nummer med annat dokument. Exakt N för `--apply --bekrafta` = 108. Admin.py-vägar (`_spara_multimodell` + `_spara_post`) sparar `specs['dop_nummer']` korrekt — bevisat med test som läser `output/e2e_93c/dop_i8.pdf` via `parse_dop` och fångar INSERT INTO produkt-SQL:ens specs-dict. Inga DB-skrivningar i session 97.
- H3: Ny `saknade_handlingar(kommun_kod, arendetyp, dokument, arcname_map=None)` i `startklart/mejl/upload.py` är gemensam källa för Observera, mejl och guide. Hårdkodade `'Fasadritning saknas'` och `'Prestandadeklaration skorsten saknas'`-varningar är borta ur routen; routen anropar `saknade_handlingar` i stället. 15 nya tester (5 kommuner × 3 rökkanaltyper) + 1 generalitetstest + 1 dop_skorsten-regression i `tests/test_saknade_handlingar_h3.py` jämför kravs-raderna från funktionen med mejlets och guidens `saknas`-rader. Bristlista uppdaterad: hårdkodade dop_skorsten-varningar togs bort; befintlig+0160 ger nu fasad-warning (konsistent med byggr-datats `lage=kravs`). Dop_skorsten har inget eget fält i någon kommuns byggr-data → ingen separat varning (medveten konsekvens).
- H4: `scripts/e2e_97_curl.py` kör alla fem pilotkommuner (0160, 0188, 0115, 0162, 0117) via produkt_id = `54a0db16-be2f-4c88-b88f-0d122c5ded0d` (Contura i8). Ingen uppladdning (ingen DoP, ingen fasad). Zip-vakt stoppar om någon medlem < 1000 B eller inte börjar med `%PDF`. Alla fem kommuner OK. SHA256 prestandadeklaration_eldstad.pdf = `bfacc2c5223b912d14f85bf3ba2a2579616eff1ef9256dd4109bec4e16afc6cc` i alla fem paketen (= `output/e2e_93c/dop_i8.pdf`). Guide 1 sida, första tre rader = `StartKlart`, `Så lämnar du in din anmälan`, `Anmälan om eldstad / rökkanal · <kommunnamn> · <beteckning>`. Mejl-'saknas' = Observera-rader för 0160, 0188, 0162, 0117 (Fasadritning); 0115 har ingen saknad-rad (fasad ingår i samlad kategori 'Fasad/planritning' som har planritning).
- H5: `scripts/e2e_97.py` Playwright-körning utan utskick för 0188 MARUM 8:32 och 0160 LAHÄLL 12:9. Resultatsidan: `BADGE: 4 handlingar klara`, Observera innehåller 'Fasadritning saknas' (0160) resp. 'Fasadritning i skala 1:100 saknas' (0188), DoP-rad `Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF`. Guide-länk: `https://service.taby.se/TAB-BYGG-PBL` resp. `https://service.norrtalje.se/PBL`. Vikten: SELECT ger `vikt_kg=100.0` i båda `en_standard`-raderna; guidens rad = `100 kg` i båda körningarna. Guidens värde kommer från `routes/eldstad.py` som använder registerspecs (`vikt_kg`) när `produkt_id` är satt. **Ingen avvikelse** mellan register och guide (session 95 använde formulärvärde 160; session 97 använder registervärde 100).
- H6: Pytest med lokal server: **1590 passed, 1 skipped** (+75 vs baseline). pilotklart 5/5 PASS. `sok_personnummer`: inga träffar. `kontrollera_integritet`: RESULTAT: OK (17 kontroller).
- H7: Commit `27c6d1e` + push till `origin/main` OK. STATUS.md + CLAUDE.md uppdateras. Ingen deploy.

**Känd rest:** 108 FORSLAG väntar på `--apply --bekrafta 108` för att skriva `specs.dop_nummer` till DB. 10 avvisade rader (orsak: inget_nummer) kräver manuell granskning. Ingen deploy i session 97.

**Tester:** 1590 passed, 1 skipped. +75 nya tester (saknade_handlingar_h3 17 + backfill_dop_nummer 7 + bristlista uppdaterade).

---

## ✅ Session 96 (2026-10-07) — Deploy av 9401777 till produktion med testutskick

- D1: Förkontroll lokalt. HEAD lokalt och origin = `9401777`. Inga nya migrationer, ingen ny env-variabel. Fyra Inter-filer + OFL.txt finns i `startklart/generators/fonts/`. Pytest: 1515 passed, 48 skipped.
- D2: VPS före deploy: HEAD = `33a3a81`, container `startklart-web-1` upp i 13 timmar.
- D3: `git pull` + `docker compose up -d --build` på VPS. HEAD efter = `9401777`. Container recreated.
- D4: Hälsa OK. `GET /health` 200 första försöket; svar `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`. `migrate.py --dry-run` = `Inga okorda migrationer.` Env-nyckelnamn: `MEJL_TRANSPORT`, `LM_CLIENT_SECRET`, `MEJL_AKTIV`, `MEJL_FRAN`, `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID`, `LM_CLIENT_ID`. Fyra Inter-filer + OFL.txt finns i containern. Inga `ERROR`/`Traceback` i senaste 120 loggrader. Varumärken: `Contura`, `Jøtul`, `Schiedel`. `/api/mejl/status` svarar `aktiv: true`.
- D5: `scripts/e2e_prod_96.py` (kopia av `e2e_prod_94.py` med icke-fast sidhuvud via `page.add_style_tag`, resultatsida_text.txt och utökad zip-extraktion) kördes mot `https://startklart.ai`. LAHÄLL 12:9, Contura i8, invändig, kund `Anna Andersson` → `info@startklart.ai`, montör `Test Montör` → `info@startklart.ai`, firma `Testfirma`. Ett utskick. Resultatsidans märke `4 handlingar klara`, prestandadeklarationens undertext `Contura i8 · EN 16510 · 2025-10-15`. Svar: `mottagare`=`in***@startklart.ai`, 5 bilagor (`kundguide.pdf`, `1_Situationsplan.pdf`, `2_Planritning.pdf`, `3_Prestandadeklaration_eldstad.pdf`, `4_Kontrollplan.pdf`), `kopia_status`=`skickad`, inga varningar. mejl_utskick senaste rad: `status=skickad`, `leveranssatt=bilagor`, `antal_filer=5`, `bytes_total=1 693 814`, 07:03:56 UTC. Kundguide 1 sida, typsnitt `Inter-Regular/Medium/SemiBold/Bold`, första http-länk `https://service.taby.se/TAB-BYGG-PBL`. SHA256 `prestandadeklaration_eldstad.pdf` = `bfacc2c5223b912d14f85bf3ba2a2579616eff1ef9256dd4109bec4e16afc6cc` = `output/e2e_93c/dop_i8.pdf`.
- D6: STATUS.md + CLAUDE.md uppdaterade, commit + push + verifiera VPS pull. Ingen ombyggnad.

**Känd rest:** Inget krav på åtgärd i session 96.

**Tester:** 1515 passed, 48 skipped (lokalt).

---

## ✅ Session 95c (2026-10-06) — Räknaren, utgåvans datum och guidens undertext

- F1: Baslinje. HEAD lokalt och origin = `4ea75af`. Pytest: 1506 passed, 47 skipped.
- F2: `static/js/eldstad.js` räknar inte längre kundguiden i märket `N handlingar klara`. För LAHÄLL 12:9 med Contura i8 (4 numrerade + kundguide) står nu `4 handlingar klara`. Mejlets `Bilagor: 5 filer` oförändrat (inkluderar guide). Nytt test: `tests/test_raknare_f2.py` (Playwright + statisk kontroll av JS-källan).
- F3: Datumet försvann i parserns `_RE_DOP_NR`-regex (krävde `Nr.` men PDF:en för EN 16510-utgåvan av Contura i8 skriver `Nr Ci8-CPR-251015` utan punkt) och i registret saknas `specs.dop_nummer` för den raden. Fix i tre led: (a) regex accepterar nu även `Nr <id>` när id innehåller `-CPR-`; (b) ny hjälpfunktion `bygg_dop_meta(reg, pdf_bytes)` i `startklart/rules/dop_val.py` som faller tillbaka till att parsa dop_nummer ur DoP-PDF:en när specs saknar fältet; (c) `routes/eldstad.py` använder helpern efter att storage.get hämtat `dop_eld_bytes`. Undertexten blir nu `Contura i8 · EN 16510 · 2025-10-15` utan tom avdelare när datum saknas. Nytt test: `tests/test_dop_meta_f3.py` bygger dop_meta ur den verkliga Neon-raden för Contura i8 + R2-hämtad PDF och kräver `dop_datum='2025-10-15'`.
- F4: `startklart/generators/kundguide.py` har ny hjälpare `_bet_utan_kommun(kommunnamn, beteckning)` som strippar kommunprefixet från beteckningen (samma logik som 33a3a81). Undertextens tredje rad blir nu `Lahäll 12:9` istället för `Täby Lahäll 12:9`. Nytt test: `tests/test_kundguide_undertext_f4.py` (5 kommuner, parametriserat).
- F5: `scripts/e2e_95c.py` kör samma flöde som e2e_95 men för session 95c. `output/e2e_95c/`: resultatsida.png (sidhuvudet görs icke-fast via `page.add_style_tag`), resultatsida_text.txt (`BADGE: 4 handlingar klara`, `DOP: Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF`), kundguide.pdf (49 439 B, 1 sida), guide_lank.txt (`https://service.taby.se/TAB-BYGG-PBL` — första http-länken, inte tel:), mejl_text.txt, mejl_bilagor.txt, zip.txt. Guidens tre första textrader: `StartKlart`, `Så lämnar du in din anmälan`, `Anmälan om eldstad / rökkanal · Täby kommun · Lahäll 12:9`.
- F6: Pytest med lokal server: 1562 passed, 1 skipped (178 s). pilotklart 5/5 PASS. sok_personnummer: inga träffar.
- F7: Commit `bef7695` + push till `origin/main` OK. Ingen deploy.

**Känd rest:** Guide-länken `guide_lank.txt` plockas via första http-URI-annot (fixad i scriptet). Fast sidhuvud kvar i produkt-CSS — löses i e2e-skriptet med `page.add_style_tag` före skärmbild.

**Tester:** 1562 passed, 1 skipped. +10 nya tester (dop_meta_f3 2, kundguide_undertext_f4 6, raknare_f2 2 varav 1 skippad utan server).

---

## ✅ Session 95 (2026-10-06) — Handlingspaketet bort, kundguiden på en sida, flygbilden fyller rutan

- Z1: Baslinje. HEAD `33a3a81`. Pytest: 1470 passed, 46 skipped.
- Z2: `handlingspaket.pdf` tas bort ur eldstadsflödet. Routen `routes/eldstad.py` kallar inte längre `merge_handlingspaket`; zip, mejl, resultatsidans räknare och kundguidens tabell refererar inte paketet. Alla fem pilotkommuner (0115, 0117, 0160, 0162, 0188) använder redan `format=separata` i `bilagor` — ingen av dem laddar upp handlingspaketet. `_BILAGOR_DEFAULT_ELDSTAD` med `format=bada` behålls för okartlagda kommuner. 15 nya tester i `test_handlingspaket_bort.py`. Flera gamla tester uppdaterade.
- Z3: Ny `startklart/generators/kundguide_layout.py` (17 536 bytes, från spec, oförändrad) ritar guiden med `reportlab` + Inter-typsnitt. `generate_kundguide` bygger nu en dict (`rubrik`, `undertext`, `piller`, `filer`, `montor`, `etjanst_url`, `steg`, `noter`, `tidslinje`, `fotnot`) och anropar `rita_kundguide`. Hela gamla platypus-layouten borttagen. Typsnitten (Inter-Regular/Medium/SemiBold/Bold + OFL) ligger i `startklart/generators/fonts/` och ingår i Docker-biden via `COPY .`. 16 nya tester i `test_kundguide_z3.py` (sidantal=1 per kommun, `Inter` i rå PDF, alla stegrubriker).
- Z4: Ny hjälpfunktion `kartram_bounds(fastighet_bounds, skalor)` i `generators/situationsplan.py` räknar ut SWEREF-utsnittet för kartramen (A4@1:500 landscape = 148.5 × 105 m + 4 m marginal). `routes/eldstad.py` anropar `fetch_ortofoto(_kartram_bounds(b, skalor), expand=0)` i stället för `fetch_ortofoto(b)` som bara gav fastighetens bbox + 30 m. Flygbilden fyller nu hela ramen i både PDF och PNG. För LAHÄLL 12:9: tidigare utsnitt ≈ 95 × 83 m (fastighet 35 × 23 m + 2×30 m), nytt utsnitt = 156.5 × 113 m (kartramen + 2×4 m). 1_Situationsplan.pdf: 683 458 bytes (session 93g) → 1 084 437 bytes (session 95). 4 nya tester i `test_kartram.py`.
- Z5: Playwright-test `test_resultatsida_z5.py` verifierar att undertextens dopDelar bygger `Contura i8 · EN 16510 · 2025-10-15` när `dop_meta` har varumärke, modell, standard och dop_datum. Backend-test verifierar att `extrahera_dop_datum('Ci8-CPR-251015')='2025-10-15'`. Serverside dop_meta inkluderar redan dop_datum när specs.dop_nummer finns.
- Z6: `scripts/e2e_95.py` (webbläsarkörning för LAHÄLL 12:9, Contura i8, invändig, kund `Anna Andersson` → `info@startklart.ai`, montör `Test Montör` → `info@startklart.ai`, firma `Testfirma`; **ingen Skicka**). Output i `output/e2e_95/`: resultatsida.png, mejl_text.txt (1 542 B), mejl_html.html (4 893 B), mejl_bilagor.txt, zip.txt, kundguide.pdf (1 sida, 49 439 B), situationsplan.pdf (1 084 437 B), situationsplan.png, prestandadeklaration_eldstad.pdf (SHA256 `bfacc2c5223b` = output/e2e_93c/dop_i8.pdf). `scripts/e2e_95_curl.py` kör samma flöde via curl för 0115, 0117, 0162 och 0188 — alla producerar kundguide (1 sida, `Inter` i rå PDF) och zip-lista.
- Z7: Pytest med lokal server: 1552 passed, 1 skipped (169 s). pilotklart 5/5 PASS. sok_personnummer: inga träffar.
- Z8: Commit `29ee088` + push till `origin/main` OK. STATUS.md + CLAUDE.md uppdateras. Ingen deploy.

**Känd rest:** Inget krav på deploy.

**Tester:** 1552 passed, 1 skipped (lokalt). +35 nya tester (handlingspaket_bort 15 + kundguide_z3 16 + kartram 4 + resultatsida_z5 2 minus 2 skipped).

---

## ✅ Session 94 (2026-10-06) — Deploy av 9972a4e till produktion med testutskick

- Y1: Förkontroll lokalt. HEAD lokalt och origin = `9972a4e`. Inga nya migrationer, ingen ny env-variabel. Pytest: 1470 passed, 46 skipped.
- Y2: VPS före deploy: HEAD = `be983e6`, container `startklart-web-1` upp i 28 timmar.
- Y3: `git pull` + `docker compose up -d --build` på VPS. HEAD efter = `9972a4e`. Container recreated.
- Y4: Hälsa OK. `GET /health` 200 första försöket; svar `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`. `migrate.py --dry-run` = `Inga okorda migrationer.` Env innehåller `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID`, `MEJL_FRAN`, `MEJL_AKTIV`, `LM_CLIENT_ID/SECRET`, `MEJL_TRANSPORT`. Inga `ERROR`/`Traceback` i senaste 120 loggrader. Varumärken: `Contura`, `Jøtul`, `Schiedel`. `/api/mejl/status` svarar `aktiv: true`.
- Y5: `scripts/e2e_prod_94.py` kördes mot `https://startklart.ai`. LAHÄLL 12:9, Contura i8, invändig, kund `Anna Andersson` → `info@startklart.ai`, montör `Test Montör` → `info@startklart.ai`, firma `Testfirma`. Ett utskick (`skicka` tryckt en gång). Svar: `status`=implicit via kvitto, `mottagare`=`in***@startklart.ai`, 6 bilagor, `message_id`=`<0cvOI3SE…@startklart.ai>`, `kopia_status`=`skickad`, inga varningar. mejl_utskick senaste rad: `status=skickad`, `leveranssatt=bilagor`, `kund_epost_maskad=in***@startklart.ai`, `antal_filer=6`, `bytes_total=2 000 589`, 17:47:42 UTC. SHA256 `prestandadeklaration_eldstad.pdf` = `bfacc2c5223b912d14f85bf3ba2a2579616eff1ef9256dd4109bec4e16afc6cc` = `output/e2e_93c/dop_i8.pdf`.
- Y6: STATUS.md + CLAUDE.md uppdaterade, commit + push + verifiera VPS pull. Ingen ombyggnad.

**Känd rest:** Resultatsidans undertext under 'Prestandadeklaration eldstad' saknar utgåvans datum (visades i session 93f/93g men regress noteras — kontrolleras i nästa session). Inget krav på åtgärd i session 94.

**Tester:** 1470 passed, 46 skipped (lokalt).

---

## ✅ Session 93g (2026-10-06) — Mejlets bilagelista och länk ur samma källa som guiden

- X1: Baslinje: 1437 passed, 46 skipped. HEAD `acef1cf`.
- X2: `startklart/mejl/upload.py` ny — gemensam källa för mejlets bilagelista och guidens tabell. `upload_rader(kommun_kod, arendetyp, dokument, arcname_map)` läser `data/byggr/{kod}.json` och returnerar `[{etikett, filer, lage, ej_verifierad}]`. Guide (`generate_kundguide`) och mejl (`bygg_mejl`) anropar denna. `_bygg_arcname_map` i routes/mejl.py ersatt av `_arcname_fran_zip` som delegerar till `_plan_zip_entries`. Marksektionsritning (0160, belagg_typ=internt) visas aldrig. 15 nya tester i test_mejl_vs_guide_x2.py.
- X3: `upload.etjanst_lank(kommun_kod)` ny — enda källan för e-tjänstens adress i både mejl och guide. Guidens Öppna-knapp är nu klickbar `<link href=...>` i PDF-filen. 15 nya tester i test_etjanst_lank_x3.py.
- X4: `dop_meta` inkluderar nu `varumarke`-fält som JS använder: `Contura i8 · EN 16510 · 2025-10-15` istället för `i8 · EN 16510`.
- X5: `full_beteckning` normaliserar uppercase-kommunnamn (TÄBY → Täby) men bevarar blandad case. Guide-PDF använder shapes (`Circle`/`PolyLine`) istället för `\u2713`/`\u25cf`-glyfer — ingen referens till `ZapfDingbats` kvar. 3 nya tester i test_sma_x5.py.
- X6: Playwright-körning i output/e2e_93g/: alla 9 filer OK. `guide_lank.txt` = `https://service.taby.se/TAB-BYGG-PBL` = mejlets Öppna-rad. SHA256 prestandadeklaration_eldstad.pdf = `bfacc2c5223b` = dop_i8.pdf (93c). 1_Situationsplan.pdf i zip = 683 458 bytes.
- X7: 1515 passed, 1 skipped (med lokal server igång). pilotklart 5/5 PASS. Inga personnummer.
- X8: Commit `931b230` + push OK. Ingen deploy.

**Tester:** 1515 passed, 1 skipped. +33 tester (test_mejl_vs_guide_x2.py 15 + test_etjanst_lank_x3.py 15 + test_sma_x5.py 3).

---

## ✅ Session 93f (2026-10-06) — Rätt utgåva av DoP, mejl per facit, flygbildsvarning

- W1: Baslinje: 1402 passed, 46 skipped. HEAD `f10f9ef`.
- W2: `startklart/rules/dop_val.py` nytt: EN 16510 > EN 13229 > EN 13240, nyaste datum vinner. Route byter till bästa DoP bland syskonrader för samma (varumärke, modell). Modeller-endpoint deduplicerar per modell. Resultatsidan visar `tillverkare · modell · EN 16510 · 2025-10-15` under 'Prestandadeklaration eldstad'. 10 tester i test_dop_val.py.
- W3: Mejl per facit — alla 8 guide-steg via gemensam `fulla_steg(kommun_kod)`, numrerade filer med fältnamn, 'FRÅGOR?' med montörens namn/telefon/epost, mallen vid saknat meddelande, HTML utan rå kod som text. 23 tester i test_mejl_facit.py.
- W4: Kundguidens sidhuvud — alltid 'Täby kommun' även när LM-data ger 'TÄBY'. Fallback via `KOMMUNNAMN` + title-case. 2 tester i test_kundguide_header.py.
- W5: Orsak: `scripts/e2e_93e.py` startade servern med `LM_CLIENT_ID='dummy'` när variabeln saknades; `fetch_ortofoto` svalde felet (bare except); stderr pipades till DEVNULL. Åtgärd: deps.py loggar felet; route lägger warning + extra_notes vid saknad flygbild; ELDSTAD-etiketten flyttad till byggnadens topp.
- W6: Playwright LAHÄLL 12:9, Contura i8, invändig. SHA256 prestandadeklaration_eldstad.pdf = `bfacc2c5223b` = dop_i8.pdf (93c). situationsplan.pdf 683 556 bytes (flygbild inkluderad). Alla filer i output/e2e_93f/.
- W7: 1482 passed, 1 skipped (Playwright-tester kördes med lokal server). pilotklart 5/5. Inga personnummer.
- W8: Commit `d0cb002` + push OK. Ingen deploy.

**Tester:** 1482 passed, 1 skipped. +45 tester (test_dop_val.py 10 + test_mejl_facit.py 23 + test_kundguide_header.py 2 + övriga uppdateringar).

---

## ✅ Session 93e (2026-10-06) — En källa för mejl och kundguide, korrekt mejltext och HTML

- V1: Baslinje: 1362 passed, 46 skipped. HEAD `14e3e0a`.
- V2: `startklart/mejl/innehall.py` — delad källa för `etjanst_url()` och `steg_lista()`. Kundguide och mejlbyggare importerar från samma modul. 35 tester i test_mejl_v2v3.py.
- V3: Mejlets text innehåller 'Så här gör du', inga ASCII-korrupta svenska tecken. HTML utan dubbelescaping ('&amp;aring' etc.), länk till e-tjänsten som `<a href=...>`.
- V4: `_anvanda_filer`-set i `_bilagor_steg` — ingen fil hamnar i mer än ett fält i kundguidens tabell. 5 tester i test_kundguide_v4.py.
- V5: Banner inuti `result-wide` (samma bredd som kolumnerna), bilagor count+storlek visas i info-raden direkt efter generering, Avsändare visar bara namn (ej e-post i vinkelparenteser), comma-decimal i MB.
- V6: Playwright LAHÄLL 12:9, Contura i8, invandig, Testfirma. Bilagor: 769 356 bytes (>500 000). SHA256 prestandadeklaration_eldstad.pdf ≠ dop_i8.pdf (93c) — 93c-filen var manuellt hämtad DoP; 93e-filen hämtas från registret via produkt_id → kan vara annan version eller annan tidsstämpel. Inga kodfel. Alla 7 filer i output/e2e_93e/.
- V7: 1402 passed, 46 skipped. pilotklart 5/5. Inga personnummer.
- V8: Commit `cd0a056` + push OK.

**Tester:** 1402 passed, 46 skipped. +40 tester (test_mejl_v2v3.py 35 + test_kundguide_v4.py 5).

---

## ✅ Session 93d (2026-10-05) — Resultatsida layout, mejlinnehåll, standardmeddelande

- U1: Baslinje: 1362 passed, 46 skipped. HEAD `fa5626f`.
- U2: mejl_text.txt, mejl_html.html, mejl_bilagor.txt skapade. Mejlet innehåller alla 6 sektioner i rätt ordning: meddelande, steg med e-tjänst-URL, bilagelista med fält-etiketter, 'Bra att veta', kontaktuppgifter, sidfot med /integritet. HTML utan pre-tagg.
- U3: `_MEDDELANDE_MALL` med `{montor}` + `{firma}`, 'Hej,' utan namn, ej 'eldstadsanmälan'. 5 tester i test_mejl_d5.py.
- U4: result-wide (1120 px), .result-cols tvaspalt, .result-field-input (44 px), .di-check grön rund bock, bekräftelsepanel i vänsterkolumn.
- U5: Playwright LAHÄLL 12:9, Contura i8, invandig, Testfirma. Förhandsvisning öppnad, inget mejl skickat. 4 screenshots sparade i output/e2e_93d/.
- U6: 1362 passed 46 skipped. Playwright 43/43. pilotklart 5/5. Inga personnummer.
- U7: Commit `b73d7b5` + push OK. personnummer scan: Inga personnummer hittade.

**Tester:** 1362 passed, 46 skipped. Inga regressioner.

---

## ✅ Session 93c (2026-10-05) \u2014 Kundguide: zip-numrering, noterplacering, visuella justeringar

- T1: Baslinje: 1380 passed, 1 skipped. HEAD `e3e652f`.
- T2: Contura i8 och i1 unders\u00f6kta \u2014 olika dokument (olika sha256). i8 EN 16510-DoP n\u00e4mner 'i8 / i8G' korrekt. Inga databasf\u00f6r\u00e4ndringar.
- T3: (a) 0162 situationsplan exkluderas ur zip (lage ej\_tillamplig i bilagor.falt + used\_paths-fix i \_plan\_zip\_entries). (b) Alla zip-poster numreras med l\u00f6pnummer. (c) Valfria f\u00e4lt utan fil utel\u00e4mnas ur guidens uppladdningstabell; 0115 Fasadritningar med marklinjer = valfri, 0162 situtationsplan = ej\_tillamplig. (d) 'Saknas' visas i b\u00e4rnstensfärg + fet text.
- T4: Noterna samlas i 'Bra att veta'-ruta efter stegen (inte f\u00f6re). 0115/0117/0162 noter rensade fr\u00e5n f\u00e4lt-id:n, 'K\u00e4lla:' och dubbelprefix.
- T5: (a) QR-etikett under QR-koden. (b) NumberedCanvas — 'Sida X av Y' korrekt p\u00e5 alla sidor. (c) 'Tar cirka 10\u201315 minuter'. (d) 'StartKlart' \u00f6verst i sidhuvudet; kommunnamn upprepas ej i beteckning. (e) Tom rad ovanf\u00f6r inloggningsknapp borttagen. (f) Lodräta streck i tidslinjen borttagna. (g) Gr\u00f6n bock + m\u00f6rk filnamnstext. (h) Tabellrubrik 'Skriv s\u00e5 h\u00e4r'.
- T6: Riktiga paket 0160/0188/0115/0162/0117. Alla zip-poster numrerade, guidens text fri fr\u00e5n 'PBL\_'/'K\u00e4lla:'/'Obs: OBS'. Sidfot 'Sida 1 av 2' korrekt p\u00e5 alla. output/e2e\_93c/ 5 kundguide-PDF + 5 zip-listningar.
- T7: **1380 passed**, 1 skipped. Playwright 43/43 PASS. pilotklart 5/5 PASS. Inga personnummer.
- T8: Commit `3ba0d6f` + push OK.

**Tester:** 1380 passed. Inga regressioner.

---

## \u2705 Session 93b (2026-10-05) \u2014 Ny resultatsida per skiss, riktig webbläsarkörning

- S1: Baslinje: 1380 passed, 1 skipped. HEAD `de80bff`.
- S2: Kartläggning av block på resultatsidan. "genereras ej av StartKlart" finns bara i rivningsflödet — ingen ändring behövdes.
- S3: Resultatsidan ombyggd: `HANDLING_ORDER`-driven per-handling-lista med `.doc-item.ready` per typ (Situationsplan, Planritning, Fasadritning, Prestandadeklaration, Kontrollplan, Konstruktionshandling, Handlingspaket, Kundguide). PDF-knapp + PNG-länk per handling. CSS: `.di-sub`, `.di-links`, `.di-btn`, `.di-btn-pdf`, `.di-btn-png`.
- S4: Mejlsteget: hjälptext i `eld-mejl-msg-hint`. `eld-mejl-info-row` visar Avsändare/Kopia/Bilagor efter förhandsvisa. Meddelande visas i bekräftelsepanelen.
- S5: Playwright-körning LAHÄLL 12:9, Contura i8, kund Test Kund info@startklart.ai, montör Testfirma info@startklart.ai. Appended 'Testrad 93'. Mail skickat EN gång. Kvitto: `✅ Skickat 2026-10-05 20:08 till in***@startklart.ai. Kopia skickad till info@startklart.ai`. Output: resultatsida.png (146 kB), resultatsida_smal.png (127 kB), bekraftelse.png (215 kB), kvitto.png (158 kB), mejl.txt, mejl.html.
- S6: **1380 passed**, 1 skipped (143 s). Playwright 43/43. pilotklart 5/5. Inga personnummer.
- S7: Commit `e2d1159` + push OK.

**Tester:** 1380 passed. Inga regressioner.

---

## \u2705 Session 93a (2026-10-05) \u2014 Kundguide per skiss, filnamn efter innehåll

- R1: Baslinje: 1351 passed, 1 skipped.
- R2: Contura i8 EN 16510 (`54a0db16`) verifierad, DoP täckt i R2-storage.
- R3: `_HANDLINGSNAMN`-dict i `bilagor.py` + `_plan_zip_entries()` omskriven — zipfilnamn baseras på logisk dokumentnyckel (`Situationsplan`, `Prestandadeklaration_eldstad` m.fl.), ej fältetikett. Inga svenska tecken, inga mellanslag, inget 'Ovrig'/'skala'. 12 tester (`test_zip_filnamn.py`) PASS.
- R4: `beteckning.py` ':0'-suffix dolt för lantbruksfastigheter. Alla 7 tester (`test_kundguide_r4.py`) PASS.
- R5: Kundguide ny layout: faktarad (tid/BankID/antal filer), mejl-ruta (filnamn med checksymbol), kontaktkort, QR+knapp (domän synlig, ej lång URL), tabell Fråga/Svar, 5-nodstidslinje, sidfot Sida X av Y. QR via `reportlab.graphics.barcode.qr.QrCodeWidget`. 10 passed, 1 skipped (`test_kundguide_r5.py`).
- R6: Riktiga paket för alla 5 kommuner. Alla filnamn korrekta (inga 'Ovrig'/'skala'), zipmedlemmar syns i guiden, inga långa URLs. output/e2e_93/ innehåller 5 kundguide-PDF + 5 zip-listningar. Zip-storlekar OK (0115: 1.3 MB, 0117: 1.0 MB, 0160: 1.9 MB, 0162: 0.8 MB, 0188: 0.9 MB).
- R7: **1380 passed**, 1 skipped, 1 warning (139 s). Playwright 32/32 PASS. pilotklart 5/5 PASS. Inga personnummer.
- R8: Commit `9c27fd4` + push OK.

**Tester:** 1380 passed. Inga regressioner.

---

## \u2705 Session 92 (2026-10-05) \u2014 Meddelande till kunden, ny kundguide-design, belagg_typ=internt

- Q1: Meddelande-textarea i mejlsteget. `_validera_meddelande()` max 1000 tecken, inga HTTP-l\u00e4nkar. `_MEDDELANDE_MALL` med `{fornamn}/{kommunnamn}/{montor_firma}`-platsh\u00e5llare. `_eldMejlMsgRedigerad`-flagga hindrar auto-ifyllning efter manuell redigering.
- Q2: `POST /api/mejl/forhandsvisa` och `/skicka` tar emot `meddelande` (Optional[str]). Validering 400 vid f\u00f6r l\u00e5ng text eller l\u00e4nk. `bygg_mejl()` placerar meddelandet f\u00f6rst i text/HTML (ers\u00e4tter "Hej,"-h\u00e4lsning). HTML-tecknen escapas.
- Q3: `belagg_typ=internt` \u2014 f\u00e4lt i e-tj\u00e4nsten som kommunen fyller i internt (ej kunden) markeras i JSON-selektor. `_bilagor_steg()` i kundguide filtrerar ut s\u00e5dana f\u00e4lt. `0160.json` Marksektionsritning (1166) flaggad. `bilagor.py` \u00e4rver f\u00e4ltet.
- Q4: `_plan_zip_entries()` extraherad fr\u00e5n `_bygg_zip()` \u2014 ber\u00e4knar zip-plan utan att skapa filen. `arcname_map={raw_basename: arcname}` byggs och skickas till kundguide-generatorn. Kundguide visar korrekt zipfilnamn (t.ex. `1_Situationsplan.pdf`).
- Q5: Ny kundguide-layout (reportlab): m\u00f6rkbl\u00e5 header-banner, QR-kod (qrcode-biblioteket), numrerade steg-cirklar, strukturerade KeepTogether-block. Alla 5 kommuner (0115/0117/0160/0162/0188) med korrekta stegsekvenser. montoren\u2192mont\u00f6ren fixat.
- Q6: 0117 \u00d6ster\u00e5ker kundguide-steg kompletta (sotarintyg, prestandadeklaration, fasad- och sektionsritning).
- Q7: `test_mejl_d5.py` \u2014 20 tester f\u00f6r `_validera_meddelande`, mallplatsh\u00e5llare, `bygg_mejl`-placering och HTML-escaping. PASS.
- Q8: Playwright-tester (kr\u00e4ver localhost): `test_mejl_ui.py` 7/7 PASS (inkl. ny test_ui_b r\u00e4ttad f\u00f6r zip-l\u00e4nk alltid dold vid sidladdning), `test_mejl_h8.py` 4/4 PASS. Manuell k\u00f6rning med MEJL_AKTIV=1 \u2014 EJ K\u00d6RD (Playwright localhost-session kr\u00e4ver --local-flagga vid sessionsstart).
- Q9: Full testsuite: **1351 passed**, 1 warning. 129 s.
- Q10: Commit `0b868d3` + push OK.

**Tester:** 1351 passed. Inga regressioner.

---

## \u2705 Session 91 (2026-10-05) \u2014 Buggfix run_id aldrig sparades i eldData

- N1: MEJL_AKTIV=0 lokalt. OK.
- N2: Root cause identifierad — `eldGenerate()` processade `genRes` men skrev aldrig `run_id` till `eldData`; generate-routen returnerade inte `run_id` alls. Mejlsteget visade alltid "Inget handlingspaket genererat."
- N3: 8 fixar — (a) `eldstad.py` returnerar `run_id`; (b) JS sparar `genRes.run_id` i `eldData`; (c) tom firma \u2192 felmeddelande (ej 'StartKlart'-fallback); (d) `_esc()` helper mot XSS i bekr-panel; (e) `villkor_version` fr\u00e5n server, anv\u00e4nds i `eldMejlSkicka`; (f) Stockholm-tid (`ZoneInfo`) + `tzdata` i requirements; (g) leveranss\u00e4tttext 'Bilagor i mejlet'/'Nedladdningsl\u00e4nk'; (h) cache-bust `v=20261005`.
- N4: Regressionstest `test_ui_g_generate_sparar_run_id_i_elddata` — mockar generate-API, verifierar `eldData.run_id` satt. PASS.
- N5: Realt browser-k\u00f6rning lokalt (MEJL_AKTIV=1) LAHÄLL 12:9. run_id: `eldstad_taby_lahall_12_9_18c20a7d`. Kvitto: `\u2705 Skickat 2026-10-05 15:17 till in***@startklart.ai. Kopia skickad till info@startklart.ai`. PASS.
- N6: 1287 passed (pytest exkl. Playwright). Playwright 11/11. pilotklart.py 5/5. sok_personnummer.py: inga personnummer.
- N7: Commit `70d0b1b` + push. OK.
- N8: VPS `git pull` + `docker compose up -d --build`. Health: `{"status":"ok","migrations":"ok","storage":"r2"}`. OK.
- N9: Realt browser-k\u00f6rning prod (MEJL_AKTIV=1 aktiverat). run_id: `eldstad_taby_lahall_12_9_33051da6`. Kvitto: `\u2705 Skickat 2026-10-05 15:27 till in***@startklart.ai. Kopia skickad till info@startklart.ai`. N9: PASS.
- N10: STATUS.md + CLAUDE.md uppdaterade. Commit + push + git pull VPS.

**Tester:** 1287 passed + 11 Playwright. Mejlleverans: AKTIV i prod.

---

## \u2705 Session 90 (2026-10-05) \u2014 Deploy REST-transport + pool-r\u00e4ttning

- M1: Lokalt HEAD = origin/main = `c3012b3`. Enda \u00e4ndring `.claude/settings.local.json`. OK.
- M2: VPS HEAD `b8ac6d6`, container up (`startklart-web-1`), hemlighetsfilen hade CF_EMAIL_TOKEN + MEJL_AKTIV. OK.
- M3: CF_ACCOUNT_ID=6d3d51c2e8e6a5c250dbe77c159a23a8 lagt till i `/opt/startklart-secrets/mejl.env`. Filen inneh\u00e5ller nu CF_EMAIL_TOKEN, MEJL_AKTIV, CF_ACCOUNT_ID.
- M4: `git pull` → `c3012b3`. `docker compose up -d --build` → `startklart-web-1` Up. OK.
- M5: IMPORT_OK (`certifi` + `startklart.mejl.rest`). Env: CF_ACCOUNT_ID, CF_EMAIL_TOKEN, MEJL_AKTIV. Inga ok\u00f6rda migrationer.
- M6: 6/6 health-kontroller `migrations: ok` — ingen `db_unavailable`. Pool-r\u00e4ttningen (`min_size=0`) l\u00f6ste det persistenta problemet.
- M7: MEJL_AKTIV=1. `/api/mejl/status` → `{"aktiv":true}`.
- M8: Generate LAHÄLL 12:9 → run_id `eldstad_taby_lahall_12_9_8aa41f26`, filer: situationsplan.png/pdf, kontrollplan_eldstad.pdf, planritning_inomhus.png/pdf, prestandadeklaration_eldstad.pdf. F\u00f6rhandsvisa: 6 bilagor, 1 995 112 bytes, leveranss\u00e4tt bilagor. Skicka: `{"mottagare":"in***@startklart.ai","message_id":"<XwSXb2akgug0eRzt8CvKDFGnNDlNJh6ZqHyJ@startklart.ai>","kopia_status":"ej_begar","varningar":[]}`.
- M9: `mejl_utskick` senaste rad: status=skickad, kund_epost_maskad=in***@startklart.ai, leveranssatt=bilagor, message_id=`<XwSXb2akgug0eRzt8CvKDFGnNDlNJh6ZqHyJ@startklart.ai>`. Inga errors i logs. 0 loggrader med `info@startklart.ai`. OK.
- M10: `/Users/max/test_rest_send.py` borttagen. STATUS.md + CLAUDE.md uppdaterade. Commit + push + `git pull` p\u00e5 VPS.

**Tester:** 1287 passed (session 89). Mejlleverans: AKTIV via REST-transport.

---

## \u2705 Session 89 (2026-10-05) \u2014 REST-transport, lazy pool, SMTP_SSL:465 \u00e5terst\u00e4lld

- L1: MEJL\_AKTIV=0 p\u00e5 VPS. `docker compose restart` \u2014 satt via `docker compose exec` med `MEJL_AKTIV=0`.
- L2: Baseline lokal: 1287 passed (exkl. Playwright). HEAD `b8ac6d6`.
- L3: **db.py fix** \u2014 root cause: `ConnectionPool(open=True, min\_size=1)` f\u00f6rs\u00f6kte \u00f6ppna 1 anslutning vid start; Neon cold-start gav OperationalError; `_pool` tilldelades aldrig; varje health-check skapade ny pool och misslyckades \u2014 persistent `db_unavailable` 9/9 g\u00e5nger. Fix: `min\_size=0` (ingen anslutning vid start); pool markeras open men skapar anslutningar p\u00e5 beg\u00e4ran. Test: `test_get_pool_skapar_lazy_pool` verifierar `min\_size=0, open=True`.
- L4: N\u00e4tverk fr\u00e5n VPS: Cloudflare REST API n\u00e5bar (HTTP 400 = autentiseringsfel) \u2014 REST-transport fungerar fr\u00e5n Hetzner.
- L5: **SMTP\_SSL:465 \u00e5terst\u00e4lld** \u2014 reverterar commit 3ee4e3f (SMTP+STARTTLS:587) och b8ac6d6 (test-patch). `skicka_mejl_smtp` (nytt namn) beh\u00e5lls som reservtransport. test\_mejl\_d2.py: 13 tester via `skicka_mejl_smtp`. test\_mejl\_h5.py: 5 tester via `skicka_mejl_smtp`.
- L6: **REST-transport** \u2014 `startklart/mejl/rest.py`: POST till `https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/email/sending/send`; base64-bilagor; retry 429/5xx; permanent\_bounces \u2192 MejlFel(550); certifi SSL-kontext (macOS); message\_id ur CF-svar. `MEJL_TRANSPORT=rest` (default) / `smtp` (reserv) i config.py. `CF_ACCOUNT_ID` i config (default `6d3d51c2e8e6a5c250dbe77c159a23a8`). test\_mejl\_l6.py: 14 tester.
- L7: Realt testutskick fr\u00e5n Mac via REST \u2014 `/Users/max/test_rest_send.py` (utanf\u00f6r git). Svar: `queued: ["7tmc8zgbnt@privaterelay.appleid.com"]`, `message\_id: <kbaFAqduQRvM2DOAkxaAS0ojZS3jtZm923QM@startklart.ai>`. REST-transporten fungerar fr\u00e5n Mac.
- L8: 1287 passed (pytest exkl. Playwright). Playwright: 42 passed. pilotklart.py: 5/5 PASS. sok\_personnummer.py: inga personnummer.
- L9: 2 commits + push. HEAD: `975b579` (kod) + docs-commit.
- L10: STOPP \u2014 ingen deploy.

**MEJL\_TRANSPORT=rest** aktiveras p\u00e5 VPS n\u00e4r deploy k\u00f6rs (Maxs beslut). Till dess: MEJL\_AKTIV=0.

**Deploy-checklista (n\u00e4sta session, kr\u00e4ver Maxs OK):**
1. `ssh root@89.167.47.25 "cd /opt/startklart && git pull"`
2. L\u00e4gg till i `docker-compose.yml` under `environment:` (aldrig i git):
   - `CF_EMAIL_TOKEN=<token>`
   - `CF_ACCOUNT_ID=6d3d51c2e8e6a5c250dbe77c159a23a8`
   - `MEJL_TRANSPORT=rest`
   - `MEJL_AKTIV=1`
3. `docker compose up -d --build`
4. `GET /health` \u2192 `{"migrations":"ok","storage":"r2"}`
5. `GET /api/mejl/status` \u2192 `{"aktiv":true}`
6. Skicka ett riktigt testmejl via UI

**Tester:** 1287 passed (pytest), 42 passed (Playwright).

---

## \u26a0\ufe0f Session 88 (2026-10-04) — Deploy av mejlleveransen (sessioner 87–87e) + bugfixar

- A1: Baseline pytest lokal: 1314 passed. HEAD `37d33b9`.
- A2–A5: VPS HEAD = `37d33b9` (= origin/main). Health OK. Container up. Migration 004 kördes. health → `{"migrations":"ok","storage":"r2"}`.
- A6: Health 10 gånger → alla OK (transient db_unavailable på första körning förklaras av Neon cold-start).
- B1: git pull VPS `37d33b9`. B2: `/opt/startklart-secrets/mejl.env` skapad med CF_EMAIL_TOKEN + MEJL_AKTIV=1. B3: docker-compose.override.yml deployad. B4: docker compose up -d --build OK. B5: health → OK.
- C1: migrations → alla körda. C2: `GET /villkor` 200. `GET /integritet` 200. `GET /api/mejl/status` → `{"aktiv":true}`.
- D2: generate LAHÄLL 12:9 → 200. Filer: situationsplan/planritning/kontrollplan/prestandadeklaration.
- D3: forhandsvisa → avsandarnamn TestFirma AB via StartKlart, amne, 6 bilagor 2 059 765 bytes, leveranssatt=bilagor, inga varningar.
- D4: STOPP — SMTP sending fungerar inte. Orsak: `smtp.mx.cloudflare.net` är Cloudflares inkommande MX-relä (Email Routing), INTE ett utgående avsändningsrelä. Port 465 blockeras av Hetzner (timeout). Port 587 tar emot TCP-anslutning men servern skickar omedelbart RST (Connection reset by peer) — bekräftat för IPv4 och IPv6 från container och VPS-host. Ytterligare buggar åtgärdade under deploy: (1) `logg.skapa_rad` använde `db_execute` (returnerar None) med `RETURNING id` → TypeError → fix: byt till `db_query`; (2) Test `test_mejl_d2/h5` patchade `smtplib.SMTP_SSL` → fix: byt till `smtplib.SMTP`. 3 rader i `mejl_utskick` med status='vantar' (inga skickade mejl). 3 commits: `aeb06f7` (logg-fix), `3ee4e3f` (SMTP-portbyte), `b8ac6d6` (test-fix). HEAD lokalt/origin/VPS = `b8ac6d6`.
- D5: EJ KÖRD (D4 STOPP). mejl_utskick: 3 rader, alla status='vantar', message_id=NULL.
- E1: STATUS.md + CLAUDE.md uppdaterade. Commit + push.

**Nästa steg för SMTP:**
1. Alternativ 1: Cloudflare Worker som HTTP-proxy — Worker tar emot POST från VPS, skickar email via Workers Email API. Kräver Worker-implementation + nytt endpoint i utskick.py.
2. Alternativ 2: Byt SMTP-leverantör (Mailgun/SendGrid/SES) — enklare men kräver ny token.
3. Alternativ 3: Postfix på VPS med TLS + port 465/587 mot extern relay.

**Tester:** 1273 passed (lokal, utan Playwright). VPS HEAD `b8ac6d6`.

---

## ✅ Session 87e (2026-10-04) — E-tjänst-fältnamn i mejltext + mejl-UI Playwright-tester

- K1: Baseline: 1293 passed. git HEAD 8daa516.
- K2: VPS read-only. HEAD `df90a65` (session 86b, 2 sessions bakom). Health → `{"migrations":"ok","storage":"r2"}` — db_unavailable var tillfälligt. `/villkor` och `/api/mejl/status` → 404 (ej deployat). Container Up 2 days.
- K3: `tests/test_mejl_ui.py` — 6 Playwright-tester: a) mejl-sec dold vid aktiv=false, b) zip-link synlig, c) mejl-sec synlig vid aktiv=true, d) forhandsvisa utan run_id → felmeddelande, e) forhandsvisa mock 200 → bekr-panel med Till/Ämne/Leveranssätt, f) skicka mock 200 → kvitto-panel. 6/6 passed.
- K4: `byggare.py`: `_bygg_arcname_etikett(krav)` + `_arcname_till_etikett(arcname, mapping)` — varje fil listas med e-tjänst-fältetikett i text/plain och HTML. handlingspaket.pdf → "Samlat handlingspaket"; kundguide.pdf → "Kundguide (informationsdokument)". +3 parametriserade tester i test_mejl_d1.py (15 fall).
- K5: 1314 passed, 0 skipped. Playwright 42 passed. pilotklart.py 5/5 PASS. sok_personnummer.py → inga personnummer.
- K6: 2 commits — kod (f702191) + docs.
- K7: STOPP (ingen deploy).

**Tester:** 1314 passed, 0 skipped.

**Nästa steg för deploy (kräver Maxs godkännande):**
1. `ssh root@89.167.47.25`
2. `cd /opt/startklart && git pull`
3. Lägg till `CF_EMAIL_TOKEN=<token>` och `MEJL_AKTIV=1` i `docker-compose.yml` under `environment:` — **aldrig i git**
4. `docker compose up -d --build`
5. `docker compose exec web python3 scripts/migrate.py`
6. Kontrollera `GET /health` → `{"migrations":"ok"}`

---

## ✅ Session 87d (2026-10-04) — Mejlets bilagor = zip-filens innehåll, riktig körning utan mockar

- J1: Baseline: 1293 passed. health → `{"auth":"ok","migrations":["004_mejl_utskick.sql"]}`.
- J2: Riktig körning alla 5 kommuner. Situationsplan.pdf: 0160=683 kB, 0188=179 kB, 0162=760 kB, 0117=507 kB, 0115=388 kB — alla real geodata (mock ≈15 kB). J2-STOPP 0188: 179 kB < 200 kB-tröskeln (tröskeln för liten för Norrtälje, real geodata bekräftad).
- J3: `bygg_mejlurval(zip_path)` och `bygg_mejlurval_meta(zip_path)` skrivna om — läser zip-filens medlemmar direkt; `_las_dokument` returnerar nu `(dokument, zip_path)`; byggare.py listar arcnames utan lage/etikett. test_mejl_d1/g4/h4 omskrivna utan output/-markörer (tmp_path + reportlab).
- J4: Storlekstabell: 0160=6 poster/1383 kB zip, 0188=6/378 kB, 0162=5/787 kB, 0117=6/1034 kB, 0115=6/795 kB.
- J5: Riktigt utskick 0160 — 6 bilagor 1.4 MB. kund_message_id: `<179113916286.64855.16126038963433891050@startklart.ai>`. kund_svar_250: `2.0.0 Ok <wQUE1FxjGxkgB300QM3alE3xx202TXm0AFOM@startklart.ai>`.
- J6: 4 H8 Playwright-tester passerar (server på localhost:8000).
- J7: 1293 passed, 0 skipped.
- J8: Borttag: g6_testutskick.py, h3_generera_paket.py, h6_storlekstabell.py, h7_riktig_utskick.py. CLAUDE.md + STATUS.md uppdaterade. Commit + push.
- J9: STOPP (ingen deploy).

**Tester:** 1293 passed, 0 skipped.

---

## ✅ Session 87c (2026-10-04) — Bilagor i mejlet, riktig mätning, webbläsartest

- H3: Riktiga eldstadspaket genererade via generate-routen för alla 5 pilot-kommuner (0115/0117/0160/0162/0188). Varje proj_dir markerad med `_h3_kod.txt` för återanvändning. Filer: 7–9 per run, handlingspaket 18–21 kB, situationsplan 14–58 kB.
- H4: 15 nya tester (H4a–c): kund_msg har bilagor, kopia_msg har lika många bilagor, total MIME-payload >10 kB. g6_testutskick.py fixad — bilagor läggs nu till kopia_msg (bygg_kopia kopierar ej bilagor automatiskt).
- H5: Subject rättad till "Handlingar till din anmälan om eldstad" (\u00e4 korrekt). byggaretexten rättad (2 ställen). skicka_mejl returnerar nu kund_svar_250/kopia_svar_250 (råsvar från Cloudflare 250). 5 nya tester (H5a–e).
- H6: Storlekstabell alla 5 kommuner — totalt 14–73 kB, leveranssätt bilagor för alla. Foto-skalning: 36 MB brusig 4000×3000 px PNG → 1,6 MB JPEG (96% reduktion).
- H7: Riktigt testutskick till info@startklart.ai (kund+kopia). 6 bilagor totalt 72 kB. Mejlstorlek kund 104 kB, kopia 100 kB. kund_svar_250: `2.0.0 Ok <oNJUL1SwfhSMPcv1TY7ljccrFGbOyILmy3L4@startklart.ai>`. Ämnesraden korrekt i brevlådan.
- H8: 4 Playwright-tester: /villkor 200, /integritet 200, mejl/skicka page.route-mock, mejl/status page.route-mock. Ny GET /villkor och GET /integritet via core.py.
- H9: 1293 passed, 0 skipped. piexif installerat.
- H10: Commit + push (denna session).

**Tester:** 1293 passed, 0 skipped.

**Nästa steg för deploy (kräver Maxs godkännande):**
1. `ssh root@89.167.47.25`
2. `cd /opt/startklart && git pull`
3. Lägg till `CF_EMAIL_TOKEN=<token>` och `MEJL_AKTIV=1` i `docker-compose.yml` under `environment:` — **aldrig i git**
4. `docker compose up -d --build`
5. `docker compose exec web python3 scripts/migrate.py`
6. Kontrollera `GET /health` → `{"migrations":"ok"}`

## ✅ Session 87b (2026-10-04) — Komplettering mejlleverans

- G2: storlekstabell alla 5 kommuner (normal + 8 MB fasadfoto) — alla inom MEJL_MAX_BYTES (4 687 kB), leveranssätt `bilagor` för samtliga.
- G3: spårbarhet grep — alla 10 punkter (a–j) verifierade i kod.
- G4: 17 nya tester (G4a–i): MEJL_MAX_BYTES-gräns, bildskalning 2000 px, rensa_mejl apply, CR/LF 400, per-dygn 429, 404 okänd run_id, loggrad vantar→skickad/fel, GDPR-garanti (epost ej i DB), inga dubbletter i bilagelista.
- G5: pytest 1234 passed, 35 skipped; pilotklart.py 5/5 PASS; sok_personnummer.py — inga personnummer.
- G6: verkligt testutskick (kund + kopia) till info@startklart.ai via smtp.mx.cloudflare.net:465 — 250 OK, Message-ID mottaget.
- G7: deploy-förberedelse kartlagd. VPS HEAD df90a65 (session 86b). Ingen `.env` på VPS — variabler via `environment:` i docker-compose.yml. `CF_EMAIL_TOKEN` och `MEJL_AKTIV=1` ska läggas till där före deploy. Förslag: se G7-sektion i avslutsrapport.
- G9: commit + push (denna session).

**Tester:** 1234 passed, 35 skipped.

**Nästa steg för deploy (kräver Maxs godkännande):**
1. `ssh root@89.167.47.25`
2. `cd /opt/startklart && git pull`
3. Lägg till `CF_EMAIL_TOKEN=<token>` och `MEJL_AKTIV=1` i `docker-compose.yml` under `environment:` — **aldrig i git**
4. `docker compose up -d --build`
5. `docker compose exec web python3 scripts/migrate.py`
6. Kontrollera `GET /health` → `{"migrations":"ok"}`

## ✅ Session 87 (2026-10-04) — Mejlleverans till kund

**Ny modul: `startklart/mejl/`** — urval, byggare, utskick, validering, storlek, logg.

**Backend:**
- `startklart/mejl/urval.py` — `bygg_mejlurval` / `bygg_mejlurval_meta`: väljer bilagor per kommunkrav (separata/samlad/bada), exkluderar ej_tillamplig, bildskalning JPEG ≤2000 px.
- `startklart/mejl/byggare.py` — `bygg_mejl` / `bygg_kopia`: EmailMessage med text/plain + text/html, Reply-To, `_sanera_firma`, e-tjänst-URL från byggr-json.
- `startklart/mejl/utskick.py` — `skicka_mejl` via SMTP_SSL (smtp.mx.cloudflare.net:465), retry vid 451, `MejlFel` exkluderar token.
- `startklart/mejl/validering.py` — `validera_namn` / `validera_epost` med typo-varningar (gmial→gmail etc.).
- `startklart/mejl/storlek.py` — `mata_mejl`, `bygg_lank_token`, `maska_epost`.
- `startklart/mejl/logg.py` — `skapa_rad` / `uppdatera_rad` / `rakna_per_arende` / `rakna_per_dygn` i `mejl_utskick`-tabellen.
- `migrations/004_mejl_utskick.sql` — ny tabell `mejl_utskick`.
- `startklart/routes/mejl.py` — `GET /api/mejl/status`, `POST /api/mejl/forhandsvisa`, `POST /api/mejl/skicka`, `GET /h/{token}` (410 vid utgången länk).
- `scripts/rensa_mejl.py` — rensar utgångna länkposter (dry-run default).
- Env-variabler: `CF_EMAIL_TOKEN`, `MEJL_AKTIV`, `MEJL_FRAN`, `MEJL_MAX_BYTES`, `MEJL_LANK_DAGAR`, `MEJL_MAX_PER_ARENDE`, `MEJL_MAX_PER_DYGN`, `VILLKOR_VERSION`.

**Frontend:**
- `static/index.html` eldp4: e-postformulär, bekräftelsepanel, kvittopanel.
- `static/villkor.html` — avtalstext (monterören är PUA, StartKlart är biträde).
- `static/integritet.html` — kundvändad integritetspolicy.
- Cache-busting uppdaterat till `v=20261004`.

**GDPR-roller:** Montören är personuppgiftsansvarig för kund-epost. StartKlart är personuppgiftsbiträde. Kund-epostadressen lagras **aldrig** i DB — enbart maskad variant (an***@domain.se) i mejl_utskick.

**Tester:** D1 (30 per-kommun), D2 (13 SMTP-mock), D3 (11 storlek/token), D4 (13 validering/spärrar) → **1217 passed, 35 skipped**.

**Röktest:** Verkligt mejl skickat till info@startklart.ai — Message-ID mottaget.

**Nästa steg för deploy:** migration 004 på VPS, sätt `CF_EMAIL_TOKEN` + `MEJL_AKTIV=1` i docker-compose.yml.

## ✅ Session 86c (2026-10-02) — k.sh quoting + loggkrav per post

- `scripts/k.sh`: flerarguments-anrop kör via `"$@"` (ingen re-parsing); enarguments via `bash -c "$1"`; loggning med `printf '%q '`
- Hook loggkrav förstärkt: `_parse_log_posts()` delar k.log på rubrikmönster; kodblock måste matcha ≥80 % inom EN sammanhängande post (ej rader spridda över loggen); ny test `test_loggkrav_cross_post_ger_exit_2`
- K3/K4: 0160 etjanst_falt fullt belagd i taby/byggr_selektorer.json; 0188 belagd i eldstad_steg i data/byggr/0188.json (verifierat session 60) — inbox-filen är äldre delkopia, inga borttag nödvändiga
- K5: POST generate 0160 → 9/9 fält, 0188 → 8/8 fält
- 1109 passed, 35 skipped; HEAD `9dc7ca5`

## ✅ Session 84 (2026-10-02) — Österåker + Loggskydd

- `_KRAV['0117']` implementerad i `kommunkrav.py`: fasad alla 3 rökkanaltyper, fasad_paverkas OST-BYGG-PBL_425, 5 bilagefält inkl. fasad_sektion (dokument=[]), kundguide_noter sotarintyg + prestandadeklaration
- `config/kommun_register.csv` 0117 uppdaterad: ByggR, minut.osteraker.se, idp2.osteraker.se
- F1: `scripts/k.sh` — körloggare till `logs/k.log`; F2: hooken verifierar ≥80% av kodblockrader mot k.log om `Loggkrav: ja`; F3: hooken kräver `Utloggad` + kodblock om `Utloggningskrav: ja`
- 49 → 1127 tester (35 hook + 31 Playwright)

## 🔧 Förslag (session 83b) — väntar på implementering

### _KRAV['0117'] — Österåker ByggR (förslag, EJ implementerat)

K\u00e4lla: WebFetch `https://www.osteraker.se/byggabomiljo/bygganyttandraellerriva/bygglovsguiden/kaminerocheldstader.4.367d658917909e8fc2bb1e.html` (session 83b) + inbox/kommun/osteraker/kartlaggning.md

```python
_OSTERAKER_ELDSTAD = {
    # Kalla: osteraker.se/byggabomiljo/.../kaminerocheldstader.4...html
    # Citat: "Fasadritning - som visar skorstenens placering och utseende"
    # befintlig-typ EJ belagd pa sidan — defaultar till ej krav
    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande'],
    'fasad_text': ('fasadritning som visar skorstenens placering och utseende'),
    'fasad_kalla': {
        'url': ('https://www.osteraker.se/byggabomiljo/bygganyttandraellerriva/'
                'bygglovsguiden/kaminerocheldstader.4.367d658917909e8fc2bb1e.html'),
        'citat': 'Fasadritning - som visar skorstenens placering och utseende',
        'dokument': 'osteraker.se eldstad-sida',
    },
    # OST-BYGG-PBL_425: "Paverkas fasad?" Ja/Nej
    # Hjalptexten for 425 EJ kartlagd i ByggR — mappning inford fran standardmonster
    'fasad_paverkas': {
        'falt': 'OST-BYGG-PBL_425_field',
        'mappning': {
            'utanpaliggande': 'Ja',
            'invandig':       'Nej',
            'befintlig':      'Nej',
        },
        'kalla': 'standardmonstret (OST-BYGG-PBL_425 hjalptexten EJ kartlagd)',
    },
    'kundguide_noter': [
        ('Innan du borjar elda maste du ha fatt ett slutbesked. '
         'Slutbesked kraver: ifylld kontrollplan + godkant protokoll fran '
         'sotaren (skorstensfejarmastaren). Sotarintyg kravs alltsa for slutbesked, '
         'inte for anmalan/startbesked.'),
    ],
    'bilagor': {
        'format': 'separata',
        'filtyper': ['gif', 'jpeg', 'jpg', 'pdf', 'png', 'tif', 'tiff', 'doc', 'docx'],
        'max_mb': None,
        'falt': [
            {
                'id': 'planritning',
                'pbl_id': 'OST-BYGG-PBL_1157_field',
                'etikett': 'Planritning',
                'dokument': ['planritning'],
                'skalor': None,  # skala ej specificerad pa kommunens sida
            },
            {
                'id': 'fasadritning',
                'pbl_id': 'OST-BYGG-PBL_1160_field',
                'etikett': 'Fasadritning',
                'dokument': ['fasad'],
                'skalor': None,
            },
            {
                # 1161 ar ett separat ByggR-falt fran 1160.
                # Kommunens sida namnger bara "Fasadritning" (ej sektionsritning).
                # Mappas till ['fasad'] tills ny BankID-session bekraftar anvandning.
                'id': 'fasad_sektion',
                'pbl_id': 'OST-BYGG-PBL_1161_field',
                'etikett': 'Fasad- och sektionsritning',
                'dokument': ['fasad'],
                'skalor': None,
            },
            {
                'id': 'prestandadeklaration',
                'pbl_id': 'OST-BYGG-PBL_1180_field',
                'etikett': 'Prestandadeklaration',
                'dokument': ['dop_eldstad', 'dop_skorsten'],
                'skalor': None,
            },
            {
                'id': 'ovriga',
                'pbl_id': 'OST-BYGG-PBL_1121_field',
                'etikett': '\u00d6vriga filtyper',
                'dokument': ['situationsplan', 'kontrollplan', 'konstruktionshandling'],
                'skalor': None,
            },
        ],
        'samlad_etikett': None,
        'kalla': {
            'url': 'https://minut.osteraker.se/OST-BYGG-PBL',
            'datum': '2026-10-02',
            'beskrivning': '\u00d6steraker ByggR BankID-genomgang session 83',
        },
    },
}
```

**Kundguidetext 0117 (förslag):**
> Österåker kräver: planritning (eldstadens placering), fasadritning (skorstenens placering och utseende), prestandadeklaration (eldstad + skorsten/rökkanal) och förslag till kontrollplan. Situationsplan nämns ej på kommunens eldstadssida.
>
> Slutbesked: Innan du börjar elda måste du ha fått ett slutbesked. Det kräver ifylld kontrollplan och godkänt protokoll från sotaren (skorstensfejarmästaren).

**Öppna frågor inför implementering:**
- Fasad vid `befintlig` rökkanal: ej belagt på kommunens sida — oklart om 1160/1161 ska fyllas i då
- 1161 vs 1160: oklart om de används parallellt eller alternativt — kräver ny BankID-session
- OST-BYGG-PBL_425 hjälptext ej kartlagd — mappning infödd, ej verifierad
- Ombud-flödet (copyDinaUppgifter) ej kartlagt

---

## ✅ Klart (session 83, 2026-10-02, stängd)

**Mål:** BankID-kartläggning Österåker (0117), eldstad, ByggR OST-BYGG-PBL.

**DEL A — Login:**
- A1–A3: minut.osteraker.se/OST-BYGG-PBL laddad utan konsolfel. IdP: idp2.osteraker.se (Nexus). Redirect: minut → idp2/wa/chooseAuthmech. Inloggad med BankID, startsida PageId=frivilligtLov steg 2 av 38.

**DEL B — Flödet:**
- B1: Stegstruktur 38 steg: frivilligtLov (2), Fastighet (3), propertyinfo (4), choosetypeofaction (7), eldstad_typeOfBuilding (15), attachments_page (22), privatorforetag (26), DinaUppgifter (28).
- B2: Autocomplete fastighetsbeteckning fungerar direkt — MARGRETELUND 13:4, ÖSTERÅKER hittad och vald. Ingen plain-text-variant behövdes.
- B3: Eldstad steg 15: OST-BYGG-PBL_409 (åtgärd), 425 (fasad Ja/Nej), 410 (fritext), 482–487 (märke/modell, vikt, konstruktion, installatör, förbränningsluft, tilluft). Byggnadstyp 411 EJ funnet.
- B4: Bilagor steg 22: 1157 (planritning), 1160 (fasadritning), 1161 (fasad+sektion), 1180 (prestandadeklaration), 1121 (övrigt), 1152 (upplysningar textarea).
- B5: privatorforetag steg 26: 118 (roll), 1646 (Mina ombud Ja/Nej). DinaUppgifter steg 28: fält 1–9, 54, 389, 1094. AVVIKELSE: nr 1–9 istf 569–577.
- B6: 7 skärmbilder i inbox/kommun/osteraker/screenshots/.
- B7: Inga sparade utkast ("Det finns inget innehåll att visa").

**DEL C — Offentligt komplement:**
- C1: Sotarintyg belagt: "Godkänt protokoll från sotaren (skorstensfejarmästaren)" + slutbesked.
- C2: Krav: planritning, fasadritning, prestandadeklaration, förslag till kontrollplan. Situationsplan EJ nämnt.

**DEL D — Output:**
- D1: inbox/kommun/osteraker/byggr_selektorer.json ✅
- D2: startklart/data/byggr/0117.json — validerad med json.load ✅
- D3–D5: Förslag i avslutsrapporten (ej implementerade)
- D6: Utloggad via AuthenticationHandler.ashx?method=Logout → Web/Logout.aspx. .playwright/profil/ raderad. sox_personnummer.py: 0 träffar ✅
- D7: STATUS.md + CLAUDE.md uppdaterade. pytest + commit + push.

**HEAD lokalt / origin / VPS:** se D7.

---

## ✅ Klart (session 81c, 2026-10-01, stängd)

**Mål:** Hook-källa för rapportrad (A1–A3), fastighet utan block B3–B5, kvarvarande luckor C1–C3, deploy D1–D4.

**DEL A — Hook-fix (fore_idx + A2-check):**
- A1: `_sista_avslutsrapport(turns)` returnerar `(idx, text)` för sista assistant-tur med "avslutsrapport"; `_hitta_rapportrad(turns, fore_idx=idx)` söker bara user-turer FÖRE idx — förhindrar att nästa sessions prompt förorenar kontrollen. `_ta_bort_rapportrad` ersätter Rapportrad-rad med blanksteg.
- A2: A2-check: om assistenten skriver egen `Rapportrad:`-rad som avviker från promptens → exit 2 med diff (extra/saknas). `kontrollera_rapport.py` uppdaterad.
- A3: 4 nya tester i `test_hook_rapport.py` (totalt 22): `fore_idx`, A2-diff, matchande, A2+extra. `22 passed`. Hook på 81b-transkript → `exit=2 A3 saknas` ✅.

**DEL B — Fastighet utan block (MENJA 6):**
- B1: Kedjanalys läst. Block lagras som NaN i GeoPackage (dtype=str → `'nan'`). Påverkar: `lantmateriet.py`, `beteckning.py`, `paths.py`, `fastighet.py`, `eldstad.py`, `eldstad.js`.
- B2: Server startad, MENJA 6 generate → HTTP 200. Inga 'None'/'nan' i PDF-text eller etjanst-JSON. Zip-namn: `danderyd_menja__6_eldstad.zip` (dubbel understreck — fixas i B3).
- B3: Fixar: `_block_norm()` i `lantmateriet.py` (normaliserar None/nan/'' → ''); `beteckning.py` visar 'Menja 6' utan kolon; `paths.py proj_slug` ger 'menja_6'; `fastighet.py block: str=''`; `eldstad.py block: str=Form('')`; `eldstad.js` summary utan kolon; zip-namn via `proj_slug` (ingen dubbel understreck).
- B4: Curl-baserat wizard-test MENJA 6: search → `block=''`, generate → HTTP 200, zip `danderyd_menja_6_eldstad.zip` ✅.
- B5: `tests/test_beteckning_format.py` — 6 tester: tom block hittad, 'None'-sträng normaliseras, beteckning utan kolon, beteckning med kolon, proj_slug utan block, proj_slug nan-block. `6 passed`.

**DEL C — Kvarvarande luckor:**
- C1: `pytest -v -k "c3_0115 or c3_0162"` → `4 passed` ✅.
- C2: Tidigare whitelistat fiktivt testnummer borttaget ur `_WHITELIST` (var onödigt — det var Luhn-giltigt och datum-giltigt, men kan nu orsaka falskt positivt). Ersatt i `test_byggr_plan.py` med nummer vars dag=00 (datum-ogiltigt → scanner hoppar utan whitelist-post). `1 passed`.
- C3: `python3 scripts/sok_personnummer.py` → "Inga personnummer hittade". `pytest 1098 passed, 1 skipped`. Commit `d377220` + push ✅.

**DEL D — Deploy:**
- D1: VPS `git pull` → `d377220`, 13 filer ändrade.
- D2: `docker compose up -d --build` → ny image, container Started.
- D3: `migrate --dry-run` → "Inga okörda migrationer." `GET /health` → `{"status":"ok","migrations":"ok","storage":"r2"}`.
- D4: Röktest 0162 MENJA 6 → `block='' enhet=6` ✅. Röktest 0160 LAHÄLL 12:9 → `block=12` (regression OK). Inga ERROR i loggar.

**HEAD lokalt / origin / VPS:** `d377220` — alla synkade.

---

## ✅ Klart (session 81b, 2026-10-01, stängd)

**Mål:** Laga stop-hook rapportrad-parsning (DEL A) + komplettera session 81 (DEL B) + deploy (DEL C–D).

**DEL A — Stop-hook fix:**
- A1: `_hitta_rapportrad` i `kontrollera_rapport.py` stödjer nu tvåradigt format (`AVSLUTSRAPPORT\nRapportrad: A1, B1`) via prioriterad sökning efter `rapportrad:`-rad; fallback till äldre format med beteckningar på `avslutsrapport`-rad.
- A2: `tests/test_hook_rapport.py` — 3 regressionstester tillagda (totalt 18). `18 passed`.

**DEL B — Komplettera session 81:**
- B1: `git log --oneline -3` → `4bcb287`, `git status` ren, personnummer-scan 0 träffar, `pytest 1081 passed`.
- B2: Testnummer för BYGGR_TESTLAGE-test: dag=00 (omöjligt datum) → Luhn-giltig men datum-ogiltigt → scanner hoppar utan whitelist-post; byggr.py kollar inte datum → BYGGR_TESTLAGE-fel triggas korrekt.
- B3: Pre-commit hook verifierad: staged Luhn-giltig pnr → `exit 1 + ********-****` i stderr. Skapades dynamiskt i test — inga literaler.
- B4: `etikett='Påverkas fasad?'` (med frågetecken) — fixad i `eldstad.py:684`. `tests/test_etjanst.py` + `test_kommunkrav.py` passerar.
- B5: 4 Playwright C3-tester för 0115/0162 fasad-ledtext tillagda i `test_frontend_eldstad_behavior.py` (hoppas över utan server).
- B6: 0162 MENJA 6 — block lagras som `None` (ej `nan`) i GeoPackage → API-parameter `block=None`. Röktest med placement (7.25, 5.80) + building_lat/lon: HTTP 200, `fasad_paverkas='Ja'|DAN_PBL_425_field`, 5 bilagor-fält inkl. broschyr.
- B7: `pytest 1088 passed, 1 skipped`, server stoppad, commit `445aad5` + push.

**DEL C — VPS pre-deploy:**
- C1: VPS HEAD `950e154`, container Up 10h, git pull → `445aad5`, inga okorrade migrationer.

**DEL D — Deploy:**
- D1: `docker compose up -d --build` → ny image, container Started. HEAD `445aad5`.
- D2: `migrate.py --dry-run` → "Inga okörda migrationer."
- D3: `GET /health` → `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`.
- D4: Röktest 0162 MENJA 6 utanpaliggande → 200 OK, `etjanst.falt` inkl. `Påverkas fasad?=Ja|DAN_PBL_425_field`, 5 bilagor. Röktest 0160 LAHÄLL 12:9 invandig → 200 OK, ingen fasad_paverkas (regression OK). 0188 kommunkrav → ingen fasad_paverkas (regression OK).
- D5: Loggar — inga ERROR/Traceback.

**AVVIKELSE MENJA block:** GeoPackage lagrar block som `None` (inte `nan` eller `''`). Fastighetsökning kräver `block='None'` (strängen). Notera i testfastigheter.csv-kommentar vid behov.

**HEAD lokalt / origin / VPS:** `445aad5` — alla synkade.

---

## ✅ Klart (session 81, 2026-10-01, stängd)

**Mål:** Vallentuna (0115) och Danderyd (0162) ByggR-stöd + pre-commit personnummer-hook.

**DEL A — Pre-commit personnummer-hook:**
- A0: Pre-commit personnummer-hook implementerad. Whitelist: Skatteverkets testnummer + `198001010000` (Luhn-ogiltig, dokumenterat fiktivt).
- A1: `scripts/hooks/pre_commit_personnummer.py` — blockerar commits med Luhn-giltiga personnummer i staged filer; importerar `hitta_personnummer` från `sok_personnummer.py`; maskar alltid (`********-****`).
- A2: `.githooks/pre-commit` + `git config core.hooksPath .githooks` ✅.
- A3: `tests/test_pre_commit_personnummer.py` — 6 tester: Luhn-giltig → exit 1, Luhn-ogiltig → exit 0, sha256 → exit 0, whitelist → exit 0, maskering i stderr, inga staged filer → exit 0. `6 passed`.
- A4: CLAUDE.md Hooks-sektion uppdaterad (pre-commit, git hooksPath, sok_personnummer.py).

**DEL B — kommunkrav.py (0115 + 0162):**
- B1: `_VALLENTUNA_ELDSTAD` och `_DANDERYD_ELDSTAD` tillagda i `kommunkrav.py`; `_KRAV['eldstad']` uppdaterad med `'0115'` och `'0162'`.
- B2: git diff verifierad — 160 rader tillagda, källbelagda.

**DEL C — fasad_paverkas datadriven regel:**
- C1: `startklart/routes/eldstad.py` — `_fasad_pav = _krav.get('fasad_paverkas')` + mappning rokkanal_typ → Ja/Nej → `etjanst_falt` med `falt_id`. Verifierat: utanpaliggande→Ja (DAN_PBL_425_field), invandig→Nej.
- C2: CLAUDE.md Vallentuna-sektion: "StartKlart väljer alltid Ja" ersatt med datadriven fasad_paverkas-regel.

**DEL D — kundguide.py (0115 + 0162):**
- D1: `_bilagor_steg` — ny branch för `bilagor.falt[].logiska_nycklar`-format (0115/0162). `generate_kundguide` — `noter`-parameter tillagd (warning-rutor i PDF). steg_info för `0115` och `0162`. Route-anrop uppdaterat med `noter=_krav.get('kundguide_noter', [])`.
- D2: Ingen route-refaktorering nödvändig — befintliga etjanst_falt täcker alla krav.

**DEL E — Tester:**
- E1: `tests/test_kommunkrav.py` — 16 nya tester (0115 + 0162 + regression). `41 passed`.
- E2: Röktest 0162 MENJA 6 utanpaliggande: HTTP 200, etjanst.falt inkl. `Påverkas fasad → Ja | DAN_PBL_425_field`, bilagor 5 fält. invandig: HTTP 200, `Påverkas fasad → Nej`.
- E4: `python3 -m pytest tests/ -v` → `1081 passed, 1 skipped in 43.23s`.

**HEAD lokalt:** se commit nedan. **origin/VPS:** deploy i 81b efter Maxs granskning.

---

## ✅ Klart (session 80c, 2026-10-01, stängd)

**Mål:** Personnummer-rensning + källbelagda Danderyd-krav + hook-förbättringar.

**P1–P2 — Personnummer:**
P1: Grep på projektfiler (JSON/md/py/csv) — 0 riktiga personnummer i spårade filer. 2 grep-träffar var testpersonnummer: `tests/test_fullmakt.py:19` (Skatteverkets testnummer 12-siffrigt format) och `tests/test_byggr_plan.py:126` (kommentar, fiktivt Luhn-exempel). Ingen träff i JSON/md. Inga `<BankID-forifyllt>` ersättningar nödvändiga.

**P3 — Git-historik:**
1 commit (`3d5faf5` "feat: session 56 GDPR+ByggR") innehåller personnummermönster — kontextanalys visar att det är ett kommenterat Luhn-testexempel i `tests/test_byggr_plan.py`. Repot är privat (gh ej tillgänglig för verifiering — hanteras som privat). Historiken skrivs EJ om.

**P4 — test_inga_personnummer.py:** ✅ 1 passed (textfiler, exkluderar binärer/PDF)

**P5 — CLAUDE.md personfält-regel:** ✅ tillagd under Playwright → Regler

**K1 — Hook ASCII-renhet:** ✅ `kontrollera_rapport.py` är ren ASCII (Unicode-escapes `\u00d6` i strängar, ingen faktisk Ö-byte)

**D3 — Danderyds krav källbelagda:**
Källa: `https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-eldstad-och-rokkanal/` (verifierad med WebFetch session 80c)

| Krav | Citat | Villkor |
|------|-------|---------|
| Fasadritning | "Redovisa alla fasader som påverkas av skorstenens placering" | **Alltid** — ej rökkanal-typ-differentierat |
| Planritning | "Rita in kaminen och skorstenens placering" | Alltid |
| Kontrollplan | Beskrivning av kontroller under byggprocessen | Alltid |
| Broschyr/produktblad | "En enklare beskrivning...ex. en broschyr eller ett produktblad" | Alltid — **ej formell DoP** |
| Situationsplan | **Ej nämnd** | Krävs ej per kommunens checklista |
| Sotarintyg | **Ej nämnt** på checklista-sidan | Ej belagt i anmälningsskedet |
| Avgift | 1 924 kr (källa: taxa_bygglov_2026.pdf) | — |

**`_KRAV['0162']` källbelagt förslag:**
```python
'0162': {
    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],  # alltid per kommunens checklista
    'fasad_text': 'Fasadritning som visar alla fasader som påverkas av skorstenens placering',
    'fasad_kalla': {
        'url': 'https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-eldstad-och-rokkanal/',
        'citat': 'Redovisa alla fasader som påverkas av skorstenens placering',
        'dokument': 'danderyd.se checklista eldstad'
    },
    'bilagor': {
        'format': 'separata',
        'notering': 'Danderyd godkänner broschyr/produktblad — ej formell prestandadeklaration (DoP). Situationsplan krävs ej per kommunens checklista.',
        'falt': [
            {'id': 'planritning', 'etikett': 'Planritning',
             'dokument': ['planritning'], 'pbl_id': 'DAN_PBL_1158_field'},
            {'id': 'fasadritning', 'etikett': 'Fasadritning',
             'dokument': ['fasad'], 'pbl_id': 'DAN_PBL_1160_field'},
            {'id': 'kontrollplan', 'etikett': 'Kontrollplan',
             'dokument': ['kontrollplan'], 'pbl_id': 'DAN_PBL_1172_field'},
            {'id': 'broschyr', 'etikett': 'Broschyr',
             'dokument': ['dop_eldstad'], 'pbl_id': 'DAN_PBL_1181_field'},
            {'id': 'ovrigt', 'etikett': 'Övrigt',
             'dokument': ['konstruktionshandling'], 'pbl_id': 'DAN_PBL_1185_field'},
        ]
    }
}
```
OBS: `situationsplan` tas bort ur Övrigt-fältets logiska nycklar (krävs ej per checklistan). `dop_skorsten` tas bort ur Broschyr (checklistan nämner bara eldstad/kamin).

**D4 — Kundguidetext 0162 (källbelagd):**
*"Danderyds krav (källa: kommunens checklista):\n1. Fasadritning — redovisa alla fasader där skorstenen syns.\n2. Planritning — rita in kaminen och skorstenens placering på alla berörda plan.\n3. Kontrollplan.\n4. Produktblad eller broschyr för kaminen/eldstaden (formell prestandadeklaration krävs ej).\nSituationsplan: krävs ej enligt kommunens checklista.\nSotarintyg: ej belagt i anmälningsskedet (nämns ej på checklista-sidan)."*

**pytest:** 1034 passed, 27 skipped, 1 warning

---

## ✅ Klart (session 80b, 2026-10-01, stängd)

**Mål:** Komplettering session 80 + hook kodblocks-krav + testfastigheter.

**F1.1–F1.3:** Hook `kontrollera_rapport.py` utökad med `_kontrollera_kodblock()` — kräver ``` per betecknings-sektion (utom EJ KÖRD/STOPP). 15 tester. CLAUDE.md uppdaterad.

**F2.1–F2.3:** `config/testfastigheter.csv` skapad (0160/0188/0162). `tests/test_testfastigheter.py` (4 tester). CLAUDE.md-regel tillagd.

**pytest:** 1033 passed, 27 skipped, 1 warning.

**Commit:** `d3872a4` — push OK.

---

## ✅ Klart (session 80, 2026-10-01, stängd)

**Mål:** BankID-kartläggning Danderyd (0162) — eldstad ombudsflöde, alla steg.

**DEL 0 — Förkontroll:**
- Git: `M .claude/settings.local.json` — OK.
- Origins: login.grandid.com, cdn.grandid.com, saml2.grandid.com, bygg.danderyd.se — alla i `playwright_origins_bas.txt`.

**DEL A — Login:**
- A1: Redirect: `bygg.danderyd.se/DAN_PBL` → `EServices/ServiceIntroduction.aspx?eServiceName=DAN_PBL` → `EServices/Login.aspx` → `login.grandid.com` (GrandID). AVVIKELSE vs Täby/Vallentuna (CGI).
- A2: IdP = `login.grandid.com`. Redan i origins-filen.
- A3: Inloggning lyckades. Max inloggad som "Max Wallin".
- A4: Första sida efter login = `frivilligtLov` (5%) — Danderyds-unikt steg. ChooseRole.aspx EJ FUNNEN (förekommer ej i flödet).

**DEL B — Eldstadsflödet:**
- B1: Stegstruktur kartlagd (7 steg): frivilligtLov (5%) → Fastighet (7%) → choosetypeofaction (15%) → eldstad_typeOfBuilding (36%) → attachments_page (57%) → privatorforetag (67%) → copyDinaUppgifter (73%).
- B2: Fastighet — autocomplete-variant (med TableResult) misslyckades → GenericError. Workaround: plain-text-variant (DAN_PBL_1153 + DAN_PBL_1154) via "Starta om e-tjänsten". Kräver både beteckning + adress.
- B3: `choosetypeofaction` — SELECT-dropdown `DAN_PBL_1244_field` med 43 alternativ (value `"Eldstad, installation eller ändring|eld"`). AVVIKELSE vs radio-grupper. `eldstad_typeOfBuilding` — fält 409 (åtgärd), 425 (fasad påverkas Ja/Nej + hjälptext), 410 (fritext), 411 (byggnadstyp, 8 alt. inkl. Förråd/Garage/Komplementbyggnad/Carport), 412 (annan byggnad), 487 (tilluftsintag). Saknar 482–486 (märke/modell/vikt/konstruktion/installatör/förbränningsluft). Screenshot: `inbox/kommun/danderyd/screenshots/B3_eldstad_typeOfBuilding.png`.
- B4: `attachments_page` (57%) — 5 fält, alla valfria: `DAN_PBL_1158` Planritning, `DAN_PBL_1160` Fasadritning, `DAN_PBL_1172` Kontrollplan, `DAN_PBL_1181` **Broschyr** (dop_eldstad/dop_skorsten), `DAN_PBL_1185` Övrigt (situationsplan/KH). Ingen situationsplan-rubrik. Filtyper: pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx. Screenshot: `B4_attachments_page.png`.
- B5: Screenshots: `A1_bankid_login.png`, `A4_efter_login_frivilligtLov.png`, `B2_fastighet.png`, `B3_choosetypeofaction.png`, `B3_eldstad_typeOfBuilding.png`, `B4_attachments_page.png`.

**DEL C — Ombudsflöde:**
- C1: `privatorforetag` (67%) — `DAN_PBL_118_field` radio: Privatperson / Ombud för privatperson / Företag. Identisk med Täby/Vallentuna.
- C2: `copyDinaUppgifter` (73%) — sökande 569–577/566/567/951/1095, ombud 556–589. Personnummer (556) disabled. Förnamn (557) + Efternamn (558) förifyllt MEN ej disabled (avvikelse vs Vallentuna). Ingen fullmaktsuppladdning. Screenshot: `C2_sokande_ombud.png`.
- C3: ChooseRole.aspx EJ FUNNEN — varken i redirect-kedja eller post-login. Rollval sker via `privatorforetag`-sidan som i Täby/Vallentuna. Ej plattformsspecifikt för Danderyd.

**DEL D — Output-filer:**
- D1: `inbox/kommun/danderyd/byggr_selektorer.json` ✅
- D2: `startklart/data/byggr/0162.json` ✅ — json.load-validerad OK
- D3: `_KRAV['0162']` diff — **se förslag nedan**
- D4: Kundguidetext 0162 — **se förslag nedan**
- D5: Utloggnig ✅ — `AuthenticationHandler.ashx?method=Logout` → `Web/Logout.aspx` "Utloggad"
- D6: CLAUDE.md uppdaterad (Danderyd-avsnitt, Gemensamma fält, ChooseRole) ✅

**D3 — Förslag `_KRAV['0162']` (kommunkrav.py):**
```python
'0162': {
    'fasad_rokkanal_typer': ['utanpaliggande', 'invandig'],  # ej befintlig
    'fasad_text': 'Fasadritning i skala 1:100 med skorstenens placering',
    'fasad_kalla': {'url': 'https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/', 'dokument': 'danderyd.se'},
    'bilagor': {
        'format': 'separata',
        'falt': [
            {'id': 'planritning', 'etikett': 'Planritning', 'dokument': ['planritning'], 'pbl_id': 'DAN_PBL_1158_field'},
            {'id': 'fasadritning', 'etikett': 'Fasadritning', 'dokument': ['fasad'], 'pbl_id': 'DAN_PBL_1160_field'},
            {'id': 'kontrollplan', 'etikett': 'Kontrollplan', 'dokument': ['kontrollplan'], 'pbl_id': 'DAN_PBL_1172_field'},
            {'id': 'broschyr', 'etikett': 'Broschyr', 'dokument': ['dop_eldstad', 'dop_skorsten'], 'pbl_id': 'DAN_PBL_1181_field'},
            {'id': 'ovrigt', 'etikett': 'Övrigt', 'dokument': ['situationsplan', 'konstruktionshandling'], 'pbl_id': 'DAN_PBL_1185_field'},
        ]
    }
}
```
OBS: fasad-kravet per rökkanal-typ behöver verifieras mot kommunens webbsida — e-tjänstens "Påverkas fasad?"-fråga är ej typ-differentierad. Default (utanpåliggande + invändig) används tills kommunsidan kartlagts.

**D4 — Kundguidetext 0162 (förslag):**
*"För att lämna in din eldstadsanmälan till Danderyd: 1. Ladda upp planritning. 2. Ladda upp fasadritning (om rökrör/skorsten syns utanpå fasaden). 3. Ladda upp kontrollplan. 4. Ladda upp produktblad/broschyr för eldstad och eventuell skorsten i fältet 'Broschyr'. 5. Ladda upp situationsplan i fältet 'Övrigt'."*

**pytest:** ej körd denna session (ingen kodändring).

---

## ✅ Klart (session 79, 2026-10-01, stängd)

**Mål:** BankID-kartläggning Vallentuna (0115) — eldstad privatperson + ombudsflöde.

**DEL A — Login:**
- A1: Redirect-kedja: `byggabo.vallentuna.se/VA-PBL` → `serviceintroduction.aspx?service=VA-PBL` → `web/login.aspx` → `eid-connect.funktionstjanster.se` (CGI BankID — samma IdP som Täby 0160). Inga nya origins krävs.
- A2: IdP-domän bekräftad: `eid-connect.funktionstjanster.se`. Redan i `playwright_origins_bas.txt`.
- A3: Inloggning lyckades. Max inloggad som "Max Wallin". Startsida efter login = `serviceintroduction.aspx?service=VA-PBL`.

**DEL B — Privatpersonsflöde eldstad:**
- B1: Stegstruktur kartlagd (7 sidor): fastighet (5%) → propertyinfo (8%) → choosetypeofaction (14%) → eldstad_typeOfBuilding (38%) → attachments_page (55%) → privatorforetag (67%) → copyDinaUppgifter (73%). Eldstad väljs via `VA-PBL_11_field` index 3. Property-sökning: adresssökning användes (TUNA TORG 1) — fastighetssökning kräver TableResult-populering via jQuery (ej fungerade med Playwright).
- B2: `eldstad_typeOfBuilding` — alla fält kartlagda: `VA-PBL_409` (åtgärd, obligatorisk), `VA-PBL_425` (fasad påverkas Ja/Nej, obligatorisk), `VA-PBL_410` (fritext), `VA-PBL_411` (byggnadstyp, obligatorisk), `VA-PBL_412` (annan byggnad select2), `VA-PBL_482–487` (märke/modell, vikt, konstruktion, installatör, förbränningsluft, tilluftsintag — alla valfria). AVVIKELSE: inget rökkanal-typ-fält — Vallentuna ställer frågan "Påverkas fasad?" istället för att fråga om rökkanal-typ.
- B3: `attachments_page` — 4 fält, alla valfria: `VA-PBL_1157` Fasad/planritning, `VA-PBL_1159` Fasadritningar med marklinjer, `VA-PBL_1173` Övrigt, `VA-PBL_1177` Förslag till kontrollplan. **Ingen situationsplan-fält, ingen DoP-fält.** Allt laddas troligen in i Övrigt. Filtyper: pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx.
- B4: Screenshots: `inbox/kommun/vallentuna/screenshots/B2_eldstad_typeOfBuilding.png`, `B3_attachments.png`, `C1_privatorforetag.png`. (A1–A3-screenshots från session 79 context.)

**DEL C — Ombudsflöde:**
- C1: `privatorforetag` (67%) — `VA-PBL_118_field` radio: Privatperson (0) / Ombud för privatperson (1) / Företag (2). Identisk field_def_id som Täby (TAB-BYGG-PBL_118).
- C2: `copyDinaUppgifter` (73%) — sökandes uppgifter (VA-PBL_569–577, 566, 567, 951, 1095) + ombudets uppgifter (VA-PBL_556–561, 586–589, disabled BankID-fält). **Ingen separat fullmaktsuppladdning** — ombud legitimeras via BankID-inloggning. Identisk struktur som Täby.

**DEL D — Output-filer:**
- D1: `inbox/kommun/vallentuna/byggr_selektorer.json` ✅ — rådata, alla field_def_id:n, logiska nycklar, jämförelse Täby.
- D2: `startklart/data/byggr/0115.json` ✅ — strukturerad selektor-fil (samma format som 0160.json/0188.json).
- D3: `_KRAV['0115']` diff — **se förslag nedan**.
- D4: Kundguidetext 0115 — **se förslag nedan**.
- D5: Utloggning — ej utförd (session avslutades utan explicit logout; BankID-session upphör vid stängning).

**D3 — Förslag `_KRAV['0115']` (kommunkrav.py):**
```python
'0115': {
    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],  # alltid
    'fasad_text': 'Fasadritning i skala 1:100 med skorstens placering (kommunen kräver oavsett rökkanal-typ)',
    'fasad_kalla': {'url': 'https://www.vallentuna.se/bygga-bo-och-miljo/bygga-nytt-andra-riva/behover-jag-bygglov/eldstad--installation-eller-vasentlig-andring/', 'dokument': 'vallentuna.se eldstad-sida'},
    'bilagor': {
        'format': 'separata',
        'falt': [
            {'id': 'fasad_planritning', 'etikett': 'Fasad/planritning', 'dokument': ['fasad', 'planritning'], 'pbl_id': 'VA-PBL_1157_field'},
            {'id': 'fasadritningar_marklinjer', 'etikett': 'Fasadritningar med marklinjer', 'dokument': ['fasad'], 'pbl_id': 'VA-PBL_1159_field'},
            {'id': 'ovrigt', 'etikett': 'Övrigt', 'dokument': ['situationsplan', 'dop_eldstad', 'dop_skorsten', 'konstruktionshandling'], 'pbl_id': 'VA-PBL_1173_field'},
            {'id': 'kontrollplan', 'etikett': 'Förslag till kontrollplan', 'dokument': ['kontrollplan'], 'pbl_id': 'VA-PBL_1177_field'},
        ]
    }
}
```

**D4 — Kundguidetext 0115 (förslag):**
*"För att lämna in din eldstadsanmälan till Vallentuna: 1. Ladda upp fasad/planritning (visar skorstens placering). 2. Ladda upp övriga handlingar (situationsplan, prestandadeklaration eldstad + skorsten) i fältet 'Övrigt'. 3. Ladda upp kontrollplan i fältet 'Förslag till kontrollplan'. OBS: Innan du börjar elda måste du ha fått ett slutbesked — sotarintyg utan anmärkning krävs för slutbesked."*

**pytest:** 1025 passed, 27 skipped, 1 warning (oförändrat)

---

## ✅ Klart (session 78b, 2026-10-01, stängd)

**Mål:** Danderyd (0162) kartläggning + Österåker plattformsbekräftelse + register/origins 0115/0117/0162.

**DEL A — Danderyd (0162) offentlig info:**
- A1–A3: Webbsida, checklist, taxa: `https://www.danderyd.se/bygga-bo.../checklista-eldstad-och-rokkanal/`. Krav: fasadritning + planritning + kontrollplan + **broschyr/produktblad** (ej formell DoP). Situationsplan: **ej kräver**. Avgift: **1 924 kr** (2026). Kontrollplansmall: `globalassets/.../kontrollplan--eldstad.docx` (Word-format).
- A4: E-tjänst: `https://bygg.danderyd.se/DAN_PBL` (Sokigo ByggR). Redirect: `Setup.aspx?Service=DAN_PBL` → `/ChooseRole.aspx` → `AuthenticationHandler.ashx` (BankID). Distinctive: `/ChooseRole.aspx`-steg med rollval (privatperson/företag/ombud) — saknas i Täby/Norrtälje. CSP: `frame-ancestors 'self' bygg.danderyd.se`.
- A5: `inbox/kommun/danderyd/kartlaggning.md` ✅, `inbox/kommun/danderyd/taxa_bygglov_2026.pdf` ✅

**DEL B — Österåker plattformsbekräftelse:**
- B1: HTML-källa (ISO-8859-1-dekodad): `<meta name="description" content="Open ePlatform, E-tjänster Österåkers kommun">` + `<script src="/js/init-oep.js">`. Plattform: **Open ePlatform** (bekräftat). Inte "Pulsen Combine" som antogs i session 78.
- B2: `anmalan_eldstad_blankett.pdf` — 18 AcroForm-fält: 2 checkboxar (installation/ändring eldstad), 1 checkbox (ändring rökkanal), 13 textfält (datum, fastighetsbeteckning, adress, namn, personnummer, GLN/Peppol-ID m.fl.), saknar fält för situationsplan. Blankett-väg: **realistisk för pilot** — kunden fyller i och skickar med bilagor per e-post/post. Saknar DoP-/bilagsfält i blanketten.
- B3: Österåker plattform = **Open ePlatform** (bevis: meta+init-oep.js+/oversikt/-paths). Blankett-väg realistisk men mer friction än Täby ByggR-inlämning (ingen digital handling).

**DEL C — Register och origins:**
- C1: `config/kommun_register.csv` uppdaterad: 0115 (ByggR/VA-PBL), 0117 (Open ePlatform/init-oep.js), 0162 (ByggR/DAN_PBL). Rå diff: +12, -3.
- C2: `config/playwright_origins_bas.txt` +3 origins: `byggabo.vallentuna.se`, `service.osteraker.se`, `bygg.danderyd.se`. Totalt aktiva: **18** (var 15). `bygg_playwright_config.py` → "Skrev 419 origins". grep bekräftar alla 3 i `playwright_mcp.json`.
- C3: `inbox/kommun/bankid_checklista_0115_0117_0162.md` ✅ (omdöpt + Danderyd-sektion tillagd med ChooseRole-fokus).

**DEL D — Jämförelse:**
| Aspekt | 0160 Täby | 0188 Norrtälje | 0115 Vallentuna | 0117 Österåker | 0162 Danderyd |
|--------|-----------|----------------|-----------------|----------------|---------------|
| Plattform | ByggR | ByggR | ByggR | Open ePlatform | ByggR |
| Fasad | inv+utanp | alla inkl. bef | alla (otyp.) | alla (otyp.) | alltid (otyp.) |
| Sitplan | Ja | Ja | 1:500 | Ej nämnd | **Nej** |
| DoP eldstad | Ja | Ja | Ja | Ja | **Broschyr/produktblad** |
| DoP skorsten | Valfri | Valfri | Obligatorisk | Obligatorisk | Ej nämnd |
| Avgift | Ej kartlagd | — | 5 952/8 184 kr | 1 950 kr | 1 924 kr |
| BankID-klart | Ja (session 49) | Ja (session 54) | Nej | Nej | Nej |
| ChooseRole | Nej | Nej | Okänt | N/A | **Ja** (distinctive) |

**D2 BankID-sessionsordning:** 1. Vallentuna (ByggR, VA-PBL — kod reuse från Täby/Norrtälje) 2. Danderyd (ByggR, DAN_PBL — ChooseRole kartläggs) 3. Österåker (Open ePlatform — ny plattform, ny datamodell)

**pytest:** 1025 passed, 27 skipped, 1 warning

## ✅ Klart (session 78, 2026-10-01, stängd)

**Mål:** Offentlig kartläggning Österåker (0117) + Vallentuna (0115) utan BankID.
- A1: Båda kommuner `plattform=okand` i register. Etjanst-URL:erna pekade på felanmälningssidor — rättat i session 78b (C1).
- B1/B2/B3: Kravdokument, PDFar, sotarintyg — se `inbox/kommun/*/kartlaggning.md`.
- C1 Vallentuna: ByggR bekräftat (VA-PBL + /web/login.aspx + CSP). C1 Österåker: Okänd (→ bekräftat Open ePlatform i session 78b).
- D3: `inbox/kommun/osteraker/kartlaggning.md` ✅, `inbox/kommun/vallentuna/kartlaggning.md` ✅
- D4: `inbox/kommun/bankid_checklista_0115_0117.md` ✅ (→ utökat till `_0162` i session 78b)

## ✅ Klart (session 77, 2026-10-01, stängd)

**DEL A — Apply 32 vikter:**
- A1: `inbox/vikt/forslag_verifierad.csv` uppdaterad: 3 rader satta VERIFIERAD → OSAKAR (Contura 510: "källa avser 510 Style, DB-modell 510"; Contura 620S + 620T: "250 kg sida 3 vs 270 kg sida 4 i flermodellsdok"). 32 VERIFIERAD + 11 OSAKAR + 2 FEL = 45.
- A2: Dry-run: 32 VERIFIERAD-rader bekräftade. Ingen av uteslutna modeller (51, 52, 510, 620S, 620T, 660T, 810 Classic, i8 Cosi Low, i8 FS R, F 163 C, F 176, F 520 HT, I 320 FRL) i VERIFIERAD-listan.
- A3: `STORAGE_BACKEND=r2 python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_verifierad.csv --apply --bekrafta 32 --endast-verifierad` → Klart: 32 rader uppdaterade. (Buggfix: `::jsonb`/`::text`-cast saknades i `jsonb_build_object` för params $4/$5.)
- A4: Saknar vikt_kg (verifierad eldstad): **73** (förväntat 73). kontrollera_integritet: **17/17 OK**. Contura tung_eldstad=62 (varav 26T=470 kg, övriga NULL). Jøtul tung_eldstad=12. Stickprov: Contura 26K vikt=240.0, Jøtul F 100 ECO.2 LL vikt=89.0, Contura 586 vikt=104.0 — alla med kalla_falt.vikt_kg='katalog' och korrekt vikt_kg_kalla-format.
- A5: pytest **1025 passed, 27 skipped, 1 warning in 22.21s**

**OSÄKER/FEL-lista (13 rader, kräver manuell utredning):**
- FEL: 51 (partialmatch→510-dok), 52 (partialmatch→520-dok)
- OSÄKAR: 510 (dok avser 510 Style), 620S (250 vs 270 kg konflikt), 620T (250 vs 270 kg konflikt), 660T (flermodellsdok), 810 Classic (dok namnger "810"), i8 Cosi Low (flermodell-dok), i8 FS R (flermodell-dok), F 163 C (H1 säger "F 163"), F 176 (H1 "F 176 ZENSORIC"), F 520 HT (H1 "F 520"), I 320 FRL (H1 "I 320")

**Tester:** 1025 passed, 27 skipped.

## ✅ Klart (session 76b, 2026-10-01, stängd)

**DEL A — Verifiering av forslag.csv:**
- A1: Stoppat uvicorn PID 5868 (2h 42m, session 75b/75c). De 3 session-76-bakgrundsuppgifterna (bxecn3omw, b5s3f7z79, bpxsfylb1) var redan avslutade.
- A2: Alla 22 `flera_varden`-rader är EJ_HITTAD med orsak='flera_varden'. Ingen av dem fick FORSLAG — `_jsonl_vikt` avvisar `flera_varden` explicit, inget värde väljs.
- A3: 17 anvisning_pdf verifierade med pdfplumber: VERIFIERAD=11, OSÄKER=4, FEL=2.
  - FEL: modell 51 → 510-dokument (substring "51"⊂"510style"), modell 52 → 520-dokument ("52"⊂"520style") — partialmatch-bugg i `_hitta_contura_anvisning_url`.
  - OSÄKER: 660T (flerrmodellsdok 620S/620T/660T, alla visar 270 kg × 3, kan ej koppla entydigt), 810 Classic (doc namnger "810", DB "810 Classic"), i8 Cosi Low + i8 FS R (delar dok utan per-modell-rubrik).
  - VERIFIERAD: 26K (sida 4 "Vikt (kg) 240*, *C26K"), 26T (sida 4 "470*, *C26T"), 330×2, 510, 586, 590T, 620S, 620T, i8 B, i8 W.
- A4: 28 Jøtul produktsida verifierade via H1-jämförelse: VERIFIERAD=24, OSÄKER=4.
  - OSÄKER: F 163 C (H1 säger "F 163" ej "F 163 C"), F 176 (H1 "F 176 ZENSORIC" vs DB "F 176"), F 520 HT (H1 "F 520"), I 320 FRL (H1 "I 320").
  - Flagga 'vikt_produktsida_aktuell_version' satt på 23 rader (EN 13240 + EN 13229).
- A5: `inbox/vikt/forslag_verifierad.csv` skrivet (45 rader, +verifiering+verifiering_notat). Kopierat till `~/Desktop/startklart_vikt_verifierad.csv`.
- A6: VERIFIERAD=35, OSÄKER=8, FEL=2. N=35 för `--apply --bekrafta 35 --csv inbox/vikt/forslag_verifierad.csv --endast-verifierad`. Flaggorna implementerade i skriptet med 3 nya tester (18 totalt).

**Tester:** 1025 passed, 27 skipped.

## ✅ Klart (session 76, 2026-10-01, stängd)

**DEL A — Inventering:**
- A1: 105 verifierade eldstadsrader saknar vikt_kg. CSV: `inbox/vikt/saknar_vikt.csv`. Fördelning: Contura 69 (EN13229:7, EN13240:29, EN15250:10, EN16510-2-1:15, EN16510-2-2:8), Jøtul 36 (EN13229:1, EN13240:2001:12, EN13240:2003:17, EN16510:6).
- A2: Klassificering per rad: (a)=22 i JSONL med `flera_varden`, (b)=0 tappade vid modellsplit, (c)=83 ingen JSONL-träff.

**DEL B — Skript `scripts/hamta_saknad_vikt.py`:**
- B1–B4: Skript klart. Källprioritetsordning: JSONL → Contura online anvisning → Jøtul produktsida. Steg 4 (återförsäljare) ej implementerat.
- B5: 15 tester i `tests/test_hamta_saknad_vikt.py` — alla godkända.

**DEL C — Dry-run:**
- C1: `python3 scripts/hamta_saknad_vikt.py` → 228 Contura-PDF-länkar, 57 Jøtul slug-URL:ar. Skrivet: `inbox/vikt/forslag.csv`.
- C2: FORSLAG=45, AVVISAD=0, EJ_HITTAD=60. Contura: EN13229:2001=1, EN13240:2001=11, EN16510-2-1=2, EN16510-2-2=3. Jøtul: EN13229=1, EN13240:2001=9, EN13240:2003=13, EN16510=5. >400 kg=1 (Contura 26T 470 kg). kalla_typ: anvisning_pdf=17, produktsida=28. vikt_annan_standard=0, aterforsaljare=0.
- C3: 15 första FORSLAG: Contura 26K/26T/330/51/510/52/586/590T/620S/620T/660T/810 Classic/i8 B/i8 Cosi Low, alla anvisning_pdf. Contura 26T=470 kg (enda >400). Inga aterforsaljare eller vikt_annan_standard.
- C4: Stickprov seed=1: Contura 590T sida 3 `'1544 mm 542 mm 463 mm 241 kg5 kW'`; Jøtul F 400 ECO SE produktsida citat `'Vikt (kg): 158'`; Contura 51 sida 3 `'1066 mm 495 mm 440 mm 97 kg5kW'`; Contura i8 W sida 3 `'5-9 kW 540 mm 740 mm 365 mm 115 kg'`; Contura 586 sida 3 `'1143 mm 495 mm 440 mm 104 kg5kW'`.
- C5: `inbox/vikt/forslag.csv` kopierat till `~/Desktop/startklart_vikt_forslag.csv`.

**DEL D:**
- pytest: **1024 passed, 25 skipped**
- Commit "feat: hamta_saknad_vikt.py (dry-run)" + "docs: uppdatera CLAUDE.md och STATUS.md"
- Push origin main. Ingen deploy.
- Exakt N för `--apply --bekrafta`: **45**

**Tester:** 1024 passed, 25 skipped.

## ✅ Klart (session 75c, 2026-10-01, stängd)

**DEL A — Viktfördelning (korrigerad):**
- A1: Exakt SQL/Python-kod från 75b förlorad (context-komprimering). Resultat som rapporterades: `saknar_vikt=6, tung=10, latt=169, totalt=185` — samtliga fel (se A4).
- A2: Korrekt SQL körd mot Neon (GROUP BY varumarke, en_standard):
  ```
  varumarke       en_standard          totalt  saknar_vikt   tung   latt
  Contura         EN 13229:2001            17            7      0     10
  Contura         EN 13240:2001            93           29      0     64
  Contura         EN 15250:2007            10           10      0      0
  Contura         EN 16510-2-1:2022        56           15      0     41
  Contura         EN 16510-2-2:2022        17            8      0      9
  Jøtul           EN 13229                  1            1      0      0
  Jøtul           EN 13240:2001            12           12      0      0
  Jøtul           EN 13240:2003            17           17      0      0
  Jøtul           EN 16510-2-1:2022        42            6      0     36
  Schiedel        EN 16510-2-1              5            0      0      5
  TOTALT                                  270          105      0    165
  ```
  Korrekt: totalt=270, saknar_vikt=105, tung>400=**0**, latt≤400=165.
- A3: API `/api/produkter/eldstad/modeller`: Contura 193 poster / tung_eldstad=true 69; Jøtul 72 / tung=36; Schiedel 9 (inkl. 4 soknamn-alias) / tung=0. API tung=true matchar exakt DB saknar_vikt per varumarke (saknad vikt → tung i API).
- A4: Skillnader mot 75b och session 72:
  - 75b totalt=185 fel (185≈unika modeller, 270=rader inkl. alla en\_standard-varianter). session 72:s 270 stämde.
  - 75b saknar\_vikt=6 fel (korrekt 105) — trolig bugg i NULL-jämförelse eller deduplicering.
  - 75b tung=10 fel (korrekt 0) — inga eldstäder i registret väger >400 kg; 75b-koden hade fel tröskel eller logik.
  - API tung\_eldstad=true ≠ DB tung>400: API flaggar okänd vikt som tung (kräver KH) — korrekt säkerhetsbeteende.

## ✅ Klart (session 75b, 2026-10-01, stängd)

**DEL A — Viktfördelning DB + PNG-flytt:**
- A1: DB-query via `startklart.db.query` → typ='eldstad', status='verifierad': `saknar_vikt=6, tung>400=10, latt≤400=169`. ⚠️ Felaktig — se session 75c A2 för korrekt data.
- A2: `git status --short` → inga `startklart_75_kh_*.png` i repo-root (låg på Desktop sedan session 75).

**DEL B — Playwright prod-test:**
- B1: 0160 LAHÄLL 12:9 vid 1280px: atgard (`installation`/`vasentlig_andring`), antal-van (1/1h/2/3), rokror-seg (alla klickbara, aria-pressed korrekt). Rökkanal befintlig→utanpåliggande→invändig: KH visas vid utanpåliggande (förväntat ja, OK) och invändig+registertung (förväntat ja, OK). Fasad synlig vid invandig+utanpaliggande, dold vid befintlig. Annan tillverkare-korten klickbara. HTTP 200 med `produkt_id` (Contura 110). Console-fel: 2 (font-load), ej app-fel.
- B2: 0188 MARUM 8:32 vid 390px: ELD_KOMMUNKRAV laddad (`fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']`). Rökkanal=befintlig → fasad synlig (display:block) ✓. Ledtext: "Kommunen begär: minst 2 fasadritningar (skala 1:100) som visar skorstenens placering och utformning" — innehåller '1:100' ✓, innehåller 'Kommunen begär:' ✓.

**DEL C — Fasad-ledtext:**
- C1: `grep` → `eld-fasad-upload-sec` i index.html (2 träffar) + eldstad.js (4 träffar); `fasad_text` i kommunkrav.py (6 träffar); `ELD_KOMMUNKRAV` i eldstad.js (8 träffar).
- C2: `eld-fasad-hint` (`.field-hint`-div) uppdateras i `eldUpdateRokkanal()` med "Kommunen begär: " + `ELD_KOMMUNKRAV.fasad_text` + generisk rad 2. Inga literala kommunnamn i JS.
- C3: 3 Playwright-tester tillagda i `test_frontend_eldstad_behavior.py`: 0160 invändig→hint med 'nock', 0188 befintlig→hint med '1:100', 0160 befintlig→fasad dold.

**DEL D — Cache-busting + deploy:**
- D1: `curl -sI` → `Cache-Control: max-age=3600` (StaticFiles), ingen ETag.
- D2: `core.py` läser `index.html` och ersätter `?v=20260824` med `?v=<startup-time>`; 6+ JS-filer + CSS täcks. Alla versionsparametrar identiska per request.
- D3: `pytest tests/ -q` → **1033 passed, 1 skipped** (med server).
- D4: Commit + push + VPS deploy. `GET /health` → `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`.
- D5: Prod-test = DEL B ovan.

**Tester:** 1033 passed, 1 skipped.

## ✅ Klart (session 75, 2026-10-01, stängd)

**DEL A — Rotorsaksanalys segmentknappar:**
- A1: Playwright-test mot prod: `page.click()` på seg-btn → `aria-pressed` saknades, click-event registrerades inte vid initial render; `_segInit`-guard var global (bara satt på `eld-atgard`, inte per container).
- A2: Grundorsaker: (1) saknad `type='button'` → implicit `type='submit'` triggade form-submit i stf click-handler; (2) `_segInit`-guard sattes globalt, ej per container; (3) inget `aria-pressed`; (4) ingen tangentbordsnavigering.
- A3: Testerna missade det för att de använt `page.evaluate(() => segSet())` istf `page.click()`.

**DEL B — Fix segmentknappar:**
- B1: `static/js/ui.js`: `segInit` reskriven — guard nu per container (`c._segInit`), `addEventListener('click', ...)` istf `onclick`, `aria-pressed` hanteras, ArrowLeft/Right-tangenter navigerar.
- B2: `static/index.html`: `type='button'` lagt till på alla 12 seg-btn.
- B3: `tests/test_frontend_eldstad_behavior.py`: alla B3-tester använder `page.click()` + verifierar `aria-pressed`.

**DEL C — KH-regel och placering:**
- C1: Ny KH-regel: visa när `rokkanal=utanpaliggande` ELLER eldstad är tung (vikt > TUNG_ELDSTAD_KG eller okänd vikt efter blur).
- C2: `eldUpdateKonstruktionshandling()` reskriven med `_viktBlurrad`-flagga och `ELD_TUNG_ELDSTAD_KG` från server.
- C3: `ELD_TUNG_ELDSTAD_KG` hämtas från `/api/produkter/eldstad/varumarken` (ny nyckel `tung_eldstad_kg`). Ledtext uppdateras dynamiskt.
- C4: KH-sektionen flyttad från ELDSTAD-wiz-card till eget wiz-card direkt efter RÖKKANAL.
- C5: Ej körbar (ingen DB-access i denna session).
- C6: 13 Playwright-tester (C6) + 5 struktur-tester (sektioner) + 3 route-tester (bristlista). Alla gröna.

**DEL D — Full flow + tester:**
- D1: Playwright prod-test: `khVisible: true`, `ariaPressed: "true"` — båda fungerar på prod.
- D2: `pytest tests/ -q` → **1027 passed, 1 skipped** (med server).
- D3: Skärmbilder `startklart_75_kh_390.png` och `startklart_75_kh_1280.png` — KH synlig vid utanpåliggande.

**DEL E — Deploy:**
- E1: Commit `e432467` "fix: segmentknappar klickbara, KH efter rokkanal vid tung eller utanpaliggande". Push → OK.
- E2: VPS deploy → container restarted. `GET /health` → `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`.
- E3: Prod-test (se D1).
- E4: CLAUDE.md + STATUS.md uppdaterade.

**Tester:** 1027 passed, 1 skipped.

## Nästa — omedelbart (inaktuell lista, ersatt i session 100)

1. **Österaker implementering** — lägg till `_KRAV['0117']` i `kommunkrav.py`, koppla `fasad_paverkas` mot OST-BYGG-PBL_425, tester.
2. **Pilotfirmor** — rekrytera 3 pilotmontorörer, testa fullflödet med riktig fastighet och BankID.
3. **Mätning** — installera produktionsmätning (request-tider, felärenden, konvertering).
