# Kort granskning session 734

## COMMITS
2df5d6c Ko 734: test 463 oberoende av servermiljo

## FALLNA KOMMANDON
- 2026-12-01T16:44:50Z exit=2 grep -n eld-nockhojd-rad /Users/max/StartKlart/index.html
- 2026-12-01T16:45:21Z exit=1 .venv/bin/python -m pytest tests/test_fasad_forhandsvisning_463.py -rs -v
- 2026-12-01T16:45:32Z exit=127 .venv/bin/pytest --version

## SVITEN
- 2026-12-01T17:21:08Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLA - orsak - Status: OK
## BLB - rattning - Status: AVVIKELSE
## BLC - commit - Status: OK

## FORSLAG
- Rotorsak till flakyn i `tests/test_ordning_steg3_284.py::test_sektionsordning_steg3_visuellt` resp. `test_f_kundflode_0_samma_beteende_som_a` ar `wait_for_function('ELD_VARUMARKEN && ELD_VARUMARKEN.length > 0')` utan egen timeout (default 30s). Nar flera xdist-workers samtidigt begar `/api/produkter/varumarken` kan Neon-poolen eller rendering slo over 30 s. Forslag: mocka `/api/produkter/varumarken` i `_mock()` i `tests/test_ordning_steg3_284.py` (samma monster som 463) eller hoj timeout i `_starta_steg2`. Hor inte till 734 - skickas till ny session.
- 25 vs 21 skipped mellan ko-server och Mac: nar ko-servern provas igen bor `pytest -rs` kora parallellt och redovisa skip-radernas skillnad. Hor inte till 734.
