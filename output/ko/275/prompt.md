Session 275 — Deploy av 265, 266, 267, 270, 272, 273 och 274 till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-25 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/275_deploy_265_274.md (7374 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första TM-kommandot inte 98dc47b: STOPP, inget mer mot servern, bara TQ. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter TM: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (nohup & disown + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
TM (i ordning):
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
TP:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
TL — förkontroll
TM — deploy
TN — kontroll i fem kommuner
TO — montörsflödet stängt
TP — dokumenten
TQ — avslut

Nyckelord:
TL: passed
TM: migrations
TN: e2e_prod_275
TO: 404
TP: COMMITS
TQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/275/rapport.md.
Rapportrad: TL, TM, TN, TO, TP, TQ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från TP-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
