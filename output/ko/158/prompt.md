Session 158 — Deploy av session 149–157 (kundflödet med eget BankID, fasadsteg 4, guiden efter kartläggningen) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-16 07:10.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/158_deploy_149_157.md (5115 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Inga mejl. Hemligheter skrivs aldrig ut. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter AY: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AY (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 806185e && docker compose up -d --build'
BB:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AX — förkontroll
AY — deploy
AZ — kontroll i fem kommuner
BA — montörsflödet stängt
BB — dokumenten
BC — avslut

Nyckelord:
AX: passed
AY: migrations
AZ: e2e_prod_158
BA: 404
BB: COMMITS
BC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/158/rapport.md.
Rapportrad: AX, AY, AZ, BA, BB, BC
Sist i rapporten: HEAD lokalt, origin/main och VPS.
