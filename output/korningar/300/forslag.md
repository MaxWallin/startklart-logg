Hooken for Bash spärrar `cd <abs>` eller andra oskyldiga kombinationer som normalt vore ok i read-only-skripten (upptacktes inte denna session, men `scripts/baslinje.py` STOPP pa okommiterade _tillatna_ 299-overtag ger alltid STOPP + manuell `--ny`); en flagga `--tillat-okommiterat` eller en namnd `TILLATEN_OVERTAG`-fil skulle sanka risken for att man rensar logg i onodan.
`scripts/bilder_300.py` upprepar in-process-fixturen fran testerna. Overvag en gemensam fixture i `tests/_pilot_fixtures.py` som bade testerna och ett bild-skript importerar (minskar risk for drift mellan verifiering och bild).
`test_html_pilot_rutor_ligger_inte_utanfor_vyerna` (strukturtest) ar grabbt knutet till den specifika stangraden `</div>\n\n  <div id='pilot-bakom'`; om `pilot-bakom` nagonsin tas bort faller testet. En `data-view="startsida"`-attribut pa `#view-cats` + querySelector-baserad kontroll vore mer robust.
HEAD lokalt: `a33ecaa`
origin/main: `a33ecaa`
VPS: ej kontrollerad.
