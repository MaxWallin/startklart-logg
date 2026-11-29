Session 520 — Deploy av 519 (cacheversion 20261113a, nya eldstad.js hämtas) + 516 + 518, kontroll i produktion med requests. Max B-519 Godkänns 2026-11-13 (DEPLOY_GODKAND, dagtid).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/520_deploy_519.md (4149 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första ACS-kommandot inte 2ffc48b: STOPP, inget mer mot servern, bara ACV. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 520 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_520/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
ACS (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore520'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 2ffc48b && docker compose up -d --build'
ACU:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
ACR — förkontroll
ACS — deploy
ACT — kontroll efter deploy
ACU — dokumenten
ACV — avslut

Nyckelord:
ACR: passed
ACS: migrations
ACT: e2e_prod_520
ACU: COMMITS
ACV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/520/rapport.md.
Rapportrad: ACR, ACS, ACT, ACU, ACV
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från ACU-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
