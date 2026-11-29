# Kort granskning session 683

## COMMITS
a743ab7 Ko 683: larm vid onormal anvandning per pilotkod

## FALLNA KOMMANDON
- 2026-11-28T16:54:18Z exit=127 python -m pytest tests/test_larm_683.py -x --tb=short
- 2026-11-28T16:54:21Z exit=1 python3 -m pytest tests/test_larm_683.py -x --tb=short
- 2026-11-28T16:54:52Z exit=1 python3 -m pytest tests/test_larm_683.py -x --tb=short

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_larm_683.py (ny)
- Edit tests/test_larm_683.py (ny)
  + ny: assert tak.rakna_kommun(_PID, '%04d' % i) is False
- Edit tests/test_larm_683.py (ny)
  + ny: assert tak.rakna_generering(_PID) is False
- Edit tests/test_larm_683.py (ny)
  + ny: assert len(mejl) == 1

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFP - kod
Status: OK
## BFQ - tester
Status: OK
## BFR - svit och commit
Status: OK

## FORSLAG
- Satt `LARM_MEJL_TILL` i `/opt/startklart-secrets/mejl.env` pa VPS nasta
deploy, annars loggas bara `[larm] mottagare saknas` och mejl skickas
aldrig. Namn, inte varde.
- Overvag att later lagga till en enkel integrationskoll i
`scripts/diagnostik_prod.py` som verifierar att LARM_MEJL_TILL finns
satt - inte att den skickar nagot.
- Taktens tider-lista i tak-raden kan vaxa om LARM_ANROP_PER_MINUT inte
nas och ingen rensning korer under langa sessioner; i praktiken rensas
vid varje anrop via filtret `nu - t <= 60.0`, sa inga stader behovs - men
en latt max-lista-lang (t.ex. 200) ger ett extra skyddsbalte.
