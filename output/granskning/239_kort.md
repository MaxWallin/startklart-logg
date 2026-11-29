# Kort granskning session 239

## COMMITS
83469cd feat(session239): rattningar i materialsteget: valrutor, zip-namn och PDF-overlapp

## FALLNA KOMMANDON
- 2026-10-21T15:20:07Z exit=2 python3 scripts/baslinje.py
- 2026-10-21T15:25:45Z exit=1 python3 -m pytest tests/test_rivning_materialsteg_239.py tests/test_rivning_materialsteg_237.py tests/test_beteckning_fo
- 2026-10-21T16:03:43Z exit=1 ps -p 48030 -o pid\,etime
- 2026-10-21T16:06:48Z exit=1 python3 -m pytest tests/test_docs_storlek.py -v

## SVITEN
- 2026-10-21T16:03:42Z  2495 passed, 1 skipped, 59 warnings in 1904.25s (0:31:44)

## TESTANDRINGAR
- Write tests/test_rivning_materialsteg_239.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NU — baslinje
## NV — rattning
## NW — kontroll i webblasaren
## NX — avslut

## FORSLAG
1. **Delad valrutekomponent** (S, Claude): `static/js/eldstad.js` har flera eldByggValj/eldRumValj/eldVaningValj som alla upprepar samma seg-btn-aktiveringslogik. En gemensam `segBtnValj(gridId, value)` i `wizard.js` eller `common.js` skulle kortna varje forekomst med ~15 rader och gora framtida valrutor i andra floden (attefall, solceller, rivning) till en-radare. Nytta: minskar duplicering. Risk: liten — rent lokal refaktor.
2. **Material-radernas Ja/Nej/Vet ej som samlad komponent** (S, Claude): rivningens 10 materialrader renderar exakt samma HTML-mall varje gang. Lyft ut en `renderMaterialRad(k, namn)`-funktion i rivning.js — nyttjas aven om fler kategorier laggs till langre fram (t.ex. radon, isolering). Nytta: enklare utbyggnad. Risk: ingen.
3. **PDF-overlappsregression via automatiserat test** (S, Claude): `test_pdf_inga_textrutor_skar_varandra_horisontellt` i session 239 skulle kunna lyftas till en gemensam `tests/_pdf_overlap.py`-hjalpare och koras pa alla rivnings- och eldstadspdf:er. Nytta: tidig varning nar en ny generator-rad adderas som overfloder en cell. Risk: ingen.
