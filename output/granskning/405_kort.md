# Kort granskning session 405

## COMMITS
c038659 docs: kartlaggning regler (session 405)

## FALLNA KOMMANDON
- 2026-11-05T14:36:55Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-05T14:38:45Z exit=1 git add STATUS.md docs/status_arkiv.md output/spec/405_kartlaggning_resultat.md

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LA — Kontrollplanen
Status: OK.
## LB — Skorstenshöjden
Status: OK.
## LC — Regelregister och avslut
Status: OK.

## FORSLAG
- NVI 3000: Session A (ren regel i `startklart/rules/nvi3000.py` + `tests/test_nvi3000.py`) ger facit som regel innan generatorn ändras — risk: ingen; nytta: lathunden låses i test innan UI rör sig.
- Regelregister: lägg första JSON-filen `data/regler/kontrollplan_eldstad.v2.json` och hook som failar `tests/test_docs_storlek.py`-liknande om `senast_kontrollerad` > 183 dagar — nytta: en regelrotation per halvår utan manuell påminnelse; risk: DO-filen måste stämma med facit (behöver Maxs OK per rad).
- Kontrollplan-rader bevakas inte av test. En `tests/test_kontrollplan_eldstad_rader.py` som räknar rader + bevakar kolumnrubrikerna hindrar att ändringar sprids osynligt — nytta: regression upptäcks; risk: extra PDF-parsing ökar sviten.
