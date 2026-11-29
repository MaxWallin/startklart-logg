Session 437 — Deploy av 429-436 (regelgaranti, rätt lagrum eldstad och rivning, regelexpert, rivning mot lagtext), kontroll i produktion. Godkänd av Max i chatten 2026-11-07.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/437_deploy_429_436.md (6142 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. PZ får bara börja 07:00-22:30 svensk tid, annars STOPP utan något mot servern. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första PZ-kommandot inte f84a429: STOPP, inget mer mot servern, bara QC. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status QC bara när det prövats, skrivs exakt 'Status: QC'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 437 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Egna hjälpskript under output/e2e_prod_437/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
PZ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore437'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout f84a429 && docker compose up -d --build'
QB:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
PY — förkontroll
PZ — deploy
QA — kontroll efter deploy
QB — dokumenten
QC — avslut

Nyckelord:
PY: passed
PZ: migrations
QA: e2e_prod_437
QB: COMMITS
QC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/437/rapport.md.
Rapportrad: PY, PZ, QA, QB, QC
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från QB-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
