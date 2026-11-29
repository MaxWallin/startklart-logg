Session 203 — Deploy av session 201 (konstruktionshandling för kakelugnar EN 15250 utan känd vikt) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-19.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/203_deploy_201.md (7162 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första IJ-kommandot inte 3f6c8fd: STOPP, inget mer mot servern, bara IN. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter IJ: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
IJ (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 3f6c8fd && docker compose up -d --build'
IM:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
II — förkontroll
IJ — deploy
IK — kontroll i fem kommuner
IL — montörsflödet stängt
IM — dokumenten
IN — avslut

Nyckelord:
II: passed
IJ: migrations
IK: e2e_prod_203
IL: 404
IM: COMMITS
IN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/203/rapport.md.
Rapportrad: II, IJ, IK, IL, IM, IN
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från IM-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
