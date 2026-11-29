Session 283 — Deploy av 282 + 284 (rökrör 150 mm för Contura, ledtext under rubriken, ny ordning i planritningssteget) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-26 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/283b_deploy_282_284.md (8223 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första US-kommandot inte 2bb0698: STOPP, inget mer mot servern, bara UW. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter US: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten och preflight-väntan enligt specens Bakgrund (nohup & disown + sleep i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
US (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 2bb0698 && docker compose up -d --build'
UV:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
UR — förkontroll
US — deploy
UT — kontroll i fem kommuner
UU — montörsflödet stängt
UV — dokumenten
UW — avslut

Nyckelord:
UR: passed
US: migrations
UT: e2e_prod_283
UU: 404
UV: COMMITS
UW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/283/rapport.md.
Rapportrad: UR, US, UT, UU, UV, UW
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från UV-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
