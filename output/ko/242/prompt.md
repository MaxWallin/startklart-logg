Session 242 — Deploy av 241 (kommunnamnet för Österåker i rivningens handlingar) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-21 20:20 ('Skriv deployfilerna för 242').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/242_deploy_241.md (5784 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första OI-kommandot inte 43ce155: STOPP, inget mer mot servern, bara OM. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter OI: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten enligt specens Bakgrund (run_in_background + sleep 500 + tail i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
OI (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 43ce155 && docker compose up -d --build'
OL:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
OH — förkontroll
OI — deploy
OJ — kontroll i fem kommuner
OK — montörsflödet stängt
OL — dokumenten
OM — avslut

Nyckelord:
OH: passed
OI: migrations
OJ: e2e_prod_242
OK: 404
OL: COMMITS
OM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/242/rapport.md.
Rapportrad: OH, OI, OJ, OK, OL, OM
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från OL-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
