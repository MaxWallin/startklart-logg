Session 684 — Deploy av 683 (larm vid onormal anvandning) + LARM_MEJL_TILL i mejl.env, kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/684_deploy_larm.md (4123 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. SPAR_SALT-värdet och LARM_MEJL_TILL-adressen skrivs aldrig ut, läses aldrig och visas aldrig (kommandona skriver bara antal/finns). Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första BFT-kommandot inte fd177e3 eller 353c876: STOPP, inget mer mot servern, bara BFW. Visar mejlkontrollen MEJL_TRANSPORT annat än rest (mock eller tomt): STOPP, inget mer mot servern, bara BFW. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 684 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_684/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
BFT (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
ssh root@89.167.47.25 'df -h /'
Anvandning (las-bar, fore taggning):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --timestamps --no-log-prefix web | grep "\[spar\] typ=" | sed -E "s/^([0-9-]{10}).*\[spar\] typ=([a-z_]+) kommun=([0-9]*) ip=[0-9a-f]* kod=([0-9a-fnoe]+).*/\1 \4 \2 \3/" | sort | uniq -c | sort -k2,2 -k3,3 | head -200'
ssh root@89.167.47.25 'cp -p /opt/startklart-secrets/mejl.env /opt/startklart-secrets/mejl.env.fore684 && echo kopia=ok'
ssh root@89.167.47.25 'grep -q "^LARM_MEJL_TILL=" /opt/startklart-secrets/mejl.env || echo "LARM_MEJL_TILL=info@startklart.ai" >> /opt/startklart-secrets/mejl.env; grep -c "^LARM_MEJL_TILL=" /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore684'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"\$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas; test -n \"\$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
BFU (efter genereringarna):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"; docker compose logs --since 60m web | grep -c "mottagare saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 30m web | grep -c "\[spar\]" && docker compose logs --since 30m web | grep "\[spar\]" | sed -E "s/.*(\[spar\])/\1/" | head -5'
Återställning (bara om /health inte svarar i tid eller miljön saknas efter bygget):
ssh root@89.167.47.25 'cp -p /opt/startklart-secrets/mejl.env.fore684 /opt/startklart-secrets/mejl.env && cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
BFV:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
BFS — förkontroll
BFT — deploy
BFU — kontroll efter deploy
BFV — dokumenten
BFW — avslut

Nyckelord:
BFS: passed
BFT: migrations
BFU: e2e_prod_684
BFV: COMMITS
BFW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/684/rapport.md.
Rapportrad: BFS, BFT, BFU, BFV, BFW
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från BFV-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
