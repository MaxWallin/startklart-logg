# Session 274 — Eldstad-kortet på startsidan får en flamma i stället för blixt, plus bevisbild för byggvalet ur 273. Ingen deploy.

Beslut av Max i chatten 2026-10-25: symbolen för Eldstad ändras från blixt till en modern eldflamma i samma stil som övriga symboler. Max valde förslag A (dubbel flamma med inre låga). Dessutom: 273:s bild efter_steg3_byggval_* visar steg 2, inte valrutorna — bevisbilden för den mindre komplementbyggnadssymbolen saknas.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under TI, TJ, TK, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md (session 273) och docs/ref/ko.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; nya tester i ny fil. Montörsflödet oförändrat. Använd aldrig ScheduleWakeup eller Monitor; hela sviten alltid med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md:s avslut är tillåten, ingen annan radering. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## TI — baslinje
Kräv output/ko/273/KLAR. git switch main, git pull --ff-only, HEAD = origin/main = 2532c69 (visa). Baslinje enligt CLAUDE.md. Bild FÖRE av startsidan (dator 1280x900 + iPhone 390x844) → output/korningar/274/fore_startsida_*.png. Skriv BASLINJE.

## TJ — flamma på Eldstad-kortet
I static/js/ui.js, PILOT_CARDS id 'eldstad': byt ikonens innehåll (polygon '13 2 3 14 12 14 11 22 21 10 12 10 13 2') mot exakt dessa två path-element, med samma svg-attribut som i dag (width/height 28, viewBox 0 0 24 24, fill none, stroke currentColor, stroke-width 1.8, stroke-linecap round, stroke-linejoin round):
path d='M12 22c-3.9 0-7-2.9-7-6.8 0-2.6 1.4-4.6 3-6.2.3 1.6 1.2 2.8 2.5 3.4C10 9 11.6 5.2 14.5 2c.2 3.6 1.7 5.6 3.1 7.5C18.6 10.9 19 12.6 19 15.2 19 19.1 15.9 22 12 22z'
path d='M12 22c-1.7 0-3-1.3-3-3 0-1.6 1-2.6 2.2-3.8.2 1 .8 1.6 1.5 1.9.2-1.2.8-2.3 1.6-3.1.6 1.3 1.7 2.6 1.7 4.6 0 1.9-1.6 3.4-4 3.4z'
Kategorin 'Installationer' (cat-grid, blixt) ändras inte. Om eldstadsflödet visar samma blixt någon annanstans (rubrik, guide, PDF) — redovisa, ändra inte. Nytt test tests/test_eldstad_flamma_274.py: Eldstad-kortet har båda path-elementen och inte blixt-polygonen; Installationer-kategorin oförändrad. Nyckelord: flamma.

## TK — avslut
Bilder EFTER: startsidan dator + iPhone → output/korningar/274/efter_startsida_*.png. Bevisbild för 273 TD: rivning 0162 MENJA 6 (två byggnader på tomten), steget med valrutorna 'Vilken byggnad på fastigheten ska rivas?' synligt i bild, dator + iPhone → output/korningar/274/byggval_rivning_*.png; samma för eldstad steg 3 (#eld-byggval synligt, scrolla dit) → output/korningar/274/byggval_eldstad_*.png. Läs alla bilder och beskriv (flamman, komplementbyggnadens symbol mindre än småhusets). Visar en bild fel vy: ta om den. Hela sviten mot nystartad server, mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 274 ...' överst, 'Senast uppdaterad: 2026-10-25 (session 274)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 274 --bas <HEAD från TI> sist; rapporten även till output/korningar/274/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
