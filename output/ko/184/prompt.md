Session 184 — Deploy av session 178–180 (siffror, nocklinje, snabbare Handlingar, pilotkommuner) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-17.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/184_deploy_178_180.md (6619 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första FH-kommandot inte 2218c43: STOPP, inget mer mot servern, bara FL. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter FH: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
FH (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 2218c43 && docker compose up -d --build'
FK:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
FG — förkontroll
FH — deploy
FI — kontroll i fem kommuner
FJ — montörsflödet stängt
FK — dokumenten
FL — avslut

Nyckelord:
FG: passed
FH: migrations
FI: e2e_prod_184
FJ: 404
FK: COMMITS
FL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/184/rapport.md.
Rapportrad: FG, FH, FI, FJ, FK, FL
Sist i rapporten: HEAD lokalt, origin/main och VPS.
