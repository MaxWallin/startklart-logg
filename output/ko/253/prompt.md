Session 253 — Deploy av 250 (rivningens sista sida, zip-storlek, guidens rubrikrad) och 252 (specmall, baslinje.py) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-23 12:14 ('Godkänns').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/253_deploy_250_252.md (6422 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första PW-kommandot inte 53e1799: STOPP, inget mer mot servern, bara QA. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter PW: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (run_in_background + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
PW (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 53e1799 && docker compose up -d --build'
PZ:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
PV — förkontroll
PW — deploy
PX — kontroll i fem kommuner
PY — montörsflödet stängt
PZ — dokumenten
QA — avslut

Nyckelord:
PV: passed
PW: migrations
PX: e2e_prod_253
PY: 404
PZ: COMMITS
QA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/253/rapport.md.
Rapportrad: PV, PW, PX, PY, PZ, QA
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från PZ-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
