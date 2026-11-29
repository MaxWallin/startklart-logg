Session 148 — Deploy av session 145 och 147 (UX) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-14 22:30.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/148_deploy_ux_145_147.md (4431 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter AN2: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AN2 (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 7b1c907 && docker compose up -d --build'
AN5:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AN1 — förkontroll
AN2 — deploy
AN3 — kontroll i fem kommuner
AN4 — montörsflödet stängt
AN5 — dokumenten
AN6 — avslut

Nyckelord:
AN1: passed
AN2: migrations
AN3: e2e_prod_148
AN4: 404
AN5: COMMITS
AN6: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/148/rapport.md.
Rapportrad: AN1, AN2, AN3, AN4, AN5, AN6
Sist i rapporten: HEAD lokalt, origin/main och VPS.
