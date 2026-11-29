Session 240 — Deploy av rivningen (227-239) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-21 (08:25, 12:35 och 17:30 'Skriv deployfilerna för 240').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/240_deploy_rivning_227_239.md (7137 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första NZ-kommandot inte 97ce99a: STOPP, inget mer mot servern, bara OD. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter NZ: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (run_in_background + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
NZ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 97ce99a && docker compose up -d --build'
OC:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
NY — förkontroll
NZ — deploy
OA — kontroll i fem kommuner
OB — montörsflödet stängt
OC — dokumenten
OD — avslut

Nyckelord:
NY: passed
NZ: migrations
OA: e2e_prod_240
OB: 404
OC: COMMITS
OD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/240/rapport.md.
Rapportrad: NY, NZ, OA, OB, OC, OD
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från OC-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
