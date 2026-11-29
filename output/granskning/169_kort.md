# Kort granskning session 169

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T05:37:37Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-17T05:37:56Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --rokkanal befintlig --takform sadeltak --vagghojd
- 2026-10-17T05:45:22Z exit=1 bash -c which pdftoppm\; pdftoppm -r 150 -png output/e2e_prod_169/0160/fasadritning.pdf output/e2e_prod_169/0160/fasadri
- 2026-10-17T05:45:28Z exit=1 python3 -c $'\nimport pypdf\nfrom pdf2image import convert_from_path\ntry:\n    imgs = convert_from_path(\'output/e2e_pr
- 2026-10-17T05:47:14Z exit=1 grep -o Du \\u00e4r en del av piloten /tmp/sk_root.html
- 2026-10-17T05:54:41Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T05:22:44Z  2211 passed, 1 skipped, 54 warnings in 847.93s (0:14:07)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. e2e_prod.py: när takform-argument anges men vägghöjd/taklutning/skorsten saknas, borde skriptet inte försöka fylla gömda fält (det gör det idag, föll session 169). Alternativt att skriptet klickar "Justera" automatiskt när ett värde ska fyllas. Nytta: enklare att köra med explicita värden; risk: ändrar skriptets kontrakt, kräver sessionsgodkännande.
2. Granska.py-loggkedjan drar in alla arkivloggar sedan basen. Deploy-sessioner får därför alltid med fallna kommandon från de utvecklingssessioner som deployas. Överväg flagga `--bara-denna-session` som filtrerar på sessionsstart (första tidsstämpeln i aktuell k.log). Nytta: tydligare rapport; risk: döljer kedjor när session återupptas.
3. pdftotext och pdftoppm saknas på utvecklingsmaskinen (session 169 använde pypdf och PyMuPDF istället). Lägg till `brew install poppler` i setup-instruktioner. Nytta: scripts/e2e_prod.py och ad hoc-granskning får samma verktyg som VPS; risk: ingen.
