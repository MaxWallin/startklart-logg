# Session 258 — Rivningens pilotruta: ny sista mening (Max C) + godkänd ändring av ett befintligt test. Ingen deploy.

Max 2026-10-23: (C) Godkänns — rivningens pilotruta slutar med "Du gör anmälan själv i kommunens e-tjänst med eget BankID." i stället för meningen om ombud/installatör. 18:20: "1" = Godkänns — testet tests/test_rivning_pilotruta_227.py::test_rv_pilot_info_visas_i_rivning_vid_kundflode får ändras, eftersom det kräver att rivningens text är lika med eldstadens (257 stoppade korrekt på det). Eldstadens och startsidans pilotrutor ändras INTE. Kräver output/ko/257/KLAR.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under QQ, QR, QS, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken. Högst 60 rader per Write/Edit. Inget annat befintligt test än det som står under QR ändras, tas bort eller skippas. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## QQ — baslinje
Kräv output/ko/257/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## QR — text och test
static/js/eldstad.js eldKundflodeSidtexter: rivningens ruta (rv-pilot-info) får egen text = 'Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Du gör anmälan själv i kommunens e-tjänst med eget BankID.' (kopieras inte längre från eld-pilot-info; visas fortfarande bara vid kundflöde, classList.remove('hidden') kvar). Eldstadsrutan och startsidans ruta exakt som före.
Testet test_rv_pilot_info_visas_i_rivning_vid_kundflode: ENDA tillåtna ändring är de två raderna 'assert data['text'] == _MAX_TEXT' och 'assert data['text'] == data['kallan']' som ersätts med 'assert data['text'] == _RV_TEXT' och 'assert data['kallan'] == _MAX_TEXT' (ny konstant _RV_TEXT = texten ovan, i samma fil). Visa diffen för testfilen i sin helhet. Övriga tester i filen orörda. Nytt test i tests/test_rivning_pilottext_258.py: eldstadens ruta har fortfarande _MAX_TEXT vid kundflöde, startsidans ruta oförändrad mot före sessionen, rivningens text innehåller 'BankID' och inte 'installat'.
Skärmbild (Playwright channel='chrome' mot localhost, wait_until='domcontentloaded', mockad /api/mejl/status kundflode true): output/korningar/258/pilot_rivning.png och pilot_eldstad.png. Läs bilderna med Read och citera texten.
Nyckelord: BankID.

## QS — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_258.log 2>&1" > /dev/null 2>&1 & disown', vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 258 ...' överst, 'Senast uppdaterad: 2026-10-23 (session 258)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 258 --bas <HEAD från QQ> sist; rapporten även till output/korningar/258/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
