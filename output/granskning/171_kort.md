# Kort granskning session 171

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T08:38:20Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-17T08:43:56Z exit=2 bash -c $'for kod in 0160 0188 0115 0117 0162; do\n  pdftotext output/e2e_prod_171/$kod/kundguide.pdf output/e2e_prod_17
- 2026-10-17T08:45:32Z exit=1 python3 scripts/e2e_170.py --help
- 2026-10-17T08:46:44Z exit=1 python3 -c $'\nimport os, sys, time\nsys.path.insert(0, \'scripts\')\nfrom playwright.sync_api import sync_playwright\ni

## SVITEN
- 2026-10-17T08:22:40Z  2215 passed, 1 skipped, 54 warnings in 889.15s (0:14:49)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. `scripts/e2e_170.py` tar inte `--bas` — lägg till arg + env-skiftbart `BASE` i både `e2e_166.py` och `e2e_170.py` så mobilmätning kan göras direkt mot produktion i senare deploy-sessioner (idag krävdes monkey-patch). Nytta: enklare mobilbevis; risk: minimal, bara CLI-arg.
2. `pdftotext` saknas i den lokala miljön; pypdf fick ersätta och ett steg föll onödigt. Antingen installera poppler eller byt skriptens standardverktyg till pypdf. Nytta: färre falska fall i granska.py; risk: liten (pypdf är redan dependency).
3. `scripts/gallra_lokalt.py --radera` ingår i CLAUDE.md "Sessionens slut" men står inte i session 171:s DP-lista — överväg att alltid rulla med gallringen i deploy-sessioners DP, eller stryk kravet ur CLAUDE.md. Nytta: tydligare förväntningar; risk: ingen.
