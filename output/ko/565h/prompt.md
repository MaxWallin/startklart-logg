Session 565h — Deploy av 562-567c (a-matt, eldstad pa golvet, schematisk rokkanal, vinkel vid takfot, planritning, skorstenshojd bara NVI), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten 2026-11-19 (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/565h_deploy_a_matt.md (5211 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första AMQ-kommandot inte VPS-HEAD ur output/korningar/561c/rapport.md: STOPP, inget mer mot servern, bara AMT. Visar mejlkontrollen MEJL_TRANSPORT annat än rest (mock eller tomt): STOPP, inget mer mot servern, bara AMT. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 565h (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_565h/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AMQ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && grep -n -E "output|volumes" docker-compose.yml docker-compose.override.yml'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore565h'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
AMS:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AMP — förkontroll
AMQ — deploy
AMR — kontroll efter deploy
AMS — dokumenten
AMT — avslut

Nyckelord:
AMP: passed
AMQ: migrations
AMR: e2e_prod_565h
AMS: COMMITS
AMT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/565h/rapport.md.
Rapportrad: AMP, AMQ, AMR, AMS, AMT
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från AMS-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
