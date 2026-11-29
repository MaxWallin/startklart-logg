Session 162 — Deploy av session 161 (stegmätaren följer rökkanalvalet) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-16 10:10.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/162_deploy_161.md (4810 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter BQ: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
BQ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout f4c9d18 && docker compose up -d --build'
BT:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
BP — förkontroll
BQ — deploy
BR — kontroll i fem kommuner
BS — montörsflödet stängt
BT — dokumenten
BU — avslut

Nyckelord:
BP: passed
BQ: migrations
BR: e2e_prod_162
BS: 404
BT: COMMITS
BU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/162/rapport.md.
Rapportrad: BP, BQ, BR, BS, BT, BU
Sist i rapporten: HEAD lokalt, origin/main och VPS.
