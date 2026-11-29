# Kort granskning session 138

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T16:53:53Z exit=1 python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header
- 2026-10-13T16:54:21Z exit=1 python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header

## SVITEN
- 2026-10-13T17:05:48Z  2083 passed, 1 skipped, 38 warnings in 589.26s (0:09:49)

## TESTANDRINGAR
- Write tests/test_fasadritning_vy138.py (ny)
- Edit tests/test_fasadritning_vy138.py (ny)
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'langsida'), (
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'gavel'), (
  + ny: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'langsida', pts), (
- Edit tests/test_fasadritning_vy138.py (ny)
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'langsida', pts), (
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'gavel', pts), (
  + ny: assert ok_lang, (sk, v_lang,
- Edit tests/test_fasadritning_vy138.py (ny)
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'langsida'), (
  - gammal: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'gavel'), (
  + ny: assert _horn_pa_korrekt_sida(meta, sk, bl, bb, 'langsida', pts), (
- Edit tests/test_fasadritning_vy138.py (ny)
  + ny: assert bad == [], bad

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- `fasadritning.py:_rita_tak_gavel` för pulpettak saknar flip-stöd. När en pulpettak-byggnad har flip=True speglas skorstenens x-läge men själva takytans slope-riktning ritas fel väg i gavelvyn. Produktionen använder bara sadeltak idag men pulpettak ingår i takformslistan.
- Fallback-koordinaterna i `scripts/e2e_138.py:_placera_variant` för utanp_v hade ingen träff i första körningen eftersom polygonen för LAHÄLL 12:9 är bumpig på västra sidan. Robustare lösning: läs polygonens hörn ur `eldPoly` på klienten och välj första inner-nordligt/sydligt/östligt/västligt läge inom polygonen. Hade sparat en omkörning.
- `test_fasadritning_vy138.py:_horn_pa_korrekt_sida` räknar centrum för varje vy ur poly_pts bbox. Det är korrekt för rektanglar men stämmer inte om polygonen är icke-konvex. Snabb spärr: begränsa AE2c-testet till rektanglar och lägg ett separat test för polygoner.
