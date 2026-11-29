# Kort granskning session 257

## COMMITS
4001fde feat(session257): laddningsindikator Hamtar flygbild i rivningens karta

## FALLNA KOMMANDON
- 2026-10-23T15:08:04Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py -v
- 2026-10-23T15:09:30Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py -v
- 2026-10-23T15:14:12Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py -v
- 2026-10-23T15:15:55Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py::test_laddning_syns_och_doljs_vid_load -v
- 2026-10-23T15:16:31Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py -v
- 2026-10-23T15:18:02Z exit=1 python3 -m pytest tests/test_rivning_pilot_laddning_257.py -v
- 2026-10-23T16:07:08Z exit=1 python3 -m pytest tests/test_rivning_karta_238.py -v
- 2026-10-23T17:01:16Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-23T16:07:04Z  1 skipped (hel svit)
- 2026-10-23T16:57:42Z  2609 passed, 1 skipped, 59 warnings in 2619.93s (0:43:39)

## TESTANDRINGAR
- Write tests/test_rivning_pilot_laddning_257.py (ny)
- Edit tests/test_rivning_pilot_laddning_257.py (ny)
  + ny: assert u is True, 'laddning saknas under fordrojning'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QN — baslinje
## QO — andringar
## QP — avslut

## FORSLAG
- (C) BankID-meningen i rivningens pilotruta kan levereras i nasta
session som en specpunkt dar prompten uttryckligen listar
`tests/test_rivning_pilotruta_227.py` under "Tillatna
testandringar:" sa att `_MAX_TEXT`-konstanten och de tva
assertionerna kan uppdateras samtidigt som JS andras. Nytta: oppnar
for sessionens egentliga mal utan att bryta testregeln. Risk: en
specpunkt till som Max maste skriva.
- Laddningsindikatorns inlineade CSS kan brytas ut till en
`.rv-ortofoto-laddning`-klass i `static/css/main.css` i en senare
stadaresession om fler kartlagers-overlays behovs. Nytta: enklare
styling, lattare att andra. Risk: inlined CSS fungerar som den ar;
tjanar lite pa att vanta tills behov uppstar.
HEAD lokalt: `4001fde894080fb17b86b94b18c344ac9fcfbb4c`
origin/main: `4001fde894080fb17b86b94b18c344ac9fcfbb4c`
VPS: ej kontrollerad.
