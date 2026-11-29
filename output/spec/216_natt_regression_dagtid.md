# Session 216 — Nattens prio 1 körs dagtid på grenen natt/2026-10-20: regression för alla fem kommuner (lokal server). Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20: nattens prio 1 körs dagtid. Allt arbete på grenen natt/2026-10-20, aldrig commit på main. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), inga anrop mot produktionssidan, mot Neon bara SELECT. Inga ändrade flöden, inga texter i produkten, data/byggr/*.json och kundguide_layout.py orörda. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under JZ, KA, KB, KC, exakt de och inga andra.

## JZ — baslinje och gren
Kräv output/ko/215/KLAR (finns den inte: STOPP, bara KC). git switch main, git pull --ff-only, HEAD = origin/main (visa hashen). git switch -c natt/2026-10-20 och git push -u origin natt/2026-10-20. Visa git branch --show-current. Skriv BASLINJE.

## KA — regressionsskript
Nytt scripts/regression_kommuner.py: kör scripts/e2e_prod.py mot den LOKALA servern (bas http://127.0.0.1:8000, aldrig produktionssidan; skriptet vägrar annan bas), rokkanal befintlig, sadeltak, standardvärden, för de fem kommunerna (0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6), en gång med KUNDFLODE=1 och en gång med KUNDFLODE=0 (servern startas om med bash scripts/k.sh bash scripts/server.sh stop|start mellan). Utdata output/regression/<datum>/<flode>/<kod>/ (guide_text.txt, resultatsida_text.txt, zip.txt). Jämförelse mot senaste tidigare katalog under output/regression/; finns ingen: skriv 'FORSTA KORNINGEN, referens skapad'. Skillnader som unified diff i output/regression/<datum>/diff.txt; datum, tider och slumpade id normaliseras bort (lista reglerna). Nya tester tests/test_regression_kommuner_216.py för normaliseringen och bas-spärren (ingen server behövs).
Nyckelord: regression.

## KB — körning
Kör regression_kommuner.py. Visa per flöde och kommun: OK/FEL, antal handlingar i zip.txt, antal sidor i guiden. Montörsflödet (KUNDFLODE=0) ska fungera som tidigare; fel där redovisas, rättas inte.
Nyckelord: KUNDFLODE.

## KC — avslut
Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Commit per beteckning på grenen, push av grenen. STATUS.md på grenen: '## ⏳ Session 216 (2026-10-20) — Regression fem kommuner (gren natt/2026-10-20, ej ihopslagen)' överst, 'Senast uppdaterad: 2026-10-20 (session 216)' i SAMMA commit; test_docs_storlek passerar. Ingen commit och ingen push på main. spegla_docs.py. Servern stoppad. granska.py --session 216 --bas <HEAD från JZ> sist, rapporten efter, även till output/korningar/216/rapport.md. 'VPS: ej kontrollerad (inga serverkommandon)'. Skriv ordet granska.
