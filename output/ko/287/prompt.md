Session 287 — Deploy av 285 + 286 (pilotkod: startklart.ai kräver pilotkod, adminsida /pilotkoder) till produktion + första pilotkoderna, kontroll med och utan kod. Godkänd av Max i chatten 2026-10-26 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/287b_deploy_pilotkod.md (9033 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. Deploy bara 07:00-22:59 svensk tid. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt inne i kommandona nedan; filens innehåll visas aldrig). Är serverns HEAD i första VM-kommandot inte 9fba4b1: STOPP, inget mer mot servern, bara VQ. Fel under deploy: redovisa, rätta inte. /health svarar inte inom två minuter efter VM: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten och preflight-väntan enligt specens Bakgrund (nohup & disown + sleep i förgrunden). Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
VM (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Lokalt på Macen mot produktionens databas, sist under VM (i ordning, ordagrant):
bash scripts/k.sh python3 scripts/pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje'
bash scripts/k.sh python3 scripts/pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje' --skriv
bash scripts/k.sh bash -c 'python3 scripts/pilotkod.py lagg-till --kod "$(cat lokal_hemligt/pilotkod_e2e.txt)" --namn e2e'
bash scripts/k.sh bash -c 'python3 scripts/pilotkod.py lagg-till --kod "$(cat lokal_hemligt/pilotkod_e2e.txt)" --namn e2e --skriv'
bash scripts/k.sh python3 scripts/pilotkod.py lista
Återställning (bara om /health inte svarar inom två minuter):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout 9fba4b1 && docker compose up -d --build'
VP:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
VL — förkontroll
VM — deploy och första koderna
VN — kontroll med och utan kod
VO — montörsflödet stängt
VP — dokumenten
VQ — avslut

Nyckelord:
VL: passed
VM: migrations
VN: e2e_prod_287
VO: 404
VP: COMMITS
VQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/287/rapport.md.
Rapportrad: VL, VM, VN, VO, VP, VQ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från VP-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
