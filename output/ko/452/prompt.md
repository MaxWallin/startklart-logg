Deploy 452 — Deploy av 444-451 (skorsten på rätt sida, höjdreglage, fasadlayout, branschstandard, rivningens area och PBL-lagrum, kontrollplanen i ny design), kontroll i produktion. Kräver Max Godkänns i chatten 2026-11-08.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/452_deploy_444_451.md (3872 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. SE får bara börja 07:00-22:30 svensk tid, annars STOPP utan något mot servern. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första SE-kommandot inte 4d1e31e: STOPP, inget mer mot servern, bara SH. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status SH bara när det prövats, skrivs exakt 'Status: SH'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 452 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_452/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
SE (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore452'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 4d1e31e && docker compose up -d --build'
SG:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
SD — förkontroll
SE — deploy
SF — kontroll efter deploy
SG — dokumenten
SH — avslut

Nyckelord:
SD: passed
SE: migrations
SF: e2e_prod_452
SG: COMMITS
SH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/452/rapport.md.
Rapportrad: SD, SE, SF, SG, SH
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från SG-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
