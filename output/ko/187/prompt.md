Session 187 — Deploy av session 185–186 (heltal i block/enhet, nocklinjen bort, snurra vid Handlingar) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-18.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/187_deploy_185_186.md (6762 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första FV-kommandot inte 2215af6: STOPP, inget mer mot servern, bara FZ. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter FV: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
FV (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 2215af6 && docker compose up -d --build'
FY:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
FU — förkontroll
FV — deploy
FW — kontroll i fem kommuner
FX — montörsflödet stängt
FY — dokumenten
FZ — avslut

Nyckelord:
FU: passed
FV: migrations
FW: e2e_prod_187
FX: 404
FY: COMMITS
FZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/187/rapport.md.
Rapportrad: FU, FV, FW, FX, FY, FZ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från FY-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
