Session 298 — Deploy av 290-297 (rivningens varning och lista, en pilotruta, Jøtul F 100-texten) + apt-uppgradering och omstart av VPS:en, kontroll med och utan kod. Godkänd av Max i chatten 2026-10-27 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/298_deploy_292_297_omstart.md (5280 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning (uptime-kommandot får upprepas högst 6 gånger med 60 s emellan). Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första WY-kommandot inte 7beda34: STOPP, inget mer mot servern, bara XC. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter omstarten eller två minuter efter koddeployen: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten och preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
WY (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'uname -r; DEBIAN_FRONTEND=noninteractive apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get -y -q -o Dpkg::Options::=--force-confold upgrade 2>&1 | tail -25'
ssh root@89.167.47.25 'systemctl reboot'
ssh root@89.167.47.25 'uptime; uname -r; ls /var/run/reboot-required 2>/dev/null || echo INGEN_OMSTART_KRAVS'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose up -d && docker ps --format "{{.Names}} {{.Status}}"'
WZ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 7beda34 && docker compose up -d --build'
XB:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
WX — förkontroll
WY — uppgradering och omstart
WZ — koddeploy
XA — kontroll i produktion
XB — dokumenten
XC — avslut

Nyckelord:
WX: passed
WY: uptime
WZ: migrations
XA: e2e_prod_298
XB: COMMITS
XC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/298/rapport.md.
Rapportrad: WX, WY, WZ, XA, XB, XC
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från XB-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
