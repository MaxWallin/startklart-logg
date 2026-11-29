Skriv skriptet `scripts/skriv_rokror_391.py` (kopia av `skriv_rokror_388.py`) som satter de 48 G1-raderna till `rokror_diameter_mm = 150` + kalla `Contura 2026-11-04 (stos enligt anvisning)`. Dry-run default, `--apply --bekrafta 48` kraver Max Godkanns.
Lagg till ny rad i `docs/ref/rokror_dop_tackning.md`: `Inlast i registret <datum> (session <NNN>): 48 Contura G1 (stos 150 mm i anvisning)` nar skrivningen genomforts.
De 10 G2-raderna behover egna skrivningar med varsin kalla (125/126/200). Lagg upp som separat session efter G1.
De 10 G4-raderna (kakelugnar/kassetter): utred om de ens behover `rokror_diameter_mm` i registret, eller om de ar dolda/undantagna i UI:t idag. Deras DoP delas pa seriens blad och de har ingen stos_ytterdiameter_mm.
HEAD lokalt: 687b428794367ad4ffee702db8a06385d9427f18
origin/main : 687b428794367ad4ffee702db8a06385d9427f18
VPS         : ej kontrollerad
