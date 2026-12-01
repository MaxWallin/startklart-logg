# Kort granskning session 709

## COMMITS
Gren: origin/natt/2026-11-30 (ur rapport.md)
8648e8f Skordare 709: andra pass via startsidan
082d0ff Skordare 706: andra pass for kommuner utan eldstadssida

## FALLNA KOMMANDON
- 2026-11-30T00:47:08Z exit=127 python -m pytest tests/test_skordare_621.py -x

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIC - grund
Status: OK. Gren natt/2026-11-30 checkoutad och up-to-date mot origin.
## BID - startsidelage
Status: OK. Nyckelord pass2_start. Lage B i andra_pass.py: hamtar webb,
## BIE - korning, kalibrering och avslut
Status: OK. Nyckelord SAMLAT. Alla 114 kandidater (4 lage A + 110 lage B)

## FORSLAG
- 2 av 6 vinnare ser ut som falska traffar vid stickprov: 0562 Finspang
(raddningstjanst/eldning, handlar om saker eldning hemma, inte anmalan)
och 2023 Malung-Salen ('bygg-och-plan', for generiskt). Ovriga 4 pekar
pa vedeldning/eldstad-sidor. ar_eldstadsspecifik godtar h1 med
eldstadsord eller tidig text, vilket tillater sidor som handlar om
eldning men inte anmalan. En framtida session kan skarpa narhetsregeln
(innehall_ar_eldstad_anmalan finns redan och ar strangare) for
pass2_start innan en vinnare registreras, och darmed hoja precisionen.
- Pilot 0163 har 0/4 traffar (inga bilaga_rader pa sidan) - orord av 709
men vard att titta pa.
- 108 kommuner har nu markor 'behandlad utan vinnare'. Ett senare pass
(t.ex. via webbsokmotor eller en platform-specifik gatare) kan ta
dessa vidare utan att konkurrera med 709.
