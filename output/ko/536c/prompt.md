Session 536c — Deploy: samlad deploy av main (536b-innehållet + 540 hörnfall + 541/541b Skicka handlingarna till kunden), kontroll i produktion med requests och ETT testmejl till info@startklart.ai. Max B-536 2026-11-14 16:15 + B-536c 2026-11-15 06:40 (DEPLOY_GODKAND, dagtid).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/536c_deploy_samlad.md (6373 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl utom exakt ett testmejl till info@startklart.ai i AFY (j); ingen annan mottagare. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första AFX-kommandot inte 424ee8f: STOPP, inget mer mot servern, bara AGA. Visar mejlkontrollen MEJL_TRANSPORT=mock: STOPP, inget mer mot servern, bara AGA. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 536c (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_536c/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AFX (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && grep -n -E "output|volumes" docker-compose.yml docker-compose.override.yml'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore536c'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 424ee8f && docker compose up -d --build'
AFZ:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AFW — förkontroll
AFX — deploy
AFY — kontroll efter deploy
AFZ — dokumenten
AGA — avslut

Nyckelord:
AFW: passed
AFX: migrations
AFY: e2e_prod_536c
AFZ: COMMITS
AGA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/536c/rapport.md.
Rapportrad: AFW, AFX, AFY, AFZ, AGA
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från AFZ-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
