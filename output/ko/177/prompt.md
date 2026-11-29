Session 177 — Deploy av session 176 (retry vid stängd databasanslutning, nätverksfel i klienten) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-17.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/177_deploy_176.md (5862 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första ED-kommandot inte 8df323d: STOPP, inget mer mot servern, bara EH. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter ED: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
ED (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 8df323d && docker compose up -d --build'
EG:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
EC — förkontroll
ED — deploy
EE — kontroll i fem kommuner
EF — montörsflödet stängt
EG — dokumenten
EH — avslut

Nyckelord:
EC: passed
ED: migrations
EE: e2e_prod_177
EF: 404
EG: COMMITS
EH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/177/rapport.md.
Rapportrad: EC, ED, EE, EF, EG, EH
Sist i rapporten: HEAD lokalt, origin/main och VPS.
