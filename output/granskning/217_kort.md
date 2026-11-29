# Kort granskning session 217

## COMMITS
d9752b3 fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll

## FALLNA KOMMANDON
- 2026-10-20T08:42:21Z exit=1 python3 -m pytest tests/test_hamta_rokror_217.py -q
- 2026-10-20T08:43:14Z exit=1 python3 -m pytest tests/test_hamta_rokror_217.py tests/test_hamta_rokror_215.py tests/test_hamta_rokror_nobb.py -q
- 2026-10-20T09:00:03Z exit=1 ls docs/status_arkiv.md
- 2026-10-20T09:21:02Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T09:00:03Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_hamta_rokror_217.py (ny)
- Edit tests/test_hamta_rokror_217.py (ny)
  - gammal: assert mm is None
  - gammal: assert fl == []
  + ny: assert mm is None and rad is None and fl == []
- Edit tests/test_hamta_rokror_217.py (ny)
  + ny: assert _UT_SESSION.name == 'rokror_217.csv'

## BORTTAGNA ELLER SKIPPADE
- tests/test_hamta_rokror_217.py: pytest.skip('cachad PDF saknas')
- tests/test_hamta_rokror_217.py: pytest.skip('cachad PDF saknas')

## STATUS PER BETECKNING
## KH — baslinje
## KI — rättning (rokror_217.csv)
## KJ — avslut (granska)
AVVIKELSE: instabil Playwright-test (samma mönster som 116/209/211/212/214/216).

## FORSLAG
1. Lägg till kolumnerna `variant_sida` + `variant_rad` i `inbox/dop/rokror_<NNN>.csv` så att granskaren slipper öppna docs/ref för att verifiera variantfyndet (idag syns bara i stdout + manuellt kopierat i docs).
2. `_RE_VAR` i `scripts/hamta_rokror_nobb.py` tappar bokstavs-varianter som `C` när det följs direkt av `Jøtul` på samma rad (`Jøtul F 162 Jøtul F 162 C ...` ger `F 162` före `F 162 C`); fungerar för prefix-match men skulle falla om ett dokument saknar den exakta `C`-raden. Lägg till en förutseende typ-regex som backar om nästa token är `Jøtul`.
3. Överväg att utvidga `_matcha_med_variant` med variant-aliasing i manifestet (`F 400 ECO` ↔ titelns `F 400`) så prefix-match inte behövs för serier där titelsidan inte namnger ECO-varianten explicit.
