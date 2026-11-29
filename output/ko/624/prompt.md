Session 624 — Las-bara: anvandning i produktion och tecken pa kopiering (serverloggar + Neon SELECT). Max godkannande i chatten 2026-11-24 18:20 (DEPLOY_GODKAND). INGEN deploy, inget andras pa servern.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/624_anvandning_lasbara.md (1896 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, inga commits utom output/korningar/624/. Mot servern kors bara kommandona nedan, ordagrant. Ger ett kommando 0 traffar pa grund av annat loggformat far du anpassa ENDAST grep/sed/sort/uniq/cut/head/tail/wc i samma pipeline pa 'docker compose logs' (las-bara), och IP hashas alltid som i kommandona; redovisa varje anpassning. Aldrig restart, up, build, pull, exec som skriver, rm, tag eller andra andrande kommandon. IP-adresser, pilotkoder, e-post och lanktoken skrivs ALDRIG ut i klartext. Mot Neon bara SELECT (vack_neon.py forst). Inga mejl, ingen webblasare mot produktionen. Stang aldrig av TLS-verifiering. Las aldrig hemligheter ur .env, las aldrig inloggningsuppgifter. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt. Avsluta utan fragor.

Kommandon mot servern:
AWP:
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose ps && docker inspect --format "{{.State.StartedAt}}" $(docker compose ps -q web)'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --timestamps --no-log-prefix web | head -1 | cut -c1-30 && docker compose logs --timestamps --no-log-prefix web | tail -1 | cut -c1-30'
ssh root@89.167.47.25 'ls -la /var/log/nginx /var/log/caddy 2>&1 | head -20'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "\"(GET|POST|PUT|DELETE|HEAD) [^ ?\"]+" | sed -E "s#/[A-Za-z0-9_-]{20,}#/<id>#g; s#/[0-9]{4}\$#/<kod>#" | sort | uniq -c | sort -rn | head -40'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "\" 404" | grep -oE "\"(GET|POST|HEAD) [^ ?\"]+" | sed -E "s#/[A-Za-z0-9_-]{20,}#/<id>#g" | sort | uniq -c | sort -rn | head -20'
AWQ:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --timestamps --no-log-prefix web | grep -E "POST /api/generate/" | cut -c1-10 | sort | uniq -c'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "POST /api/generate/" | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}" | sort | uniq -c | sort -rn | head -20 | while read n ip; do k=publik; case $ip in 10.*|172.*|192.168.*|127.*) k=privat;; esac; echo "$n $k $(printf %s $ip | sha256sum | cut -c1-10)"; done'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}:[0-9]+ - \"GET /api/actions/kommunkrav/[0-9]{4}" | sed -E "s#:[0-9]+ - \"GET /api/actions/kommunkrav/# #" | sort -u | cut -d" " -f1 | uniq -c | sort -rn | head -20 | while read n ip; do echo "$n kommuner $(printf %s $ip | sha256sum | cut -c1-10)"; done'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -oE "/api/actions/kommunkrav/[0-9]{4}" | sort | uniq -c | sort -rn'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --no-log-prefix web | grep -E "GET /static/[^ ]+\.js" | grep -oE "[0-9]{1,3}(\.[0-9]{1,3}){3}" | sort | uniq -c | sort -rn | head -10 | while read n ip; do echo "$n js $(printf %s $ip | sha256sum | cut -c1-10)"; done'

Beteckningar:
AWP — tackning
AWQ — klienter
AWR — bedomning och avslut

Nyckelord:
AWP: tackning
AWQ: genereringar
AWR: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/624/rapport.md.
Rapportrad: AWP, AWQ, AWR
Sist i rapporten: HEAD lokalt, git branch --show-current, VPS-HEAD ur AWP:s forsta kommando, sedan raden SAMLAT.
