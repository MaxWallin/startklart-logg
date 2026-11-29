Session 235 — Rivningsflödet: Materialinventering som egen handling (PDF). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/235_materialinventering_rivning.md (4830 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte. Kommunernas krav (data/byggr/*.json) ändras inte. Inget befintligt test ändras, tas bort eller skippas. Inga nya fält i formuläret. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
NE — baslinje och kartläggning i koden
NF — PDF Materialinventering
NG — kontroll i webbläsaren
NH — avslut

Nyckelord:
NE: BASLINJE
NF: Materialinventering
NG: zip
NH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/235/rapport.md.
Rapportrad: NE, NF, NG, NH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
