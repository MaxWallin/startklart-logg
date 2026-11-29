Session 254 — Stabilisera instabila tester (väntan, inte förväntan). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/254_instabila_tester.md (3745 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen produktkod ändras. Stäng aldrig av TLS-verifiering. Radera inget. Inget test tas bort eller skippas; förväntningar och assertions ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Tillatna testandringar: tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar och tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej och tests/test_server_sh.py::test_stop_frigor_porten och tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad och test_andrad_kundinfo_aktiverar_knappen (bara väntan och isolering, godkänt av Max 2026-10-23 13:20)

Beteckningar:
QB — baslinje och orsaker
QC — stabilisering
QD — avslut

Nyckelord:
QB: BASLINJE
QC: 10/10
QD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/254/rapport.md.
Rapportrad: QB, QC, QD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
