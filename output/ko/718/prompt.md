Session 718 — Deploy av 717 + 717b + 717c (kundguiden: fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30) + 705/706/709/715 (skript/tester), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/718_deploy_kundguide.md (3509 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Finns output/ko/717c/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. SPAR_SALT- och LARM_MEJL_TILL-värdena läses aldrig och visas aldrig. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig. Är serverns HEAD i första BJF-kommandot inte 34a65e8 eller b7752e0: STOPP, inget mer mot servern, bara BJI. Visar mejlkontrollen MEJL_TRANSPORT annat än rest: STOPP, inget mer mot servern, bara BJI. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup eller Monitor; sviten med bash scripts/svit.sh 718 (nohup & disown + sleep i förgrunden), aldrig seriell pytest tests/. Bash-anrop med git push/pull/bygge: timeout 600000 ms. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_718/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
BJF (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore718'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=$KUNDFLODE MEJL_TRANSPORT=$MEJL_TRANSPORT PILOTSPARR=$PILOTSPARR; test -n \"$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas; test -n \"$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
BJH-kontroll (efter genereringarna i BJG):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"'
Återställning (bara om /health inte svarar i tid eller miljön saknas efter bygget):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
BJH:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
BJE — förkontroll
BJF — deploy
BJG — kontroll efter deploy
BJH — dokumenten
BJI — avslut

Nyckelord:
BJE: passed
BJF: migrations
BJG: e2e_prod_718
BJH: COMMITS
BJI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/718/rapport.md.
Rapportrad: BJE, BJF, BJG, BJH, BJI
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från BJH-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
