Session 633e — Deploy av 631, 632, 632b + rättning 633b (kopieringsskydd steg 1: pilotspärr, spårlogg, kod-id i PDF, kommunkrav-vitlista, tak per pilotkod), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/633e_deploy_skydd.md (4222 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. SPAR_SALT-värdet skrivs aldrig ut, läses aldrig och visas aldrig (kommandona skriver bara antal/finns). Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig). Är serverns HEAD i första AYW-kommandot inte VPS-HEAD ur output/korningar/625/rapport.md (V = d9baa85): STOPP, inget mer mot servern, bara AYZ. Visar mejlkontrollen MEJL_TRANSPORT annat än rest (mock eller tomt): STOPP, inget mer mot servern, bara AYZ. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 633e (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_633e/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
AYW (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && grep -n -E "env_file|mejl.env|startklart-secrets" docker-compose.yml docker-compose.override.yml'
ssh root@89.167.47.25 'f=/opt/startklart-secrets/mejl.env; test -f $f || { echo SAKNAS; exit 0; }; grep -q "^SPAR_SALT=" $f || echo "SPAR_SALT=$(openssl rand -hex 16)" >> $f; grep -q "^TAK_UNDANTAG=" $f || echo "TAK_UNDANTAG=0c2801b2-722a-4c31-a260-e78e076e9a23" >> $f; grep -c -E "^(SPAR_SALT|TAK_UNDANTAG)=" $f'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas"'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore633e'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"\$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
AYX (efter genereringarna):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 30m web | grep -c "\[spar\]" && docker compose logs --since 30m web | grep "\[spar\]" | sed -E "s/.*(\[spar\])/\1/" | head -5'
Återställning (bara om /health inte svarar i tid eller miljön saknas efter bygget):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
AYY:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
AYV — förkontroll
AYW — miljö och deploy
AYX — kontroll efter deploy
AYY — dokumenten
AYZ — avslut

Nyckelord:
AYV: passed
AYW: migrations
AYX: e2e_prod_633e
AYY: COMMITS
AYZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/633e/rapport.md.
Rapportrad: AYV, AYW, AYX, AYY, AYZ
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från AYY-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
