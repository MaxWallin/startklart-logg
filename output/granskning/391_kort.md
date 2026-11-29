# Kort granskning session 391

## COMMITS
687b428 docs(session391): kartlaggning stosmatt 68 Contura

## FALLNA KOMMANDON
- 2026-11-04T13:18:57Z exit=1 ls output/kartlaggning_391/
- 2026-11-04T13:19:32Z exit=1 python3 output/kartlaggning_391/select_68.py
- 2026-11-04T13:23:00Z exit=1 python3
- 2026-11-04T14:10:42Z exit=1 git add STATUS.md docs/status_arkiv.md output/kartlaggning_391/ output/spec/391_kartlaggning_resultat.md output/korninga

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JE — kartlaggning
Status: OK (KARTLAGGNING genomford; 68 rader grupperade G1-G4).
## JF — avslut
Status: OK.

## FORSLAG
1. Skriv skriptet `scripts/skriv_rokror_391.py` (kopia av `skriv_rokror_388.py`) som satter de 48 G1-raderna till `rokror_diameter_mm = 150` + kalla `Contura 2026-11-04 (stos enligt anvisning)`. Dry-run default, `--apply --bekrafta 48` kraver Max Godkanns.
2. Lagg till ny rad i `docs/ref/rokror_dop_tackning.md`: `Inlast i registret <datum> (session <NNN>): 48 Contura G1 (stos 150 mm i anvisning)` nar skrivningen genomforts.
3. De 10 G2-raderna behover egna skrivningar med varsin kalla (125/126/200). Lagg upp som separat session efter G1.
4. De 10 G4-raderna (kakelugnar/kassetter): utred om de ens behover `rokror_diameter_mm` i registret, eller om de ar dolda/undantagna i UI:t idag. Deras DoP delas pa seriens blad och de har ingen stos_ytterdiameter_mm.
HEAD lokalt: 687b428794367ad4ffee702db8a06385d9427f18
origin/main : 687b428794367ad4ffee702db8a06385d9427f18
VPS         : ej kontrollerad
