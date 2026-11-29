Session 181 — Deploy av session 178–180 (siffror, nocklinje, snabbare Handlingar, pilotkommuner) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-17.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/181_deploy_178_180.md (6474 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första EW-kommandot inte 2218c43: STOPP, inget mer mot servern, bara FA. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter EW: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
EW (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 2218c43 && docker compose up -d --build'
EZ:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
EV — förkontroll
EW — deploy
EX — kontroll i fem kommuner
EY — montörsflödet stängt
EZ — dokumenten
FA — avslut

Nyckelord:
EV: passed
EW: migrations
EX: e2e_prod_181
EY: 404
EZ: COMMITS
FA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/181/rapport.md.
Rapportrad: EV, EW, EX, EY, EZ, FA
Sist i rapporten: HEAD lokalt, origin/main och VPS.
