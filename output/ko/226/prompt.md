Session 226 — Deploy av 219 (dold stosledtext, text enligt installationsanvisningen) och 223 (rivning: bara pilotkommuner, förvalt Nej, stavning) med 214-218 och 220 till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-20 (15:30 och 16:20; ersätter 222 som stoppade i förkontrollen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/226_deploy_219_223.md (7318 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första LS-kommandot inte 868537c: STOPP, inget mer mot servern, bara LW. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter LS: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup; sviten enligt specens Bakgrund (run_in_background + Monitor). Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
LS (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 868537c && docker compose up -d --build'
LV:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
LR — förkontroll
LS — deploy
LT — kontroll i fem kommuner
LU — montörsflödet stängt
LV — dokumenten
LW — avslut

Nyckelord:
LR: passed
LS: migrations
LT: e2e_prod_226
LU: 404
LV: COMMITS
LW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLSUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/226/rapport.md.
Rapportrad: LR, LS, LT, LU, LV, LW
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från LV-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
