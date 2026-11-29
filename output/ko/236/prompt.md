Session 236 — Rivningsflödet: samma karta som eldstadsflödet (bort med OpenStreetMap). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/236_rivning_karta_som_eldstad.md (4291 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Återanvänd eldstadsflödets kod; ingen ny kartkälla. Inget befintligt test ändras, tas bort eller skippas. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
NI — baslinje och kartläggning
NJ — byte
NK — kontroll i webbläsaren
NL — avslut

Nyckelord:
NI: BASLINJE
NJ: openstreetmap
NK: skärmbild
NL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/236/rapport.md.
Rapportrad: NI, NJ, NK, NL
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
