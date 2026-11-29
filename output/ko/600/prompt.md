Session 600 — Deploy (ersatter 593/598) av 599 (test 475), 597 (kontraktstest), 589 (fasadvarning varfor), 590 (A-matt projicerat), 591 (Entreprenor bara namn) + 7034fee (svit.sh), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/600_deploy_589_599.md (4598 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första ASA-kommandot inte VPS-HEAD ur output/korningar/585/rapport.md (V = ebff6aa): STOPP, inget mer mot servern, bara ASD. Visar mejlkontrollen MEJL_TRANSPORT annat än rest (mock eller tomt): STOPP, inget mer mot servern, bara ASD. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 600 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_600/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
ASA (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && grep -n -E "output|volumes" docker-compose.yml docker-compose.override.yml'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore600'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
ASC:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
ARZ — förkontroll
ASA — deploy
ASB — kontroll efter deploy
ASC — dokumenten
ASD — avslut

Nyckelord:
ARZ: passed
ASA: migrations
ASB: e2e_prod_600
ASC: COMMITS
ASD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/600/rapport.md.
Rapportrad: ARZ, ASA, ASB, ASC, ASD
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från ASC-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
