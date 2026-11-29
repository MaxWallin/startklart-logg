# Kort granskning session 326

## COMMITS
992645a feat(session326): fasadritning visar skorsten over takbelaggning

## FALLNA KOMMANDON
- 2026-10-30T11:30:06Z exit=1 python3 -m pytest tests/test_fasad_takbelaggning_326.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_fasa
- 2026-10-30T11:37:38Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fasad_takbelaggning_326.py (ny)
- Edit tests/test_fasad_takbelaggning_326.py (ny)
  - gammal: assert 'over takbel' not in text.lower().replace('\u00f6', 'o')
  + ny: assert 'over takbel' not in text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AX — ändring
## AY — avslut

## FORSLAG
- Mattlinjen ligger ~0,5 m till höger om skorstenens högra kant. När skorstenen står vid gavelväggens kant kan texten hamna utanför byggnadens pappersyta — bevakas och justeras om reella fastigheter visar krock.
- Lantmäteriets `skorsten_y_m` är användarens angivna värde (inte uppmätt). För utanpåliggande skorsten returneras alltid None även om kunden råkar fylla i y. Övervägs: visa mattlinje också för utanpåliggande baserad på vägghöjd om pedagogiskt motiverat.
HEAD lokalt: `992645a87dc7f0b11498b1208ff16c125e0dae1a`
origin/main: `992645a87dc7f0b11498b1208ff16c125e0dae1a`
VPS: ej kontrollerad.
