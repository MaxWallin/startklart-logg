# Session 294 — Deploy-kontroll (bara lasande): finns PHP pa VPS:en och vilka sakerhetsuppdateringar vantar. Ingenting andras.

Bakgrund: Hetzner mejlade Max 2026-10-27 om tva kritiska sakerhetsluckor i PHP (php.net 2026-10-21). StartKlart kor Python (Dockerfile FROM python:3.9-slim) och anvander inte PHP, men Max godkande 2026-10-27 en lasande kontroll av servern. Ingen kod andras, ingen deploy, inga paket installeras, ingen omstart.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WN, WO, WP, exakt de och inga andra.

## Regler
Las CLAUDE.md forst. All korning via bash scripts/k.sh. Mot servern BARA kommandona nedan, ordagrant, i ordning, varje en gang. Inga andra ssh-, scp- eller docker-kommandon. Inget apt install/upgrade, ingen omstart, inget skrivs pa servern. Hemligheter skrivs aldrig ut. Anvand aldrig ScheduleWakeup eller Monitor. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Fel: redovisa, ratta inte. Ingen commit behovs utom STATUS-rubriken i WP. Avsluta utan fragor.

## WN — forkontroll
Krav output/ko/293/KLAR eller AVBRUTEN (vanta inte pa nagot annat). git switch main, git pull --ff-only, HEAD = origin/main (visa). Skriv BASLINJE.

## WO — lasande kontroll
Kommandon (ordagrant):
bash scripts/k.sh ssh root@89.167.47.25 'dpkg -l | grep -i php || echo INGEN_PHP_PA_VARDEN'
bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "command -v php || echo INGEN_PHP_I_CONTAINERN"'
bash scripts/k.sh ssh root@89.167.47.25 'docker ps --format "{{.Image}} {{.Names}} {{.Status}}"'
bash scripts/k.sh ssh root@89.167.47.25 'lsb_release -ds; uname -r; ls /var/run/reboot-required 2>/dev/null || echo INGEN_OMSTART_KRAVS'
bash scripts/k.sh ssh root@89.167.47.25 'apt list --upgradable 2>/dev/null | grep -c -i security; apt list --upgradable 2>/dev/null | head -60'
Redovisa ra utdata. Sammanfatta: PHP pa vard (ja/nej), PHP i container (ja/nej), antal vantande uppdateringar varav sakerhet, om omstart kravs, Ubuntu-version och karna.
Nyckelord: PHP.

## WP — avslut
STATUS.md: '## ⏳ Session 294 (2026-10-27) — Lasande kontroll av VPS (PHP, uppdateringar)' overst, 'Senast uppdaterad: 2026-10-27 (session 294)', under 20000 byte, test_docs_storlek passerar; commit 'docs: session 294 lasande VPS-kontroll' + push main. granska.py --session 294 --bas <HEAD fran WN> sist; rapporten aven till output/korningar/294/rapport.md. Skriv ordet granska.
