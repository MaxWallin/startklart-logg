Session 230 — Rivningsflödet: foton som eget steg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/rivning_fotosteg_230.md (3162 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras utom enligt raden Tillatna testandringar.
Tillatna testandringar: rivningsflödets tester som räknar antal steg eller stegens ordning (uppdatera till det nya steget); varje ändrad rad listas i rapporten
 Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. ScheduleWakeup får aldrig användas; sviten i en process med run_in_background och Monitor. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

VÄNTA PÅ SVITEN SÅ HÄR (Monitor och ScheduleWakeup avslutar den headless sessionen): starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_230.log 2>&1"' med Bash-verktygets run_in_background om hooken tillåter det, annars via Monitor; vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen, tills slutraden 'N passed' finns. Avsluta ALDRIG turen medan sviten kör. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP.

Beteckningar:
MK — baslinje
ML — eget steg
MM — kontroll
MN — avslut

Nyckelord:
MK: BASLINJE
ML: Bilder
MM: e2e_230
MN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/230/rapport.md.
Rapportrad: MK, ML, MM, MN
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
