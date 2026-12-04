# Kort granskning session 769

## COMMITS
f27414c Ko 769: generator sektion.py + mattlinje.py (fristaende, ingen kundpaverkan)

## FALLNA KOMMANDON
- 2026-12-03T20:00:32Z exit=2 grep -l rita_fasadritning tests/
- 2026-12-03T20:35:23Z exit=2 grep -n etiketter_overlapp\\\|iphone docs/CLAUDE\*
- 2026-12-03T20:35:28Z exit=2 grep -i test_etiketter_overlapp\\\|iphone_oinzoomat_mitt\\\|instabila CLAUDE.md docs/ref/

## SVITEN
- 2026-12-03T20:34:56Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_sektion_generator_769.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOS
Status: OK
## BOT
Status: OK
## BOU
Status: OK
## BOV
Status: OK
## BOW
Status: OK
## BOX
Status: OK

## FORSLAG
- Nasta session (BC enligt 766 avsnitt 8): koppla produktregistrets
tillverkartexter (Premodul avstand till brannbart, NVI 3000 stag-
not) till sektionsgeneratorns `Genomforingar`- och `Not 1`-grupper.
- Fasadritning.py har kvar tillvaganga i sektion.py via import; en
framtida refaktor som flyttar delade primitiver till
`startklart/generators/ritprimitiver.py` (ny modul) skulle minska
cirkulara importrisker men bor vanta tills fler generatorer anvander
dessa.
- `mattlinje.py` anvands bara av sektion.py idag — nar fasadritning.py
eventuellt refaktoreras (session BD eller senare) bor fasaden ocksa
anropa `rita_mattlinje` for att eliminera `_matt_v` / `_matt_h`
dubbleringen.
