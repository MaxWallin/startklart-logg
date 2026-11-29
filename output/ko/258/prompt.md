Session 258 — Rivningens pilotruta: ny sista mening och godkänd teständring. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/258_rivning_pilottext.md (3931 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Bara rivningens pilottext (eldstad.js eldKundflodeSidtexter) ändras. Stäng aldrig av TLS-verifiering. Radera inget. Inget annat befintligt test ändras, tas bort eller skippas. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Tillatna testandringar: tests/test_rivning_pilotruta_227.py::test_rv_pilot_info_visas_i_rivning_vid_kundflode (bara de två assert-raderna enligt specens QR, godkänt av Max 2026-10-23 18:20)

Beteckningar:
QQ — baslinje
QR — text och test
QS — avslut

Nyckelord:
QQ: BASLINJE
QR: BankID
QS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/258/rapport.md.
Rapportrad: QQ, QR, QS
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
