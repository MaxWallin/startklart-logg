# Session 542 — Kundmejlet i produktion: BILAGOR-listan matchar inte bilagorna + amnesrad. Pa main. Ingen deploy, inga riktiga mejl.

Underlag: output/korningar/536c/rapport.md (AFY (j) + Forslag 1, 2, 4). Rapportera under AGB, AGC, AGD, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

Fel i produktion (testmejl 536c till info@startklart.ai): texten listar '3_Fasadritning_1.pdf', '4_Fasadritning_2.json' (!) och DoP/kontrollplan som 5-7, men bilagorna heter 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf (samma som zip:en). Amnet blev 'Handlingar for anmalan — eldstad' i stallet for fastigheten (541-specen: 'Handlingar for anmalan — <fastighet>').

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. INGA RIKTIGA MEJL: MEJL_TRANSPORT=mock.
- Tillatna andringar: startklart/mejl/byggare.py, startklart/routes/mejl.py, scripts/svit_kundflode.txt, tests/test_mejl_kund_541.py, tests/test_mejl_kund_542.py (ny). Montorflodets mejl far inte andras: alla befintliga mejltester fran 541-rapporten ska vara grona utan andring. Faller ett annat befintligt test: STOPP.
- HELA SVITEN KORS INTE.

## AGB — rattning
Krav output/ko/536c/AVBRUTEN eller KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Hitta rotorsaken (urval/arcname i byggare.py vs. de filer kund_skicka faktiskt bifogar) och redovisa den med fil:rad.
2. Kundvagen: BILAGOR-listan byggs ur exakt de filer som bifogas (samma namn som i zip:en), i samma ordning; aldrig .json eller andra filer som inte bifogas. Faltnamnen (Situationsplan, Planritning, Fasadritning, Ovriga filtyper) som fore. Vid lank (> 4,8 MB) listas zip:ens filer.
3. Amnet i kundvagen: 'Handlingar for anmalan — <fastighetsbeteckning som i arendet, t.ex. Lahall 12:9>' (med a/a/o); saknas fastighet: 'Handlingar for anmalan'.
4. routes/mejl.py: ersatt _OUTPUT_DIR med config.OUTPUT_DIR overallt (kund_lankar, mock, run_dir), ta bort fallbacken fran 541b om den inte langre behovs; redovisa var filerna hamnar.
5. scripts/svit_kundflode.txt: lagg till tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py, tests/test_mejl_kund_542.py.
6. tests/test_mejl_kund_542.py: med lokal server KUNDFLODE=1 + MEJL_TRANSPORT=mock, ett riktigt generate via API (Lahall 12:9, Taby, NVI 3000, fasad, samma som e2e_prod_536c (g) men lokalt), sedan POST /api/mejl/kund/skicka: (a) varje filnamn i BILAGOR-texten finns bland bilagorna och tvartom (exakt mangd); (b) ingen '.json' i texten; (c) amnet innehaller fastigheten; (d) fall utan fasadritning: raden 'Fasadritning: saknas — kontakta den som skickade handlingarna' kvar. Skriv eml-texten till output/e2e_542/mejl.txt och citera den ORDAGRANT i rapporten (plus bilagelistan med storlek).
Kor test_mejl_kund_541.py, test_mejl_kund_542.py, test_mejl_kund_541_playwright.py och alla befintliga mejltester fran 541-rapporten + test_cacheversion_519. 0 failed, inga nya skipped.
Commit + push main.
Nyckelord: BILAGOR.

## AGC — dokument
STATUS.md '## Session 542 (2026-11-15) — Kundmejlet: bilagelistan och amnet' overst, 'Senast uppdaterad: 2026-11-15 (session 542)', Kanda rester: stryk BILAGOR-raden och _OUTPUT_DIR-raden om de ar losta; under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AGD — avslut
spegla_docs.py. Servern stoppad. granska.py --session 542 --bas <HEAD fran AGB, 40 tecken> sist; rapporten aven till output/korningar/542/rapport.md. Skriv ordet granska.
Nyckelord: granska.
