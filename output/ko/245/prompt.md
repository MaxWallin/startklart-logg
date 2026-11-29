Session 245 — Nattens prio 1 dagtid på gren natt/2026-10-22: kön (AVBRUTEN, AVBRUTEN_KVOT), spärr av Monitor/ScheduleWakeup, specmallen. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/245_ko_sparrar_specmall.md (4326 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Arbeta på grenen natt/2026-10-22, push bara grenen, aldrig main. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen produktkod ändras. Bevakaren, vakten och launchd startas inte om och plistarna rörs inte. Inget befintligt test ändras, tas bort eller skippas. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
OT — baslinje och gren
OU — kön AVBRUTEN och AVBRUTEN_KVOT
OV — spärr av Monitor och ScheduleWakeup samt specmallen
OW — avslut

Nyckelord:
OT: BASLINJE
OU: AVBRUTEN_KVOT
OV: disallowedTools
OW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/245/rapport.md.
Rapportrad: OT, OU, OV, OW
Sist i rapporten: HEAD lokalt, grenen natt/2026-10-22 på origin och origin/main (VPS ej kontrollerad).
