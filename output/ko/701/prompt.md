Session 701 - Efterkontroll Deploy 699 i produktion (env + e2e med requests). Ingen kodandring, ingen ny deploy. Inga mejl. Max godkannande av deploy 699 i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/701_efterkontroll_699.md (1245 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/700/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, inga commits, ingen push, ingen deploy, ingen docker compose up/build/restart. Mot servern kors bara kommandona nedan, ordagrant. Stang aldrig av TLS-verifiering. IP-adresser, pilotkoder, e-post och lanktoken skrivs aldrig ut. Hemliga varden lases aldrig och visas aldrig (kommandot skriver bara finns/saknas). Ingen webblasare mot produktionen. Inga mejl. e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt; innehallet visas aldrig. Fel: redovisa, ratta inte. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Aldrig git stash. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer; las aldrig inloggningsuppgifter. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/e2e_prod_701/. Avsluta utan fragor.

Kommandon mot servern:
BHK:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"\$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas; test -n \"\$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
BHL (efter e2e):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"; docker compose logs --since 30m web | grep -c -E "ERROR|Traceback"'

Beteckningar:
BHK - env
BHL - e2e

Nyckelord:
BHK: env
BHL: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/701/rapport.md.
Rapportrad: BHK, BHL
Sist i rapporten: HEAD lokalt, origin/main (lokalt git, ingen extra ssh).
