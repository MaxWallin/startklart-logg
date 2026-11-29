Session 222 — Deploy av session 219 (dold stosledtext, text enligt installationsanvisningen) med 214-218 och 220 till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-20.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/222_deploy_219.md (6492 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Är serverns HEAD i första LA-kommandot inte 868537c: STOPP, inget mer mot servern, bara LE. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter LA: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
LA (i ordning):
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
LD:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
KZ — förkontroll
LA — deploy
LB — kontroll i fem kommuner
LC — montörsflödet stängt
LD — dokumenten
LE — avslut

Nyckelord:
KZ: passed
LA: migrations
LB: e2e_prod_222
LC: 404
LD: COMMITS
LE: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/222/rapport.md.
Rapportrad: KZ, LA, LB, LC, LD, LE
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från LD-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
