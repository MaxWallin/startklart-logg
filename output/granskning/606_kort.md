# Kort granskning session 606

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T06:17:11Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_jotul_produktblad_606.py -x -v
- 2026-11-23T06:22:23Z exit=1 python3 -c $'\nimport json\nwith open(\'/Users/max/StartKlart/output/produktinfo/manifest.json\') as fh:\n    d = json.l

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_jotul_produktblad_606.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ATC - Gren och kallor
Status: OK
## ATD - Skorda och matcha
Status: OK
## ATE - Avslut
Status: OK

## FORSLAG
1. Laga `_matcha_modell` i hela registret: siffror ur "16510" slog tidigare pa "Contura 510" eftersom "kort"-kandidaten (modellnamn utan tillverkare-prefix) sokte pa 3-tecken-strangar. Nya `tillverkare=`-parametern i denna commit lappar lackan, men bakom finns ocksa 5 pre-existerande sha-dubbletter pa Contura - vard att undersoka om de speglar faktiska dubbletter i Contura-registret.
2. Lagg till Jotul-modeller i `data/produkt_modeller_lokal.json` (Facit-spec, kallor fran jotul.com). 57 SE-produkter ar kanda via sitemap. Kraver regelexpert-granskning + `_sparrar`-post enligt regelgaranti 434 om det ar en regelandring, annars vanlig granskning.
3. Hoj taket for skorda-jotul till 300 filer sa alla 57 produkter kommer med i en korning (nuvarande 150-cap tappade ca halften av modellerna). Tak-beraknas efter sha-dedup i stallet for fore - 150 unika filer motsvarar hela katalogen.
4. Inst_measure-filer ar i praktiken monteringsanvisning + matt + explosionsritning hopslagna. Jotul har inte separat monteringsanvisning-PDF i detta flode. Overvag en egen doktyp `matt_och_montering` eller acceptera overlappet.
5. Nuvarande `_hamta_jotul_alla` fetchar sitemap + alla 57 produktsidor igen i varje skorda-run - cacha HTML lokalt pa disk (ex: 24 h TTL) for att spara bandbredd mot Jotul.
