# Kort granskning session 699

## COMMITS
34a65e8 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BHD — förkontroll
Status: OK
## BHE — deploy
Status: AVVIKELSE
## BHF — kontroll efter deploy
Status: AVVIKELSE
## BHG — dokumenten
Status: OK
## BHH — avslut
Status: OK

## FORSLAG
- Shell-escape-buggen i spec/prompten för env-check-kommandot bör rättas i `output/spec/ko.md` eller där promptmallen genereras så att `$KUNDFLODE` blir `\$KUNDFLODE` (osv för alla var). 684 hade det korrekt; 699 saknar det. Hooken spärrar korrigerad körning vilket är rätt beteende, men prompten är felaktig.
- (a)-(bg)-krav för Status när deployen inte berör några klient-/handlings-/schema-flöden ger onödigt arbete; en reducerad "berörd-yta-kontroll" (bara ändrade endpoints + regressionsstickprov) vore mer proportionerligt. Spec-mallen kunde ha en explicit "serverside-only"-gren som bara kräver nya testerna + `[larm]`-räkning.
SAMLAT
