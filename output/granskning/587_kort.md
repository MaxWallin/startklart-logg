# Kort granskning session 587

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-22T00:02:34Z exit=2 python3 scripts/granska.py --bas origin/main

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQE — Gren (natt/2026-11-22)
Status: OK
## AQF — svit.sh: vagran vid KUNDFLODE=1-server (KUNDFLODE=1)
Status: OK
## AQG — Avslut (SAMLAT)
Status: OK

## FORSLAG
- svit.sh kor `ps -E` som ar BSD/macOS-flaggan. Pa Linux (VPS) finns `-E` inte;
dar returnerar `ps -E -p ... -o command=` tomt stderr och grep matchar inte,
sa vagran missar men ingenting hangs. Vill man att vagran ska fungera lika pa
Linux kan man las `/proc/<pid>/environ`. Lamnas orort for natten.
- Backlog prio 2 (583-regression): 17 fel i fas A nar lokal KUNDFLODE=1-server
redan lyste. Denna vagran forhindrar den regressionen.
