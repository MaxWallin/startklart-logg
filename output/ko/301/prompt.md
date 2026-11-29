Session 301 — Deploy av 300 (pilotrutan bara på startsidan) + e2e fem kommuner före och efter i produktion. Godkänd av Max i chatten 2026-10-27 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/301_deploy_300.md (4172 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första XK-kommandot inte 764021f: STOPP, inget mer mot servern, bara XN. Fel: redovisa, rätta inte. /health svarar inte inom två minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten och preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
XK (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 764021f && docker compose up -d --build'
XM:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
XJ — förkontroll och e2e före deploy
XK — deploy
XL — kontroll efter deploy
XM — dokumenten
XN — avslut

Nyckelord:
XJ: passed
XK: migrations
XL: e2e_prod_301
XM: COMMITS
XN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/301/rapport.md.
Rapportrad: XJ, XK, XL, XM, XN
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från XM-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
