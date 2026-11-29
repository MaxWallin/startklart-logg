# Kort granskning session 485

## COMMITS
27381d3 485: dry-run — fanga PERMETER 25 DoP-nr (No. vs Nr.) och Bet. 5 (O00)
7eed67b 485: dry-run av Premodul- och Schiedel-skorstens-DoP (ingen DB-skrivning)

## FALLNA KOMMANDON
- 2026-11-10T21:37:29Z exit=1 ls /Users/max/StartKlart/scripts/data/
- 2026-11-10T21:41:09Z exit=1 python3 -c $'\nimport pypdf\npaths = [\n    \'/Users/max/StartKlart/output/dop/schiedel/schiedel_DoP_PERMETER_SMOOTH_202
- 2026-11-10T21:47:35Z exit=1 python3 /Users/max/StartKlart/scripts/data/dryrun_485.py
- 2026-11-10T21:48:23Z exit=141 git log --oneline origin/main

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WW — kartlaggning
Status: OK
## WX — hamtning och utlasning
Status: OK
## WY — dry-run-lista, avslut
Status: OK

## FORSLAG
1. **Uppdatera de 5 Schiedel SMOOTH-raderna till `en_standard='EN 1856-1:2009'`** — den enda skillnaden mellan register och den nya DoP:en. Samtidigt kan `kalla_falt.en_standard`-radraden och `dokument.sha256` pekas om till `3411b2de..26ee` (2026-08-01-utgavan) om Max godtar.
2. **Hamta PERMETER SMOOTH AIR DoP separat** — DoP 034/b-DOP-2024-03-25 (sex registerrader) ligger inte pa `?snippet-id=3608`. Skicka med ratt URL i spec 486, alternativt lat ett skript falla tillbaka pa huvudsidan `/se/for-professionella/downloads`.
3. **PERMETER 25-316L** — bred produktlinje (DN 80-700, 7 beteckningar). Besluta scope innan registrering: vilka DN-storlekar + vilken beteckning (1/2/3/4/6/7, inte 5 som ar T200 = engangsrok) som Max vill saljas via pilotflodet.
4. **Bet. 4 och 5 i nya PERMETER SMOOTH 2026-08-01** ar nya alternativ (50 mm isolering + G25/G75 — kortare avstand till brannbart). Besluta om befintliga SMOOTH-rader ska uppdateras eller om de nya varianterna ska bli separata soknamn.
5. **Premodul: DoP-nr oforandrade men signeringsdatum 2026-04-13 ar nytt.** Ingen fakta-andring, men om `dokument.sha256` for Premodul-DoP:erna var lagrade mot aldre PDF-byte ar de nu reviderade. Jamfor sha256 fore apply.
