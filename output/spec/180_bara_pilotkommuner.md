# Session 180 — Bara pilotkommunerna i kommunlistan (eldstadsflödet)

Max 2026-10-17 kväll: 'Ta även bort alla kommuner som inte ingår i piloten från listan.' Pilotkommunerna är de fem som är uppsatta: Täby 0160, Norrtälje 0188, Vallentuna 0115, Österåker 0117, Danderyd 0162. Claudes beslut inom Max riktning. Körs på main efter 179. Ingen deploy (kräver Max), inga mejl, mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under ES, ET, EU, exakt de och inga andra.

## ES — baslinje
Hela sviten med bash scripts/k.sh. Skriv BASLINJE (antal ska vara lika med efter 179).

## ET — kommunlistan
- Kommunvalet i eldstadsflödet (select eld-kommun i static/index.html, fylls från static/js/kommuner.js) visar bara de fem pilotkommunerna, i bokstavsordning: Danderyd, Norrtälje, Täby, Vallentuna, Österåker. Gäller både kundflödet (KUNDFLODE=1) och montörsflödet.
- Lös det med en lista PILOTKOMMUNER = ['0160','0188','0115','0117','0162'] (en plats i koden, t.ex. i kommuner.js) som filtrerar vad eldstadsflödet visar. KOMMUNER och KOMMUN_KOD i övrigt orörda så att andra flöden (attefall, rivning, solceller) inte går sönder. Ta inte bort data/byggr-filer eller kommunkrav.
- Servern: POST /api/generate/eldstad och /api/eldstad/fasad_forhandsvisning med en kommun_kod utanför PILOTKOMMUNER ger 422 med texten 'StartKlart finns i piloten bara för Danderyd, Norrtälje, Täby, Vallentuna och Österåker.' (samma lista i Python, en plats, t.ex. startklart/rules/kommunkrav.py eller config.py).
- Om en vald kommun från en sparad/återställd session inte finns i listan: välj ingen kommun (tomt val) i stället för att krascha.
- Tester (ny fil): listan i eldstadsflödet har exakt fem alternativ i rätt ordning (Playwright, KUNDFLODE=1 och KUNDFLODE=0), generate med 0180 (Stockholm) ger 422 med texten ovan, generate med 0160 fungerar som förut. Inget befintligt test ändras; faller ett befintligt test för att det använder en icke-pilotkommun i eldstadsflödet: STOPP och redovisa, ändra inte testet.
Nyckelord: PILOTKOMMUNER.

## EU — svit och avslut
- Hela sviten: inga nya fel, inget befintligt test ändrat.
- Kör scripts/e2e_167.py lokalt (KUNDFLODE=1, Täby): Handlingar nås. Skärmbild av kommunvalet öppet: output/e2e_180/kommunval.png; öppna med Read och beskriv.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 180 överst, ej deployad.
- spegla_docs.py. Servern stoppad. granska.py --session 180 sist, rapporten efter. Skriv ordet granska.
