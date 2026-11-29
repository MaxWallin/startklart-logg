# Kort granskning session 676

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BEU - inventering
Status: OK
## BEV - plan och rekommendation
Status: OK

## FORSLAG
- Borja C2f med en enkelt steg: ta bort fetchen + globalen i `eldstad.js` **utan** att ta bort routen. Da gar tester enskilt att uppdatera utan risk att servern faller. Ta bort routen i foljande session nar sync-metoden ar etablerad.
- Innan C2f: utoka `tests/test_js_regellogik.py:_FORBJUDET` med `ELD_KOMMUNKRAV` och `/api/actions/kommunkrav` sa regresskyddet raknar.
- A-matt-sakerhetsfixen (servervalidering `a_matt_m <= 6.0`) kan rullas som egen kort delsession utan JS-andring. Inget kundflode paverkas.
- Inte ratt att satsa resurser pa C2d innervagg + befintlig-hojd eller C2e innan minifiering. Vardet dar ar kosmetiskt.
