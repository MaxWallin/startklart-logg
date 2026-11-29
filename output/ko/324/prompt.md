Session 324 — Gamla väggvarningsrutan dold i kundflödet (KUNDFLODE=1), dagtid på main
Loggkrav: ja
Tillatna testandringar: tests/test_steg3_nara_yttervagg.py, tests/test_planritning_rum_ui_316.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/324_dolj_gammal_vaggruta.md (3427 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras utom de två testen i specens Tillåtna teständringar. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Montörsflödet oförändrat. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
AQ — ändring
AR — avslut

Nyckelord:
AQ: BASLINJE
AR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/324/rapport.md.
Rapportrad: AQ, AR
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
