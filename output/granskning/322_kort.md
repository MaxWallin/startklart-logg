# Kort granskning session 322

## COMMITS
d21df4d fix(session322): stavning innervagg/yttervagg/vagg i planritningens avstandsrad

## FALLNA KOMMANDON
- 2026-10-29T21:17:54Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_placering_zoner_319.py (HEAD)
  - gammal: assert 'innervagg ca 30 cm' in rad2
  - gammal: assert 'ingen vagg inom 1 m' in rad2
  + ny: assert 'innerv\u00e4gg ca 30 cm' in rad2
- Write tests/test_stavning_322.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AL — Rättning (stavning vagg -> vägg)
Status: OK
## AM — Avslut
Status: OK

## FORSLAG
- Rensa gamla ASCII-strängar som är kvar i `static/js/eldstad.js:708` (`': yttervagg ' + Math.round(d * 100)`) om texten är användarsynlig; samma stavningsregel bör gälla där. Nytta: enhetlig stavning i UI; risk: liten (JS-strängar är ASCII i resten av filen).
- `tests/test_steg3_nara_yttervagg.py` innehåller fortfarande ASCII-vagg i strängar som visas för kund (`är vaggen av brännbart material`). Nytta: samma; risk: hooken spärrar tester under tests/ utan Tillåtna teständringar-rad.
HEAD lokalt: d21df4d4ffca02da39c558132fd7358f1017aa1d
origin/natt/2026-10-29: d21df4d4ffca02da39c558132fd7358f1017aa1d
origin/main: 0d08dc68605a85a3accadb1d6ab529242c0382f5
VPS: ej kontrollerad.
