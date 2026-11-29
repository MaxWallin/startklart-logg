# Kort granskning session 208

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-19T17:34:16Z exit=1 python3 -c $'\nimport os\nimport sys\nsys.path.insert(0, \'.\')\nfrom dotenv import load_dotenv\nload_dotenv()\nimport p
- 2026-10-19T17:34:20Z exit=1 python3 -c $'\nfrom startklart.config import DATABASE_URL\nprint(\'has url:\', bool(DATABASE_URL))\n'
- 2026-10-19T17:34:27Z exit=1 python3 -c $'\nfrom startklart.config import NEON_DATABASE_URL\nimport psycopg\nwith psycopg.connect(NEON_DATABASE_URL) 
- 2026-10-19T17:35:05Z exit=1 ls scripts/skriv_rokror_207.py
- 2026-10-19T17:35:39Z exit=1 lsof -i :8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JD — baslinje
Status: STOPP (spec-preconditions JD ej uppfyllda)
## JE — forifyllning
Status: EJ KORD (JD stoppade — ingen forifyllning av "tillverkarens uppgift" ar meningsfull utan 48 Contura-rokrorsdiametrar i registret).
## JF — tester och skarmbilder
Status: EJ KORD (ingen `rokror_forifylld.png` producerad — berodde pa JE som i sin tur berodde pa JD).
## JG — avslut
Status: STOPP (ingen commit, ingen push, ingen STATUS.md-uppdatering — JD stoppade).

## FORSLAG
1. Kor session 207 pa nytt via ko-mekanismen (promptens `--apply`-rad behover sta ordagrant i prompten; AVVISAD-filen i `output/ko/207/` ska tas bort fore ny KOR). Verifiera darefter 48 Contura-eldstader via SELECT fore session 208 startas om. Nytta: utan rokror_diameter_mm i registret saknar JE/JF-arbetet verklig data.
2. Lagg `scripts/e2e_<NNN>_*.py` i `scripts/sessionsskript/` eller lat `scripts/gallra_lokalt.py --radera` ta bort obekraftade sessionsspecifika skript som `scripts/e2e_203_kakelugn.py` och `scripts/tid_203.py`. Nytta: baslinjen stoppar inte framtida sessioner pa artefakter som ingen tidigare session stadade undan. Risk: om Max villar spara sadant lokalt behovs ett undantag.
3. Lagg till en pre-check i `scripts/ko/bevakare.py` som varnar nar en spec-rad av formen `output/ko/<NNN>/KLAR ska finnas` refererar till en session utan `KLAR`. Nytta: beroenden mellan sessioner upptacks fore kon startar och sparar en falld JD. Risk: for stramt kan avvisa giltiga beroenden som ska losas manuellt.
---
HEAD lokalt: 02075b534ef7db618ed8dec06284a8908315ece1
origin/main: 02075b534ef7db618ed8dec06284a8908315ece1
VPS: ej kontrollerad.
