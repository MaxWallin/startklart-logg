Session 404 — Deploy av 400-403 (Ny invändig rökkanal valbar igen, svit.sh från natt 400), kontroll i produktion. Godkänd av Max i chatten 2026-11-05 08:1x, i kväll.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/404d_deploy_403.md (5849 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. KW får bara börja 17:00-22:30 svensk tid (Max: deploy i kväll), annars STOPP utan något mot servern. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första KW-kommandot inte 0732215: STOPP, inget mer mot servern, bara KZ. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 404 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan likadant. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_404/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
KW (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore404'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 0732215 && docker compose up -d --build'
KY:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
KV — förkontroll
KW — deploy
KX — kontroll efter deploy
KY — dokumenten
KZ — avslut

Nyckelord:
KV: passed
KW: migrations
KX: e2e_prod_404
KY: COMMITS
KZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/404/rapport.md.
Rapportrad: KV, KW, KX, KY, KZ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från KY-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
