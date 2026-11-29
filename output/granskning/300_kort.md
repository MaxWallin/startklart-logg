# Kort granskning session 300

## COMMITS
a33ecaa feat(session300): pilotruta pa startsidan flyttas in i #view-cats (ratting efter 292)

## FALLNA KOMMANDON
- 2026-10-27T17:52:52Z exit=2 grep -n pilot-info\\\|pilot-kodruta\\\|pilot-form\\\|pilot-fel\\\|data-pilotbox\\\|data-kodruta static/pilot.js
- 2026-10-27T17:54:09Z exit=1 ls startklart/pilotadmin.json data/pilotadmin.json config/pilotadmin.json
- 2026-10-27T17:55:11Z exit=1 python3 scripts/bilder_300.py
- 2026-10-27T18:45:49Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-27T18:43:02Z  2772 passed, 5 skipped, 57 warnings in 2467.76s (0:41:07)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_pilotruta_bara_startsidan_300.py (ny)

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh rm tests/test_pilotruta_bara_startsidan_299.py

## STATUS PER BETECKNING
## XG — baslinje (BASLINJE)
Status: OK.
## XH — rutan bara pa startsidan (pilot-info)
Status: OK.
## XI — tester och avslut (granska)
Status: OK.

## FORSLAG
- Hooken for Bash spärrar `cd <abs>` eller andra oskyldiga kombinationer som normalt vore ok i read-only-skripten (upptacktes inte denna session, men `scripts/baslinje.py` STOPP pa okommiterade _tillatna_ 299-overtag ger alltid STOPP + manuell `--ny`); en flagga `--tillat-okommiterat` eller en namnd `TILLATEN_OVERTAG`-fil skulle sanka risken for att man rensar logg i onodan.
- `scripts/bilder_300.py` upprepar in-process-fixturen fran testerna. Overvag en gemensam fixture i `tests/_pilot_fixtures.py` som bade testerna och ett bild-skript importerar (minskar risk for drift mellan verifiering och bild).
- `test_html_pilot_rutor_ligger_inte_utanfor_vyerna` (strukturtest) ar grabbt knutet till den specifika stangraden `</div>\n\n  <div id='pilot-bakom'`; om `pilot-bakom` nagonsin tas bort faller testet. En `data-view="startsida"`-attribut pa `#view-cats` + querySelector-baserad kontroll vore mer robust.
HEAD lokalt: `a33ecaa`
origin/main: `a33ecaa`
VPS: ej kontrollerad.
