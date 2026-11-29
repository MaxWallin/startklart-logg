Session 390 — Deploy av 384-388 (rökrörsdiametern i faktarutan, Justera-raden bort, Schiedel bort ur eldstadslistan), kontroll i produktion. Godkänd av Max i chatten 2026-11-04 (fråga 9). Ersätter 389 (STOPP på 11 skipped, inget mot servern).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/390_deploy_384_388.md (6402 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första JA-kommandot inte 5d78f10: STOPP, inget mer mot servern, bara JD. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 390 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan likadant. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_390/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
JA (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore390'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 5d78f10 && docker compose up -d --build'
JC:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
IZ — förkontroll
JA — deploy
JB — kontroll efter deploy
JC — dokumenten
JD — avslut

Nyckelord:
IZ: passed
JA: migrations
JB: e2e_prod_390
JC: COMMITS
JD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/390/rapport.md.
Rapportrad: IZ, JA, JB, JC, JD
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från JC-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
