# Session 512 — Kartlaggning (bara lasning, lokalt): kommer prestandadeklarationen (DoP) for varje NVI-skorsten med i handlingarna? Pa main. Ingen deploy, ingen andring i startklart/ eller static/.

Max 2026-11-12 19:40: 'Säkerställ att energideklarationerna för alla nvi-skorstenar finns med i handlingarna.' (Claude tolkar: prestandadeklarationerna/DoP.) Neon: NVI 3000 T450 och NVI 3000 T450 Combi 'verifierad' med DoP-PDF i R2 (490b/490f); NVI 2000 T450, T450 Combi, T600 och Bastu 3000 'kandidat' utan DoP-PDF (507; ska enligt fast regel inte na kunden). Produktionens e2e (508b) valde ingen skorstensprodukt, sa det ar okant om skorstens-DoP:en hamnar i zip:en.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ABL, ABM, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash. Mot Neon bara SELECT, mot R2 bara lasning (head/get). Inget mot produktionen, inga mejl. Inga andringar i startklart/, static/, data/, tests/ (bara output/ och docs/ref).
- Lokal server (scripts/server.sh) i bada lagena: KUNDFLODE=1 och standard (montor).

## ABL — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. SELECT alla NVI-rader (id, modell, status, rokror_diameter_mm, dop_nummer, dokument-rad med storage_key/sha256). Tabell.
2. Kod: hur valjs skorstensprodukt i eldstadsflodet (falt-id, route, payload), och var laggs skorstens-DoP i zip:en (routes/eldstad.py _plan_zip_entries, data/byggr/<kod>.json dop_skorsten.niva per pilotkommun, upload.py)? Citera rader (fil:rad).
3. Prov lokalt: for NVI 3000 T450 och NVI 3000 T450 Combi, per pilotkommun (0160, 0188, 0162, 0117, 0115) i bada lagena: generera handlingarna (som e2e_prod_508b/kor.py men mot localhost, med skorstenen vald enligt punkt 2, rokkanal ny skorsten). Visa zip-medlemmarna; finns skorstens-DoP-PDF:en, ar sha256 lika med R2-dokumentet, och star den i kundguidens uppladdningstabell och resultatsidans lista? Tabell kommun x lage x modell -> med/inte med + filnamn.
4. Kandidat-raderna: bekrafta att de inte kan valjas (lista/sok) i nagot lage.
5. Om DoP saknas i nagot fall: orsak (fil:rad) och forslag till rattning (ingen rattning har).
Spara resultatet i output/korningar/512/resultat.md (hogst 60 rader + tabeller).
Nyckelord: prestandadeklaration.

## ABM — avslut
Ingen STATUS-andring kravs utover en rad '## Session 512 (2026-11-12) — Kartlaggning NVI-DoP i handlingarna' overst med 'Senast uppdaterad: 2026-11-12 (session 512)', under 20000 byte; test_docs_storlek. Commit (output/docs undantaget enligt .gitignore) + push main. spegla_docs.py. Servern stoppad. granska.py --session 512 --bas <HEAD fran ABL, 40 tecken> sist; rapporten aven till output/korningar/512/rapport.md. Skriv ordet granska.
Nyckelord: granska.
