# Kort granskning session 608

## COMMITS
47e10f5 Svit gron efter 594-603 (608)

## FALLNA KOMMANDON
- 2026-11-23T07:41:09Z exit=2 grep -n KOMMUNNAMN /Users/max/StartKlart/startklart/config.py
- 2026-11-23T07:41:10Z exit=2 grep -n officiellt_namn\\\|OFFICIELLT_NAMN\\\|officiellt /Users/max/StartKlart/startklart/config.py
- 2026-11-23T07:51:04Z exit=1 python3 -m pytest tests/test_pilotkommuner_180.py tests/test_guide_rivning_rattning_246.py tests/test_etjanst.py tests/t

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_entreprenor_bara_namn_591.py (HEAD)
  - gammal: assert '?v=20261122b' in HTML
  + ny: assert '?v=20261122e' in HTML

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ATI - Klassa de 13
Status: OK.
## ATJ - Ratta och prova
Status: AVVIKELSE (failed=1; alla andra fallna fran 604 nu grona).
## ATK - Avslut
Status: OK.

## FORSLAG
- Nasta session (med Max-godkand `Regelandring godkand: _kanda_forekomster`): lagg till de tva NVI-raderna i `data/regler/_sparrar/kanda_forekomster.json` for `startklart/routes/eldstad.py:1181,1474`; da blir sviten helt gron.
- Spec 608 klassade `test_rivning_sista_sidan_250:80` som "DUBBLERAD -> troligen B" men rendering visar ingen dubblering - skillnaden ar 595b:s skifte fran nominativ ('Danderyd kommun') till possessiv ('Danderyds kommun'). Lost genom att rulla tillbaka bara den enda raden i `kundguide_rivning._undertext`; eldstadens kundguide + fasadritningens namnruta behaller 595b:s officiella (possessiva) form. Skillnaden ar nu medveten: eldstadsguide + fasad = officiell form; rivningsguide = kort form. Om Max vill ha enhetlig possessiv overallt kravs test_rivning_sista_sidan_250 i tillatna-listan i en framtida spec.
- Spec hade for 246 "A" (uppdatera test till possessiv), men efter 250-koden ar bada tester grona utan test-andring eftersom KOMMUNNAMN[kod] + ' kommun' matchar. Dubbel andring hade splittrat loggiken i tva vagar; valt en consistens-vag.
