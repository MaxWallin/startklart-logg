# Session 518 — Data: NVI 3000-namnen som pa tillverkarens DoP. 'NVI 3000 T450' -> 'NVI 3000' (Max B-NVI-namn Godkanns 2026-11-13 08:35) och 'NVI 3000 T450 Combi' -> 'NVI 3000 Combi' (Max B-NVI-Combi). Skrivning mot Neon = produktion direkt (visningsnamnet = produkt.modell); ingen koddeploy.

Underlag: output/kartlaggning_517/resultat.md (las hela). DoP file/119 rubrik 'PRESTANDADEKLARATION NVI 3000' (sha256 106d6639...), file/117 'PRESTANDADEKLARATION NVI 3000 Combi' (sha256 aebf97b9...). Id: 5d2268ef-2d06-467a-b86d-269decc8b6a1 (T450), d9236cd2-7653-43ee-a8f5-d73ff740532b (Combi).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ACL, ACM, ACN, exakt de och inga andra.

## Regler
- Som output/spec/490e_deploy_data_nvi_diameter.md ## Regler (las den och 490d som den hanvisar till). ALDRIG 'cd' i Bash, aldrig git stash. Skrivning mot Neon bara med kommandot under ACM i prompten, en gang. Bara kolumnen modell for exakt de 2 id:na; specs, status, dokument, R2 orords. Ingen kod i startklart/ eller static/.
- Tillatna testandringar (Max B-NVI-namn/B-NVI-Combi 2026-11-13): bara byte av strangen 'NVI 3000 T450 Combi' -> 'NVI 3000 Combi' och 'NVI 3000 T450' -> 'NVI 3000' (Combi forst) i tests/test_satt_kandidat_490c.py, tests/test_nvi_diameter_490e.py, tests/test_skriv_dop_489.py, tests/test_skorstenar_ofiltrerade_500.py, tests/test_skorstenslista_ofiltrerad_512.py — inget annat. Samma byte i scripts/satt_kandidat_490c.py, scripts/e2e_512b_nvi_dop.py, scripts/skriv_dop_489.py, scripts/nvi_diameter_490e.py. Ny fil scripts/nvi_namn_518.py + tests/test_nvi_namn_518.py.

## ACL — baslinje, skript, torrkorning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). SELECT alla skorstenar (id, modell, status, specs) -> output/korningar/518/fore.json; de 2 id:na ska ha modell exakt enligt ovan, annars STOPP. grep -rn 'NVI 3000 T450' startklart/ static/ data/: 0 traffar, annars STOPP. Nytt skript scripts/nvi_namn_518.py: --dry-run standard (visar fore/efter per id); --apply kraver --bekrafta 2, exakt 2 traffar med WHERE id = ... AND modell = <gammalt>, en transaktion, rowcount 1 per rad; --aterstall laser fore.json och satter tillbaka modell for de 2 id:na. Test med fejkade rader. Gor strangbytena i tester och skript (sed med Combi forst; visa git diff --stat och att bara de namngivna raderna andrats). Kor de 5 testfilerna + test_nvi_namn_518 + test_docs_storlek (500/512 med lokal server KUNDFLODE=1 dar de kraver det; de som laser Neon-namnet faller fore ACM — redovisa vilka och kor dem igen i ACM). --dry-run: exakt 2. Commit + push (tester, skript). Skriv BASLINJE.
Nyckelord: BASLINJE.

## ACM — skrivning och kontroll
Kor kommandot under ACM i prompten (ordagrant, en gang). SELECT: de 2 id:na har nya namn, ovriga skorstenar diff 0 mot fore.json. kontrollera_integritet.py (redovisa, inga nya FEL). Kor de 5 testfilerna igen: 0 failed. Produktion med requests (pilotkod ur lokal_hemligt/pilotkod_e2e.txt, visas aldrig): GET /api/produkter/skorsten/modeller?varumarke=NVI -> exakt 'NVI 3000' och 'NVI 3000 Combi', has_dop true; generate som e2e_prod_515 (g) med sk_produkt_id = T450-id: zip har *_Prestandadeklaration_skorsten.pdf sha256 106d6639... och kundguiden namner 'NVI 3000'. Script under output/e2e_prod_518/.
Nyckelord: NVI 3000 Combi.

## ACN — avslut
docs/ref/rokror_dop_tackning.md rad 'Andrat 2026-11-13 (session 518): NVI 3000 T450 -> NVI 3000, NVI 3000 T450 Combi -> NVI 3000 Combi (DoP-rubrikerna), Max 2026-11-13'. STATUS.md '## Session 518 (2026-11-13) — NVI 3000-namn som DoP' overst, 'Senast uppdaterad: 2026-11-13 (session 518)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. granska.py --session 518 --bas <HEAD fran ACL> sist; rapporten aven till output/korningar/518/rapport.md. Skriv ordet granska.
Nyckelord: granska.
