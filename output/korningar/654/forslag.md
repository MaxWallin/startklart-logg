Applicera `output/utredning_654/bevakare.patch` (en-rads regex-fix i `scripts/ko/vakt.py`) i en kommande session som har deploy-godkannande for scripts/.
Overvag ocksa att `_bevakare_tyst` kompletteras med `pgrep -f 'claude -p'` som fallback - sa ar den robust mot framtida namnmonster bortom `\d+[b-z]?`.
Overvag att lagga ett test `tests/test_vakt_sessionsnamn.py` som verifierar att `_lista_pagar` listar en `654x`-mapp.
