Session 454 — Deploy av 444-455 (skorsten på rätt sida, höjdreglage, fasadlayout, branschstandard, rivningens area och PBL-lagrum, kontrollplanen i ny design, egen ritning för skorstenshöjd), kontroll i produktion. Max Godkänns i chatten 2026-11-08 ca 11:15 (444-453) och ca 12:00 (+455).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/454_deploy_444_455.md (4484 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. SM får bara börja 07:00-22:30 svensk tid, annars STOPP utan något mot servern. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första SM-kommandot inte 4d1e31e: STOPP, inget mer mot servern, bara SP. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status SP bara när det prövats, skrivs exakt 'Status: SP'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 454 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_454/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
SM (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore454'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 4d1e31e && docker compose up -d --build'
SO:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
SL — förkontroll
SM — deploy
SN — kontroll efter deploy
SO — dokumenten
SP — avslut

Nyckelord:
SL: passed
SM: migrations
SN: e2e_prod_454
SO: COMMITS
SP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/454/rapport.md.
Rapportrad: SL, SM, SN, SO, SP
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från SO-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
