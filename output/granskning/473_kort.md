# Kort granskning session 473

## COMMITS
99e0465 473: ren skorstenssektion efter registerval i kundflodet (KUNDFLODE=1)

## FALLNA KOMMANDON
- 2026-11-09T19:04:30Z exit=1 ls /Users/max/StartKlart/output/granskningar/
- 2026-11-09T19:05:02Z exit=127 python -c $'\nimport sys\nsys.path.insert(0, \'.\')\nfrom startklart.rules.kommunkrav import hamta_krav\nfor k in (\'016
- 2026-11-09T19:05:07Z exit=1 python3 -c $'\nimport sys\nsys.path.insert(0, \'.\')\nfrom startklart.rules.kommunkrav import hamta_krav\nfor k in (\'01
- 2026-11-09T19:13:45Z exit=1 python3 /Users/max/StartKlart/scripts/bilder_473.py
- 2026-11-09T19:18:40Z exit=1 git add STATUS.md docs/status_arkiv.md static/index.html static/js/eldstad.js scripts/bilder_473.py tests/test_skorsten_

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skorsten_ren_473.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VE — baslinje
Status: OK. Nyckelord: BASLINJE.
## VF — rattning
Status: OK. Nyckelord: rattning.
## VG — tester, bilder, avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Nar skorsten-registret far auto-attach av DoP (specs `dop_file_url`),
komplettera `startklart/routes/eldstad.py` med samma `_storage.get`-logik
som eldstaden; UI-sidan ar redan foreberedd via `mod.dop_file_url`-testet
i `_skToggleDop(!mod.dop_file_url)`.
- I 'Min modell finns inte'-laget visas idag DoP + manuella falten, men
CE-markt + Material + Ytter + Max-temp ar fortfarande dolda via
`_eldKundflodeDoljSkorstenExtra`. Overvag en liten hint 'Vi fragar bara
om det vi maste ha' sa kunden inte oroar sig for att nagot saknas.
