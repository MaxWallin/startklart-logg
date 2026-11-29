# Kort granskning session 348

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-31T14:04:38Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DJ — rattning
STOPP: specen kraver kodandring (inputmode numeric -> decimal pa fyra nummer-falt
## DK — avslut

## FORSLAG
1. Uppdatera specen `output/spec/348_nummerfalt_iphone_tangentbord.md` sa att
`tests/test_rivning_heltal_snurra_227.py` star i `Tillatna testandringar:`
(en-rads-byte av regex-matchningen `inputmode='numeric'` -> `inputmode='decimal'`
pa rad 63). Nytta: lat Claude slutfora rattningen i en ny session. Risk: ingen,
bytet ar sprotklat testdata.
2. Lagg till en gemensam `tests/_html.py` helpers som returnerar aktuell
inputmode-forvantan ur en enda konstant, sa att framtida input-mode-byten inte
kraver andringar i flera testfiler. Nytta: enda stalle. Risk: liten
refactor-kostnad.
3. Kor granska.py-steget tidigt (t.ex. efter DJ) nar sessionen STOPPAS, sa att
`output/granskning/<NNN>.md` finns aven for avbrott. Nytta: hooken slapper
igenom STOPP-rapporten. Risk: ingen, redan gjort i denna session men vart att
dokumentera.
HEAD lokalt: 4940641d4ca8106c16c3350a6bf3b1fb379a01f1
origin/main: 4940641d4ca8106c16c3350a6bf3b1fb379a01f1
VPS: ej kontrollerad.
