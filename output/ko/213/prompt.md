Session 213 — Deploy av session 211 (förifylld rökrörsdiameter i steg 2) med 205, 209, 210 och 212 till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-20.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/213_deploy_211.md (5974 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första JM-kommandot inte bfbc54b: STOPP, inget mer mot servern, bara JQ. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter JM: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
JM (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout bfbc54b && docker compose up -d --build'
JP:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
JL — förkontroll
JM — deploy
JN — kontroll i fem kommuner
JO — montörsflödet stängt
JP — dokumenten
JQ — avslut

Nyckelord:
JL: passed
JM: migrations
JN: e2e_prod_213
JO: 404
JP: COMMITS
JQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/213/rapport.md.
Rapportrad: JL, JM, JN, JO, JP, JQ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från JP-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
