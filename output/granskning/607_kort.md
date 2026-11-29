# Kort granskning session 607

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T07:30:57Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_jotul_produktblad_606.py -x -q

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_jotul_produktblad_606.py (ny)
- Edit tests/test_jotul_produktblad_606.py (ny)
  + ny: self.assertEqual(len(urls), 1)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ATF — klassning och sprak
Status: OK
## ATG — hela katalogen
Status: OK
## ATH — avslut
Status: OK

## FORSLAG
1. 'forsakran' kan infogas i `_REGISTRETS_DOKTYPER` och `migrations/006_doktyp_produktblad.sql` CHECK-constrainten om vi vill behalla dem i registret som rattsdokument (DoC = EU-forsakran). Da behover handlingsflodet besluta om de skickas med kunden eller bara arkiveras.
2. I 620 F/FR/FL/FRL saknar bade produktblad och monteringsanvisning pa jotul.com/se. De 4 modellerna behover antingen tas bort ur produktregistret eller fa dokument fran annat sprak (NO) som fallback.
3. `_hamta_jotul_alla` ar nu dubbelkallad: ingar i `_KALLOR['jotul_produktblad']` men `hamta_produktblad` har inte langre specialfallet. Overvag att helt ta bort `jotul_produktblad` ur `_KALLOR` eller aterinfora specialvagen, sa `scripts/skorda_produktinfo.py --tillverkare jotul` fungerar via standardvagen.
---
HEAD dag/606:      bdbcb6573e3732971a5be555139bc3a2abf7c42a
origin/dag/606:    bdbcb6573e3732971a5be555139bc3a2abf7c42a
HEAD main:         812438e376735214c8fd0b47f489fca58e8fd273
origin/main:       812438e376735214c8fd0b47f489fca58e8fd273
git branch --show-current: main
VPS ej kontrollerad.
SAMLAT: OK
