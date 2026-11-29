Session 619b — Testerna foljer 618:s Not 1-text. Bara testandring. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/619b_not1_tester.md (1202 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster. All korning via bash scripts/k.sh. Gren main. Bara filer under tests/ andras. Ingen deploy, inga mejl, inget mot servern, produktionen eller Neon. HELA SVITEN KORS INTE. Stoppa aldrig en server du inte startat. Nekas ett verktyg eller sparras en atgard av en hook: STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP. Las aldrig hemligheter. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_a_matt_562.py, och andra filer under tests/ BARA for asserts pa gammal Not 1-text (redovisa fil:rad)

Beteckningar:
AVT — ratta
AVU — prova och avslut

Nyckelord:
AVT: Not 1
AVU: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md. Skriv rapporten aven till output/korningar/619b/rapport.md.
Rapportrad: AVT, AVU
Sist i rapporten: HEAD main och origin/main, sedan raden SAMLAT.
