Session 169 — Deploy av session 163–167 (väggvarning, UX-justeringar, konstruktionshandling, skorsten på taket) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-16 21:00.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/169_deploy_163_167.md (5838 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första DB-kommandot inte c093b3f: STOPP, inget mer mot servern, bara DF. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter DB: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
DB (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout c093b3f && docker compose up -d --build'
DE:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
DA — förkontroll
DB — deploy
DC — kontroll i fem kommuner
DD — montörsflödet stängt
DE — dokumenten
DF — avslut

Nyckelord:
DA: passed
DB: migrations
DC: e2e_prod_169
DD: 404
DE: COMMITS
DF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/169/rapport.md.
Rapportrad: DA, DB, DC, DD, DE, DF
Sist i rapporten: HEAD lokalt, origin/main och VPS.
