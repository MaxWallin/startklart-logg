# Session 392 — Deploy av data: rokror 150 mm for 37 Contura med entydigt stosmatt 150 (session 391). Godkand av Max i chatten 2026-11-04 (fraga 10 'Godkanns').

Underlag: output/spec/391_kartlaggning_resultat.md och output/kartlaggning_391/contura_68.csv. Claude granskade citaten: bara 37 av sessionens G1 ar entydiga; id-listan ar output/kartlaggning_391/g1_klar_ids.txt (37 rader). De 11 osakra (110, 130, i1, i2, 510/556 TL Style), G2 och G4 rors INTE. Skrivning i produktionsdatabasen: exakt 37 rader, bara specs.rokror_diameter_mm = 150, specs.kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04 (stos enligt anvisning)' och flaggan endast_ytterdiameter bort ur specs.flaggor om den finns (ovriga flaggor kvar). Ingen deploy av kod, inga mejl, inga kommandon mot servern.

Las om den har filen efter varje kontextsammanfattning. Rapportera under JG, JH, JI, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och scripts/skriv_rokror_388.py (mall) forst. All korning via bash scripts/k.sh. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under JH i prompten, en gang. Inga befintliga tester andras. Ingen testsvit, ingen UI-andring, inga mejl, inga kommandon mot servern. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## JG — baslinje, skript och torrkorning
Krav output/ko/391/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. Spara specs for alla 192 verifierade Contura till output/korningar/392/fore.json. Nytt skript scripts/skriv_rokror_392.py: laser id-listan (37), WHERE id = ANY(...) AND varumarke = 'Contura' AND NOT (specs ? 'rokror_diameter_mm'); --dry-run standard (per rad id | modell | fore | efter), --apply kraver --bekrafta 37 och att antalet traffar ar exakt 37, en transaktion, rowcount 1 per rad. Nya tester i tests/test_skriv_rokror_392.py (fejkade rader). Kor dem + test_docs_storlek. Kor --dry-run: exakt 37, alla modeller ska finnas i CSV:n med grupp G1 och citat med '150'; annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## JH — skrivning och kontroll
Kor kommandot under JH i prompten (ordagrant, en gang). SELECT efterat: Contura med rokror_diameter_mm per kalla (ska vara 124 'Contura 2026-11-04' + 37 'Contura 2026-11-04 (stos enligt anvisning)' = 161 av 192); de 31 ovriga oforandrade mot fore.json (diff per id = 0); Jotul oforandrad. python3 scripts/kontrollera_integritet.py (redovisa). Aterstallningsskript output/korningar/392/aterstall.py (bara --dry-run, ska visa 37).
Nyckelord: rokror_diameter_mm.

## JI — avslut
docs/ref/rokror_dop_tackning.md: rad 'Inlast 2026-11-04 (session 392): 37 Contura 150 mm, stos enligt anvisning (session 391), Max fraga 10'. STATUS.md '## Session 392 (2026-11-04) — 37 Contura rökrör 150 mm' overst, 'Senast uppdaterad: 2026-11-04 (session 392)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 392 --bas <HEAD fran JG, alla 40 tecken> sist; rapporten aven till output/korningar/392/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
