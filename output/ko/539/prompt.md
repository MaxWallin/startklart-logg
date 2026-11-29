Session 539 — Klassa och åtgärda 23 fallna tester (8 filer) som stoppade deploy 536. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/539_tester_efter_536.md (3536 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rörs inte. Testfiler ändras bara enligt specen (fel klassat som avsiktlig ändring, Max-beslut angivet). HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_genomforing_410.py, tests/test_ingen_fraga_vid_yttervagg_332.py, tests/test_innervagg_etikett_361.py, tests/test_innervagg_klipp_480.py, tests/test_innervagg_server_356.py, tests/test_pdf_layout_370.py, tests/test_pil_innervagg_369.py, tests/test_rad_som_pil_367.py

Beteckningar:
AFE — klassning och rättning
AFF — dokument
AFG — avslut

Nyckelord:
AFE: REGRESSION
AFF: STATUS
AFG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/539/rapport.md.
Rapportrad: AFE, AFF, AFG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
