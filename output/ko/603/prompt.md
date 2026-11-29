Session 603 — Sparrhooken: tillatna testandringar slapps igenom och loggas; dod kod stadas. Ingen deploy. Max Godkanns 2026-11-22.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/603_sparrhook_tillatna.md (3238 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Starta egen server bara om ingen lyssnar, och stang den du startade. Stang aldrig av TLS-verifiering. Ingen inloggning i kommunernas e-tjanster, inga inskick. .claude/, data/regler (inkl. _sparrar) och docs/regler rors inte. I startklart/data/byggr rors inget. Bara scripts/hooks/sparra_kommando.py, scripts/granska.py och testfilerna i specen andras (Max Godkanns). HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_sparrhook_603.py, befintliga hooktester (bara det gamla kravet att behalla gammal text), och dod kod i tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_kundflode_installator.py, tests/test_montor_tilluft.py, tests/test_max_justeringar_273.py samt ovriga som ASI 2 hittar (bara dod kod, redovisa). Aktiva assert andras inte.

Beteckningar:
ASI — kartlagg
ASJ — hooken och granskningen
ASK — stada dod kod
ASL — avslut

Nyckelord:
ASI: sparra_kommando
ASJ: testandringar.md
ASK: if False
ASL: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/603/rapport.md.
Rapportrad: ASI, ASJ, ASK, ASL
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
