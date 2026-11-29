Session 264 — Små UI-justeringar enligt Max 2026-10-24 (punkt 1, 3, 5, 6, 7). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/264_ux_smafixar.md (4605 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Tillatna testandringar: testrader som kontrollerar just det gamla beteendet i specens punkter (Max Godkänns 2026-10-24 12:05), diff per fil i rapporten

Beteckningar:
RQ — baslinje
RR — sammanfattning och startsidan
RS — en rad på iPhone
RT — rökrörsdiameter
RU — avslut

Nyckelord:
RQ: BASLINJE
RR: Sammanfattning
RS: iPhone
RT: rokror
RU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/264/rapport.md.
Rapportrad: RQ, RR, RS, RT, RU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
