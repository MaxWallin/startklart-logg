Session 625 — Deploy av 620-623 (konstruktionshandling Luleå/Åre, fastighetsnamn ur Lantmäteriet, grundprofil, skördare) + läs-bara användningskontroll före bygget, kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/625_deploy_620_623.md (4814 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. Läs-bara-kommandona under AWT får vid annat loggformat anpassas ENDAST i grep/sed/sort/uniq/cut/head/tail/wc-delen (IP hashas alltid); redovisa varje anpassning. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första AWT-kommandot inte VPS-HEAD ur output/korningar/619c/rapport.md (V = bc46fb8): STOPP, inget mer mot servern, bara AWW. Visar mejlkontrollen MEJL_TRANSPORT annat än rest (mock eller tomt): STOPP, inget mer mot servern, bara AWW. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 625 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_625/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AWT (i ordning; de tio första är läs-bara och körs FÖRE taggning/bygge):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose ps && docker inspect --format "{{.State.StartedAt}}" $(docker compose ps -q web)'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --timestamps --no-log-prefix web | head -1 | cut -c1-30 && docker compose logs --timestamps --no-log-prefix web | tail -1 | cut -c1-30'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "\"(GET|POST|PUT|DELETE|HEAD) [^ ?\"]+" | sed -E "s#/[A-Za-z0-9_-]{20,}#/<id>#g; s#/[0-9]{4}\$#/<kod>#" | sort | uniq -c | sort -rn | head -40'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "\" 404" | grep -oE "\"(GET|POST|HEAD) [^ ?\"]+" | sed -E "s#/[A-Za-z0-9_-]{20,}#/<id>#g" | sort | uniq -c | sort -rn | head -20'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --timestamps --no-log-prefix web | grep -E "POST /api/generate/" | cut -c1-10 | sort | uniq -c'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "POST /api/generate/" | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}" | sort | uniq -c | sort -rn | head -20 | while read n ip; do k=publik; case $ip in 10.*|172.*|192.168.*|127.*) k=privat;; esac; echo "$n $k $(printf %s $ip | sha256sum | cut -c1-10)"; done'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}:[0-9]+ - \"GET /api/actions/kommunkrav/[0-9]{4}" | sed -E "s#:[0-9]+ - \"GET /api/actions/kommunkrav/# #" | sort -u | cut -d" " -f1 | uniq -c | sort -rn | head -20 | while read n ip; do echo "$n kommuner $(printf %s $ip | sha256sum | cut -c1-10)"; done'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "/api/actions/kommunkrav/[0-9]{4}" | sort | uniq -c | sort -rn'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "GET /static/[^ ]+\.js" | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}" | sort | uniq -c | sort -rn | head -10 | while read n ip; do echo "$n js $(printf %s $ip | sha256sum | cut -c1-10)"; done'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && grep -n -E "output|volumes" docker-compose.yml docker-compose.override.yml'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore625'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
AWV:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AWS — förkontroll
AWT — användning och deploy
AWU — kontroll efter deploy
AWV — dokumenten
AWW — avslut

Nyckelord:
AWS: passed
AWT: migrations
AWU: e2e_prod_625
AWV: COMMITS
AWW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/625/rapport.md.
Rapportrad: AWS, AWT, AWU, AWV, AWW
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från AWV-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
