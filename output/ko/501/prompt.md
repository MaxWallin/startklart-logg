Session 501 — Bygge: fasadritningen som två A3-blad med namnruta (Max 'Den ska vi ha', detaljer avgjorda av Claude enligt Max mandat). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/501_fasadritning_tva_blad.md (6514 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas, utom enligt raden Tillatna testandringar. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_fasadritning_y4.py, tests/test_fasadritning_z5.py, tests/test_fasadritning_aa.py, tests/test_skala_ritningar_409.py, tests/test_fasadlayout_449.py, tests/test_rattning_411.py, tests/test_not_layout_496b.py, tests/test_cc_samma_ui_pdf_496.py, tests/test_steg4_rader_414.py (bara layoutförväntan enligt specen); ny fil tests/test_fasadritning_tva_blad_501.py

Beteckningar:
ZL — baslinje
ZM — generatorn
ZN — tester
ZO — avslut

Nyckelord:
ZL: BASLINJE
ZM: namnruta
ZN: get_drawings
ZO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/501/rapport.md.
Rapportrad: ZL, ZM, ZN, ZO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
