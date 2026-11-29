Session 171 — Deploy av session 170 (takformsbilderna i mobilen) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-17.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/171_deploy_170.md (5680 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första DL-kommandot inte 3859c84: STOPP, inget mer mot servern, bara DP. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter DL: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
DL (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 3859c84 && docker compose up -d --build'
DO:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
DK — förkontroll
DL — deploy
DM — kontroll i fem kommuner
DN — montörsflödet stängt
DO — dokumenten
DP — avslut

Nyckelord:
DK: passed
DL: migrations
DM: e2e_prod_171
DN: 404
DO: COMMITS
DP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/171/rapport.md.
Rapportrad: DK, DL, DM, DN, DO, DP
Sist i rapporten: HEAD lokalt, origin/main och VPS.
