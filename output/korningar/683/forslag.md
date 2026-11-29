Satt `LARM_MEJL_TILL` i `/opt/startklart-secrets/mejl.env` pa VPS nasta
deploy, annars loggas bara `[larm] mottagare saknas` och mejl skickas
aldrig. Namn, inte varde.
Overvag att later lagga till en enkel integrationskoll i
`scripts/diagnostik_prod.py` som verifierar att LARM_MEJL_TILL finns
satt - inte att den skickar nagot.
Taktens tider-lista i tak-raden kan vaxa om LARM_ANROP_PER_MINUT inte
nas och ingen rensning korer under langa sessioner; i praktiken rensas
vid varje anrop via filtret `nu - t <= 60.0`, sa inga stader behovs - men
en latt max-lista-lang (t.ex. 200) ger ett extra skyddsbalte.
