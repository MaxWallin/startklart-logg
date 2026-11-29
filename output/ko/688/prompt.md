Session 688 - Kontrollerat larmtest i produktion (ingen Deploy, ingen kodandring): ETT testlarm till LARM_MEJL_TILL. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/688_larmtest_produktion.md (1393 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/687/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, ingen commit behovs, ingen git pull/push, ingen deploy, ingen docker compose up/build/restart. Mot servern kors bara kommandona nedan, ordagrant, vid sin beteckning. BGG-kommandot kors EXAKT EN GANG. Stang aldrig av TLS-verifiering. E-postadresser, pilotkoder, IP-adresser och hemligheter skrivs aldrig ut (LARM_MEJL_TILL- och CF_EMAIL_TOKEN-vardena lases aldrig och visas aldrig). Ingen webblasare mot produktionen. Fel: redovisa, ratta inte. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Aldrig git stash. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Avsluta utan fragor.

Kommandon mot servern:
BGF (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
BGG (EN gang):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 -c "import logging; logging.basicConfig(level=logging.INFO); from startklart.skydd import larm; larm._skicka(\"TEST-688\", \"test\", 0, 0, 0); print(\"anrop=klart\")" 2>&1 | sed -E "s/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/<adress>/g"'
Kontroll efter BGG:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'

Beteckningar:
BGF - forkontroll
BGG - testlarm
BGH - avslut

Nyckelord:
BGF: forkontroll
BGG: testlarm
BGH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/688/rapport.md.
Rapportrad: BGF, BGG, BGH
Sist i rapporten: HEAD lokalt, origin/main (lokalt git, ingen extra ssh).
