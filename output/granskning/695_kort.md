# Kort granskning session 695

## COMMITS
a3e3439 Ko 695: pilotkontrollen MATRIS for alla 11

## FALLNA KOMMANDON
- 2026-11-29T13:42:36Z exit=1 python3 scripts/pilotklart.py --ut output/pilotklart_695

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_pilotklart.py (HEAD)
  - gammal: assert set(MATRIS.keys()) == {'0115', '0117', '0160', '0162', '0188'}
  + ny: assert set(MATRIS.keys()) == {

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BGX - MATRIS
Status: AVVIKELSE (7/11 PASS; 4 FAIL redovisas som AVVIKELSE enligt spec)
## BGY - tester och commit
Status: OK

## FORSLAG
- Komplettera `startklart/data/byggr/0123.json`, `0163.json`, `0186.json`, `2380.json` med `etjanst_falt`-block (falt_id, etikett per logiskt falt) utifran BankID-kartlaggningarna. Nar det ar gjort blir 10/11 PASS. 2321 och 2580 passerar bara med tom lista (ingen separat plattform i kod).
- Kartlaggning behover verifiera falt_id-formatet for 0123 (JA-BYGG-PBL), 0163 (SOLL-BYGG-PBL), 0186 (eservice.lidingo.se/PBL), 2380 (minut.ostersund.se/PBL). Krysruta for "fasad_paverkas" ar bekraftad som Ja/Nej i alla fyra kartlaggningar.
- 2321 Are: utreda om pilotkontrollen bor koras alls, eller bytas mot blankett-validering (byggenheten@are.se). Nuvarande MATRIS validerar bara ZIP.
- 2580 Lulea: egen plattform (login.grandid.com + Open ePlatform eldstadstjanst), eldstadsanmalan som egen tjanst. MATRIS-nycklar for 'etjanst_falt_med_id' behover troligen en annan struktur (kryssrutor + 'Anmalan'-steg).
