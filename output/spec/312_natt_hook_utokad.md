# Session 312 — Natt: hooken fangar aven mv, absoluta sokvagar och python -m som skriver i tests/. Pa grenen natt/2026-10-28. Ingen deploy.

Backlog (290 granskning, 2026-10-27): kommandosparren mot testskrivning (scripts/hooks/sparra_kommando.py, session 290) missar (1) mv till tests/, (2) absoluta sokvagar som /Users/max/StartKlart/tests/... vid omdirigering, tee, sed -i, cp, mv, (3) python3 -m <modul> som skriver i tests/ (kan inte avgoras sakert: sparra 'python3 -m' bara nar argumenten namner en fil under tests/ som inte ar pytest). Ingen produktkod (startklart/, static/, data/) andras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YW, YX, YY, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: nattsession — arbeta BARA pa grenen natt/2026-10-28 (git switch -c natt/2026-10-28 fran main), push bara grenen, aldrig main. Kor INTE hela sviten (den slar ut Macens webblasare); bara berorda testfiler: tests/test_hook*.py, tests/test_sparra*.py (de som finns) + nya + test_docs_storlek. Inget befintligt test andras, tas bort eller skippas. Inga Chrome-e2e.

## YW — gren och baslinje
Krav output/ko/311/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). git switch -c natt/2026-10-28. Baslinje enligt CLAUDE.md (grenlage godtas sedan 310). Visa med grep hur sparra_kommando.py kanner igen skrivning till tests/ i dag (funktion och monster). Skriv BASLINJE.

## YX — utoka sparren
1. Normalisera sokvagar: en sokvag som borjar med projektroten (absolut, aven via ~ eller $HOME) eller ./ behandlas som relativ fran roten innan den jamfors med tests/.
2. mv <kalla> <mal> dar mal ligger under tests/ (eller kalla under tests/, eftersom filen da forsvinner): sparras om filen inte star pa Tillatna-raden eller ar sessionens egen nya fil.
3. python/python3 -m <modul> med ett argument som ar en fil under tests/: sparras om modulen inte ar pytest och filen inte ar tillaten. python3 -m pytest ... tillats alltid.
4. Befintligt beteende i ovrigt oforandrat; meddelandet namner filen och regeln.
Nyckelord: absoluta.

## YY — tester och avslut
Nya tester i tests/test_hook_utokad_312.py: mv till otillaten testfil sparras; mv fran otillaten testfil sparras; absolut sokvag med '>' och 'sed -i' mot otillaten testfil sparras; samma mot tillaten fil tillats; python3 -m pytest tests/... tillats; python3 -m nagonmodul tests/x.py sparras; cat/grep med absolut sokvag tillats. Kor de berorda testfilerna (lista dem) + test_docs_storlek. docs/ref/ko.md: en rad om de nya fallen. Commit pa grenen med STATUS.md i SAMMA commit ('## ⏳ Session 312 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 312)'), STATUS.md under 20000 byte, rubrik 'feat(session312): ...'. git push -u origin natt/2026-10-28. main orord (visa git rev-parse main origin/main). Servern stoppad. granska.py --session 312 --bas <main-HEAD fran YW> sist; rapporten aven till output/korningar/312/rapport.md. Skriv aven output/natt/2026-10-28.md: vad som kordes, resultat, redo att sla ihop ja/nej. VPS: ej kontrollerad. Skriv ordet granska.
