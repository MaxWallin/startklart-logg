Deploy Session 754 — Deploy av Fas B (6 nya pilotkommuner, 17 totalt; 0114 ej valbar), kontroll i produktion med requests. Inga mejl. Max godkannande i chatten (DEPLOY_GODKAND).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/754_deploy_fasB.md (4856 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Inga direkta anrop mot produktionen utöver specens. IP-adresser, pilotkoder, e-post och länktoken skrivs aldrig ut i klartext. SPAR_SALT- och LARM_MEJL_TILL-värdena läses aldrig och visas aldrig. Ingen webbläsare mot produktionen (ingen Chrome, ingen Playwright). Inga mejl. e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt; innehållet visas aldrig. Är serverns HEAD i första BNF-kommandot inte c56428e eller en docs:-commit direkt efter den (se specen): STOPP, inget mer mot servern, bara BNI. Visar mejlkontrollen MEJL_TRANSPORT annat än rest: STOPP, inget mer mot servern, bara BNI. Värdet av CF_EMAIL_TOKEN skrivs aldrig ut. Fel: redovisa, rätta inte. /health svarar inte inom fem minuter efter deploy: kör återställningen och STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Aldrig git stash. Använd aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; sviten med bash scripts/svit.sh 754 och vänta i förgrunden med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_754.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_754.log | tail -8' (timeout 1800000 ms; inte .fasA-filen), aldrig seriell pytest tests/. Bash-anrop med git push/pull/bygge: timeout 600000 ms. Döda aldrig processer; läs aldrig inloggningsuppgifter (git credential, security, keychain); hänger git push: STOPP och rapportera. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Egna hjälpskript under output/e2e_prod_754/. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
BNF (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
ssh root@89.167.47.25 'df -h /'
ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore754'
ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n \"\$CF_EMAIL_TOKEN\" && echo CF_EMAIL_TOKEN=finns || echo CF_EMAIL_TOKEN=saknas; test -n \"\$SPAR_SALT\" && echo SPAR_SALT=finns || echo SPAR_SALT=saknas; test -n \"\$TAK_UNDANTAG\" && echo TAK_UNDANTAG=finns || echo TAK_UNDANTAG=saknas; test -n \"\$LARM_MEJL_TILL\" && echo LARM_MEJL_TILL=finns || echo LARM_MEJL_TILL=saknas"'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
BNG (bg) (efter genereringarna i BNG):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"'
Återställning (bara om /health inte svarar i tid eller miljön saknas efter bygget):
ssh root@89.167.47.25 'cd /opt/startklart && git checkout ORIG_HEAD && docker compose up -d --build'
BNH:
ssh root@89.167.47.25 'cd /opt/startklart && git pull'

Beteckningar:
BNE — förkontroll
BNF — deploy
BNG — kontroll efter deploy
BNH — dokumenten
BNI — avslut

Nyckelord:
BNE: passed
BNF: migrations
BNG: e2e_prod_754
BNH: COMMITS
BNI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/754/rapport.md.
Rapportrad: BNE, BNF, BNG, BNH, BNI
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS = utdata från BNH-kommandot git pull; kör ingen extra ssh för att läsa HEAD).
