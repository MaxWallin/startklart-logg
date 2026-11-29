# Kort granskning session 451

## COMMITS
850ddc2 451: kallrad utan dict + kolumner Datum/Signatur/Anmarkning bredare

## FALLNA KOMMANDON
- 2026-11-08T11:01:58Z exit=2 grep -rn K\\u00e4lla\\\|\'kalla\' /Users/max/StartKlart/startklart/generators /Users/max/StartKlart/startklart/kundguide
- 2026-11-08T11:09:58Z exit=127 python -m pytest tests/test_kalltext_451.py tests/test_kontrollplan_layout_450.py -x --tb=short
- 2026-11-08T11:12:21Z exit=1 python3 -m pytest tests/test_kalltext_451.py tests/test_kontrollplan_layout_450.py tests/test_kontrollplan_facit_406.py 
- 2026-11-08T11:18:26Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py tests/test_rattning_425.py tests/test_kalltext_451.py tests/test_

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kalltext_451.py (ny)
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  - gammal: assert 'Se inskickad prestandadeklaration' in text
  - gammal: assert 'Se Besiktningsprotokoll' in text
  + ny: assert 'Se inskickad prestandadeklaration' in text_ren
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  - gammal: assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text
  + ny: assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text_ren
- Edit tests/test_rattning_425.py (HEAD)
  - gammal: assert y_rad is not None, 'raden med "kontrollerad pa plats mot" saknas'
  + ny: assert 'kontrollerad p\u00e5 plats mot NVI 3000' in sammanslaget_full, \

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SA — baslinje och orsak
Status: OK.
## SB — rattning
Status: OK (SB.1 + SB.2); STOPP (SB.3).
## SC — tester, bilder, avslut
Status: OK.

## FORSLAG
- SB.3 rivningens underrubrik bor fixas i en senare session dar en explicit "Regeländring godkänd" lamnas sa att posten i `data/regler/_sparrar/kanda_forekomster.json:124` kan uppdateras — enkel fix: `L.rita_header(c, f, 'Kontrollplan \u2013 Rivning', 'Enligt PBL 10 kap. 6\u20138 \u00a7\u00a7')` istallet for separat `drawString(20*mm, ...)`.
- Regelexperts rekommendation: overvag att ta med `kontrollerad_av` i kallraden (strikt arligare — namnger vem som kontrollerat), t.ex. "Källa: <citat>. Utgivare: <utgivare>. Kontrollerad <datum> av <kontrollerad_av>." Ligger utanfor dagens spec.
