Session 483 — Deploy av 459-482 (firmanamn bort ur kontrollplanen + modern bock, rivningsbannerns rubrik, regelhooken för _sparrar + rivningens underrubrik, fasadförhandsvisningens takvinkel, enklare eldstadsflöde lika för invändig och befintlig, fastighetstyp och avstånd från Lantmäteriet visade för kunden, skorstensinformation ur registret och ren skorstenssektion, skorstenshöjdens dolda fält, servern blockerar inte under generering, trådsäker LM-token, innerväggar stannar vid ytterväggen, sviten i två lägen), kontroll i produktion. Startas bara efter Max Godkänns B-483 (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/483_deploy_459_482.md (6871 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta API-anrop mot produktionen utöver specens. WP får bara börja 07:00-22:30 svensk tid, annars STOPP utan något mot servern. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första WP-kommandot inte bd66412: STOPP, inget mer mot servern, bara WS. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 483 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/; preflight-väntan med nohup & disown + sleep i förgrunden. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_483/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
WP (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore483'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
Återställning (bara om /health inte svarar i tid):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout bd66412 && docker compose up -d --build'
WR:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
WO — förkontroll
WP — deploy
WQ — kontroll efter deploy
WR — dokumenten
WS — avslut

Nyckelord:
WO: passed
WP: migrations
WQ: e2e_prod_483
WR: COMMITS
WS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/483/rapport.md.
Rapportrad: WO, WP, WQ, WR, WS
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från WR-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
