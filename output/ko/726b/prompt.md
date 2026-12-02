Session 726b — Deploy av 720 (produktbladsregeln + kundguiden en sida for alla 10), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/726b_deploy_produktblad.md (4281 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Finns output/ko/726/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. SPAR_SALT- och LARM_MEJL_TILL-värdena läses aldrig och visas aldrig. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig. Är serverns HEAD i första BKA-kommandot inte 7156473 eller 584a414: STOPP, inget mer mot servern, bara BKD. Visar mejlkontrollen MEJL_TRANSPORT annat än rest: STOPP, inget mer mot servern, bara BKD. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 726b (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Bash-anrop med git push/pull/bygge: timeout 600000 ms. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_726b/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
BKA (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore726b'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"\$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas; test -n \"\$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
BKC-kontroll (efter genereringarna i BKB):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"'
Återställning (bara om /health inte svarar i tid eller miljön saknas efter bygget):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
BKC:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
BJZ — förkontroll
BKA — deploy
BKB — kontroll efter deploy
BKC — dokumenten
BKD — avslut

Nyckelord:
BJZ: passed
BKA: migrations
BKB: e2e_prod_726b
BKC: COMMITS
BKD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/726b/rapport.md.
Rapportrad: BJZ, BKA, BKB, BKC, BKD
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från BKC-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
