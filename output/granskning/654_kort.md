# Kort granskning session 654

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T00:15:27Z exit=1 ls /Users/max/StartKlart/output/utredning_654/ /Users/max/StartKlart/output/korningar/654/
- 2026-11-27T00:26:26Z exit=1 bash -c diff -u --label a/scripts/ko/vakt.py --label b/scripts/ko/vakt.py /Users/max/StartKlart/scripts/ko/vakt.py /User

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BCC - fakta
Status: OK.
## BCD - orsak och forslag
Status: OK.

## FORSLAG
- Applicera `output/utredning_654/bevakare.patch` (en-rads regex-fix i `scripts/ko/vakt.py`) i en kommande session som har deploy-godkannande for scripts/.
- Overvag ocksa att `_bevakare_tyst` kompletteras med `pgrep -f 'claude -p'` som fallback - sa ar den robust mot framtida namnmonster bortom `\d+[b-z]?`.
- Overvag att lagga ett test `tests/test_vakt_sessionsnamn.py` som verifierar att `_lista_pagar` listar en `654x`-mapp.
