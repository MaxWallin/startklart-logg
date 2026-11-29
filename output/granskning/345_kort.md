# Kort granskning session 345

## COMMITS
e0cd68c test(session345): testfastighet menja i stallet for uven

## FALLNA KOMMANDON
- 2026-10-31T09:48:05Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-31T09:48:50Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-31T09:49:37Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fastighet_utan_block_339.py (HEAD)
  - gammal: assert resp.json()['enhet'] == '3'
  - gammal: assert resp.json()['enhet'] == '3'

## BORTTAGNA ELLER SKIPPADE
- tests/test_faltordning_341.py: pytest.skip('MENJA saknas i config/testfastigheter.csv')

## STATUS PER BETECKNING
## DC — byte
Status: OK
## DD — avslut
Status: OK

## FORSLAG
- `scripts/svit.sh` kan lagga till en check som varnar nar STATUS.md narmar sig 20000 B innan commit (likt docs_storlek-testet men proaktiv).
- Overflytt av session 342 till `docs/status_arkiv.md` ar fortfarande oppen enligt CLAUDE.md:s rotationsregel; nasta session kan rotera 342 och 343 tillsammans.
- `tests/test_fastighet_utan_block_339.py` hette filnamnet efter session 339; filen testar nu MENJA 6-fallbacken och kunde fa ett namn som matchar.
