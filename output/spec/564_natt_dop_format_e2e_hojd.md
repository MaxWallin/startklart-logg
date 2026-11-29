# 564 — Natt 2026-11-19: DoP-format i skript + e2e_prod --befintlig-hojd + förslag Playwright-fas i svit.sh

Nattsession (nattchatten 2026-11-19). Gren natt/2026-11-19, ALDRIG main. Ingen deploy, inga mejl, inga kommandon mot servern eller produktionen, ingen produktionskod (startklart/) ändras, inga ändrade testförväntningar, data/byggr, data/regler och docs/regler rörs inte. Hela sviten körs inte. Deploy 562d väntar i kön till efter 07:00 och kör från main: lämna arbetskopian på main när du är klar (AKH).

## AKD — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa).
2. git checkout main && git pull --ff-only. Redovisa HEAD (väntat cfa28be eller senare).
3. git checkout -b natt/2026-11-19 && git push -u origin natt/2026-11-19. Finns grenen redan: git checkout natt/2026-11-19. Hänger push: STOPP.
4. Kontrollera med git branch --show-current att du står på natt/2026-11-19 före varje commit.

## AKE — DoP-nummerformat i skripten (verktyg)
Bakgrund: backlog prio 3 (2026-11-11) 'DoP-nummerparsern: acceptera DOPSE-... (NVI) och 009-DOP-2018-06-04 (Schiedel)'; deploy 554/561c AVVIKELSE 'Schiedel PERMETER DoP-format' i integritetsskriptet.
1. Kartlägg: grep -rn -i -E 'dop_?nr|dop_?nummer|DOPSE|DoP-nummer|dop_sha256' scripts/ startklart/ tests/ | head -80. Läs output/korningar/561c/rapport.md och leta upp exakt varningsrad om PERMETER/DoP-format. Redovisa: vilket skript, vilken funktion, vilket mönster (regex) och vilka faktiska DoP-nummer i registret som inte matchar (läs bara; mot Neon bara SELECT, annars ur lokala filer).
2. Ändra BARA om parsern ligger i scripts/ och inte importeras av startklart/ (grep -rn '<modulnamn>' startklart/ = 0). Annars: ändra inget, skriv förslag i rapporten.
3. Ändringen: mönstret ska acceptera de faktiska nummer som hittades i 1 (citera dem ordagrant i rapporten). Gissa inte format som inte finns i data. Inget annat beteende ändras.
4. Nytt test (ny fil, inga befintliga ändras): tests/test_dop_format_564.py med de faktiska numren från 1 som ska godtas och minst två ogiltiga strängar ('', 'abc') som ska avvisas. Kör: bash scripts/k.sh python3 -m pytest tests/test_dop_format_564.py -q samt varje befintlig testfil som importerar skriptet (grep -ln '<modulnamn>' tests/).
5. Kör aldrig skript med skrivflagga eller som skriver till Neon.

## AKF — scripts/e2e_prod.py --befintlig-hojd (verktyg)
Bakgrund: backlog prio 2 (natt, 2026-11-06): e2e med befintlig skorsten går inte igenom efter 424 eftersom fältet befintlig_skorsten_hojd_over_tak_m inte fylls.
1. grep -n -E 'befintlig|argparse|add_argument' scripts/e2e_prod.py. Finns redan en flagga som fyller befintlig_skorsten_hojd_over_tak_m: ändra inget, redovisa rad.
2. Annars: lägg till valfri flagga --befintlig-hojd (float, meter, standard None). Fylls bara när flaggan anges och fältet finns i steget; utan flaggan är beteendet exakt som i dag. Selektorn hämtas ur static/ (grep -rn 'befintlig_skorsten_hojd_over_tak_m' static/), gissa inte.
3. Kontroll: bash scripts/k.sh python3 -m py_compile scripts/e2e_prod.py och bash scripts/k.sh python3 scripts/e2e_prod.py --help (får inte starta någon webbläsare eller nå produktionen). Kör ALDRIG e2e_prod.py mot någon adress.

## AKG — Förslag: Playwright-fas i svit.sh (ingen ändring)
Bakgrund: 557 visade 440/440 gröna isolerat; 355/362/463/475 faller bara i hela sviten.
1. Läs scripts/svit.sh. Skriv output/kartlaggning_564/svit_forslag.md: hur de fyra filerna kan köras i en egen seriell fas efter den parallella (exakt diff som förslag, inte applicerad), hur STOPP-reglerna (failed/errors/skipped/passed) räknas ihop över faserna, uppskattad tidskostnad (tider ur kartlaggning_557/resultat.md).
2. scripts/svit.sh ändras INTE i natt (deploy 562d kör den i morgon).

## AKH — Avslut
granska.py sist. Kör även bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q. Commit på natt/2026-11-19: 'Natt: DoP-format + e2e_prod --befintlig-hojd (564)' + push origin natt/2026-11-19. Ingen merge till main.
Därefter: git checkout main (arbetskopian ska stå på main, ren, HEAD = origin/main). Redovisa git branch --show-current och git status.
Rapport output/korningar/564/rapport.md. Sist: HEAD natt-grenen (git rev-parse natt/2026-11-19), origin/natt/2026-11-19 och origin/main (ska vara oförändrad, cfa28be eller senare).
