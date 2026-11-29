# Texter till 'du' med KUNDFLODE=1 (session 128, V6)

Alla andringar aktiveras endast nar `KUNDFLODE=1`. Med `KUNDFLODE=0`
(montorsflodet) ar texterna oforandrade.

| Fil | Rad | Fore | Efter (KUNDFLODE=1) |
|-----|-----|------|---------------------|
| static/index.html | 24 (pilotrutan via JS) | Under piloten skickar kunden sjalv in anmalan till kommunen, med det underlag som StartKlart tar fram. I nasta fas blir StartKlart ombud och skoter hela arendet at kunden. | Under piloten skickar du sjalv in anmalan till kommunen, med det underlag som StartKlart tar fram. I nasta fas blir StartKlart ombud och skoter hela arendet at dig. |
| static/index.html | 360 (eld-wiz-sub via JS) | Handlingar till kundens anmalan om installation av eldstad eller rokkanal. | Handlingar till din anmalan om installation av eldstad eller rokkanal. |
| static/js/eldstad.js | 856 | Steg for steg for kunden | Steg for steg for dig |
| startklart/generators/kundguide.py (via `texter`-override) | 'fatt' overrider rad 42 i kundguide_layout.py | Det har har du fatt i mejlet | Det har finns i zip-filen du laddade ner |
| startklart/generators/kundguide.py (via `texter`-override) | 'fragor' overrider rad 43 i kundguide_layout.py | Fragor? Kontakta din montor | Fragor? Kontakta <firma> (firma = montor_firma ur steg 2, 'firman' om tomt) |

## Mekanism
- HTML-texterna byts via `eldKundflodeSidtexter()` i `static/js/eldstad.js`
  som anropas pa `DOMContentLoaded` och las `/api/mejl/status.kundflode`.
- DOC_LIST-raden byts i `_eldRenderStep4` (laser `_KUNDFLODE`-variabeln).
- Kundguidens 'fatt' och 'fragor' overrids via `d['texter']` som
  `kundguide_layout.py` redan laser (rad 463-464). Ingen andring i layout.

## AVVIKELSE V6c - text endast i kundguide_layout.py
Spec: "Text som bara finns i startklart/generators/kundguide_layout.py
andras inte: lista den som AVVIKELSE med fil och rad."

De tva texter 'fatt' och 'fragor' ar statiska i kundguide_layout.py
(rad 42-43) och gar inte att andra utan att roral vid layout-filen.
Losningen i V6 ar att overridea via d['texter'] i generate_kundguide
(kundguide_layout.py:463-464 laser `d.get('texter', {})`). Faktisk
andring av _TEXTER-dicten i layout-filen gors inte.

## Oforandrat (KUNDFLODE=0)
- Alla texter har kvar sin fore-form nar `_KUNDFLODE === false`.
- Testet `test_frontend_pilot_j4.py` kor mot server med KUNDFLODE=0 by
  default och kraver den gamla 'kunden'-texten. Oforandrat.
