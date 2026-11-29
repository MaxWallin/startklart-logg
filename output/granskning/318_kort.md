# Kort granskning session 318

## COMMITS
9d77f18 docs: STOPP session 318 (punkt 5 kraver andrade testforvantningar)

## FALLNA KOMMANDON
- 2026-10-29T17:48:00Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZU \u2014 baslinje och kartlaggning
STOPP efter ZU. Max fragas om nya forvantningar till dessa tva tester (eller om ett `Tillatna testandringar`-tillagg i prompten).
## ZV \u2014 backend
## ZW \u2014 frontend
## ZX \u2014 bevis
## ZY \u2014 avslut

## FORSLAG
1. **Hook som flaggar when kundflodesregel i spec kolliderar med befintligt test under KUNDFLODE=1** (nytta: fanga stopp som 315 och 318 tidigare \u2014 bade har en spec-regel om kundflode och ett test under KUNDFLODE=1; risk: liten) \u2014 enkel grep i `scripts/hooks` som kor nar en ny spec laggs i `output/spec/` och letar efter `KUNDFLODE=1` i tester som ror samma UI-id (`eld-nara-vagg`, `eld-rum-ov` osv). Flagga som paminnelse i prompten innan Claude startar sessionen.
2. **`Tillatna testandringar`-rad som pekar pa testets exakta rad + nya forvantan** (nytta: STOPP-sessioner som 315 och 318 kan undvikas nar beslutet redan ar taget; risk: ingen) \u2014 Max lagger raden direkt i prompten innan start, Claude kor direkt. Komplement till dagens strikta regel.
3. **Prototyp-HTML laddas som fixture i Playwright-testet** (nytta: `output/spec/318_prototyp_placering.html` ar en referens for utseende och logik; en Playwright-fixture kan jamfora omraden/text med prototypen for att fanga drift under implementationen; risk: liten) \u2014 bygger inte in prototypen i produktionskoden; bara test-sida.
