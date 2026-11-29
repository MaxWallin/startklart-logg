Session 190 — Deploy av session 189 (rutan med eldstadens mått) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-18.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/190_deploy_189.md (6483 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första GI-kommandot inte 4327ab3: STOPP, inget mer mot servern, bara GM. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter GI: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
GI (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 4327ab3 && docker compose up -d --build'
GL:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
GH — förkontroll
GI — deploy
GJ — kontroll i fem kommuner
GK — montörsflödet stängt
GL — dokumenten
GM — avslut

Nyckelord:
GH: passed
GI: migrations
GJ: e2e_prod_190
GK: 404
GL: COMMITS
GM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/190/rapport.md.
Rapportrad: GH, GI, GJ, GK, GL, GM
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från GL-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
