Session 249 — Deploy av 244, 246 och 248 (rivningens kundguide, startsidekortet, fasadfotopåminnelsen) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-22 11:10 ('godkänns').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/249_deploy_244_246_248.md (6344 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första PH-kommandot inte c988658: STOPP, inget mer mot servern, bara PL. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter PH: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (run_in_background + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
PH (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout c988658 && docker compose up -d --build'
PK:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
PG — förkontroll
PH — deploy
PI — kontroll i fem kommuner
PJ — montörsflödet stängt
PK — dokumenten
PL — avslut

Nyckelord:
PG: passed
PH: migrations
PI: e2e_prod_249
PJ: 404
PK: COMMITS
PL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/249/rapport.md.
Rapportrad: PG, PH, PI, PJ, PK, PL
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från PK-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
