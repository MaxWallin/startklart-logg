Session 199 — Deploy av sessionerna 191-198 (startsidan med Eldstad och Rivning, verktyg och tester) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-19.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/199_deploy_191_198.md (7123 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första HS-kommandot inte 28137cb: STOPP, inget mer mot servern, bara HW. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter HS: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
HS (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 28137cb && docker compose up -d --build'
HV:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
HR — förkontroll
HS — deploy
HT — kontroll i fem kommuner
HU — montörsflödet stängt
HV — dokumenten
HW — avslut

Nyckelord:
HR: passed
HS: migrations
HT: e2e_prod_199
HU: 404
HV: COMMITS
HW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/199/rapport.md.
Rapportrad: HR, HS, HT, HU, HV, HW
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från HV-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
