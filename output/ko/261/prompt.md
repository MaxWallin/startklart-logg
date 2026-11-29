Session 261 — Deploy av 260 (rivningens kartsteg: hjälptexten "visas i gult") och 254 (bara tester) till produktion, kontroll i fem kommuner med Chrome utan proxy. Godkänd av Max i chatten 2026-10-24 07:32 ('2 godkänns').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/261_deploy_260.md (6528 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första RD-kommandot inte 6f47e88: STOPP, inget mer mot servern, bara RH. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter RD: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (nohup & disown + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
RD (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 6f47e88 && docker compose up -d --build'
RG:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
RC — förkontroll
RD — deploy
RE — kontroll i fem kommuner
RF — montörsflödet stängt
RG — dokumenten
RH — avslut

Nyckelord:
RC: passed
RD: migrations
RE: e2e_prod_261
RF: 404
RG: COMMITS
RH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/261/rapport.md.
Rapportrad: RC, RD, RE, RF, RG, RH
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från RG-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
