# Session 272 — Rättning efter 267: klartext i rutan 'Vald byggnad att riva' och tom karta på iPhone. Ingen deploy.

Fynd i output/korningar/267/efter_rivning_karta_iphone.png: (1) rutan 'Vald byggnad att riva' visar rå text från Lantmäteriet 'Komplementbyggnad; — Byggnadsarea (BYA): ca 39 m²' (och 'Bostad;Småhus friliggande' i 263:s bild) — ska använda samma klartext som valrutorna (byggvalRubrik i static/js/byggval.js: 'Komplementbyggnad', 'Friliggande småhus'); (2) kartan under valrutorna är en tom grå yta utan fastighetsgräns och byggnader på iPhone 390x844 (dator-bilden och 263:s mobilbild visade kartan). Text inom godkänd riktning (Max punkt 9) och rättning av fel.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under SZ, TA, TB, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md (session 267) och docs/ref/ko.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; nya tester i ny fil. Bakgrund/byggnadsstil i kartan (263/268) oförändrade. Montörsflödet oförändrat. Använd aldrig ScheduleWakeup eller Monitor; hela sviten alltid med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## SZ — baslinje
Kräv output/ko/267/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## TA — klartext och karta på iPhone
(1) 'Vald byggnad att riva' (och motsvarande text i eldstadsflödet om den finns) använder byggvalRubrik(andamal) — en funktion, ingen kopia. (2) Reproducera den tomma kartan på iPhone 390x844 (rivning 0162 MENJA 6, steg 2, efter att valrutorna renderats): mät #rv-map storlek, antal .leaflet-interactive-element och om map.invalidateSize() körs efter att rutorna lagts in ovanför kartan. Rätta orsaken (t.ex. invalidateSize/fitBounds efter render) i produktkoden. Bilder före/efter iPhone + dator → output/korningar/272/; läs dem och beskriv (fastighetsgräns + byggnader syns, texten i klartext). Nytt test i tests/test_byggval_272.py (klartext i vald-rutan; kartan har polygoner på 390 px). Nyckelord: klartext.

## TB — avslut
Hela sviten mot nystartad server, mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 272 ...' överst, 'Senast uppdaterad: 2026-10-25 (session 272)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 272 --bas <HEAD från SZ> sist; rapporten även till output/korningar/272/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
