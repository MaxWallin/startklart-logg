Session 567e — Ratta 10 fel fran deploy 565h. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Regelandring godkand: _kanda_forekomster

Specifikation: /Users/max/StartKlart/output/spec/567e_ratta_565h.md (3967 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken och .claude/ rors inte. I data/regler andras bara _sparrar/kanda_forekomster.json enligt specens punkt E; docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_hojdreglage_449.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_e2e_prod_194.py tests/test_rattning_411.py
Varje andrad testrad redovisas. I test_rattning_411.py bara test_valmat_valmning_skorsten_pa_takbel och bara om specens punkt C visar att det forutsatter gamla regeln. Ovriga testfiler andras inte, inga nya skip.

Beteckningar:
AMY — cacheversion, gamla reglaget, regelsparr
AMZ — ritning valmat, etiketter
ANA — tester
ANB — avslut

Nyckelord:
AMY: kanda_forekomster.json
AMZ: valmat
ANA: passed
ANB: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/567e/rapport.md.
Rapportrad: AMY, AMZ, ANA, ANB
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
