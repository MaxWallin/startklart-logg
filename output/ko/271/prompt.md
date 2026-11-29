Session 271 — Deploy av 265 (tvingande fält, detaljplan bara vid utanpåliggande), 270 (varumärkesknappar, rökrör utan förval), 266 (bara PDF, rivningens situationsplan som eldstadens) och 267 (val av byggnad som rutor) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-24 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/271_deploy_265_266_267_270.md (6871 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första SU-kommandot inte 98dc47b: STOPP, inget mer mot servern, bara SY. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter SU: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (nohup & disown + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
SU (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 98dc47b && docker compose up -d --build'
SX:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
ST — förkontroll
SU — deploy
SV — kontroll i fem kommuner
SW — montörsflödet stängt
SX — dokumenten
SY — avslut

Nyckelord:
ST: passed
SU: migrations
SV: e2e_prod_271
SW: 404
SX: COMMITS
SY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/271/rapport.md.
Rapportrad: ST, SU, SV, SW, SX, SY
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från SX-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
