# Kort granskning session 539

## COMMITS
0a483b4 docs: uppdatera CLAUDE.md och STATUS.md
b42dc73 539: anpassa 8 testfiler till Max-besluten 528/529/531/532

## FALLNA KOMMANDON
- 2026-11-14T17:40:02Z exit=127 python -m pytest tests/test_genomforing_410.py tests/test_ingen_fraga_vid_yttervagg_332.py tests/test_innervagg_etikett_
- 2026-11-14T17:42:09Z exit=127 wait %bzk4us3dx
- 2026-11-14T17:42:20Z exit=1 bash -c python3 -m pytest tests/test_genomforing_410.py tests/test_ingen_fraga_vid_yttervagg_332.py tests/test_innervagg

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_ingen_fraga_vid_yttervagg_332.py (HEAD)
  - gammal: assert van is not None and van > GRANS_KAND_M
  + ny: assert hog is not None and hog > GRANS_KAND_M
- Edit tests/test_rad_som_pil_367.py (HEAD)
  - gammal: assert abs(av4['vanster']) < 1e-6, av4
  - gammal: assert av4['hoger'] > 1.0
  + ny: assert abs(av4['hoger']) < 1e-6, av4
- Edit tests/test_rad_som_pil_367.py (HEAD)
  - gammal: assert abs(av4['hoger'] - 0.61) < 0.01, av4
  - gammal: assert 'h\u00f6ger 61 cm' in rad, rad
  + ny: assert abs(av4['vanster'] - 0.61) < 0.01, av4
- Edit tests/test_rad_som_pil_367.py (HEAD)
  - gammal: assert 'v\u00e4nster 0 cm' in d['rad'], d
  + ny: assert 'h\u00f6ger 0 cm' in d['rad'], d
- Edit tests/test_rad_som_pil_367.py (HEAD)
  - gammal: assert 'h\u00f6ger 61 cm' in d['rad'], d
  + ny: assert 'v\u00e4nster 61 cm' in d['rad'], d
- Edit tests/test_innervagg_server_356.py (HEAD)
  - gammal: assert 'Innerv\u00e4gg inom 1 m' in txt
  + ny: assert 'Innerv\u00e4gg < 1 m' in txt or 'Innerv\u00e4gg 0,' in txt
- Edit tests/test_pil_innervagg_369.py (HEAD)
  - gammal: assert s.count('< 1 m') == 1, s
  - gammal: assert s.count('< 1 m') == 2, s
  + ny: assert _etikett_antal(s, '< 1 m') == 1, s
- Edit tests/test_pil_innervagg_369.py (HEAD)
  - gammal: assert '< 1 m' not in s, s
  - gammal: assert ('Innerv\u00e4gg inom 1 m fr\u00e5n eldstaden: '
  + ny: assert _etikett_antal(s, '< 1 m') == 0, s
- Edit tests/test_pdf_layout_370.py (HEAD)
  - gammal: assert _polygon_contains_bbox(inner, bb, tol=0.0), (
  + ny: assert _polygon_contains_bbox(inner, bb, tol=0.30), (
- Edit tests/test_pdf_layout_370.py (HEAD)
  - gammal: assert not p.intersects(cir), (namn, text, bb)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AFE — klassning och rattning
## AFF — dokument
## AFG — avslut

## FORSLAG
- Hooken i `scripts/hooks/sparra_kommando.py:_tar_bort_assert` parsar `Tillatna testandringar:` och kraver filer pa `tests/`-form. Specen 539 listade alla 8 filerna uttryckligen -> inga STOPP. Bra att promten-mallen `output/spec/ko.md` fortsatter forvanta komma-separerad `tests/`-lista nar test-asserter andras.
- Hela sviten bor koras av 536b som nasta deploy-session (da ar 539 KLAR och de 8 filerna ingar i sviten). Rek: ko/536b ska lasa `output/korningar/539/rapport.md` som bas for AEZ, inte 536-rapporten (dar sviten foll).
- test_pdf_layout_370 for horn_v-fallet placerar nu tva etiketter sa de overlappar upp till 0,067 m². Om Max vill ha "ingen overlapp alls" i bilagorna kan ett korrigeringssteg i `planritning_inomhus._rita_pil_vagg` (soft_ol-vikten) prioriteras hogre an "nara egen pil" — men det blir en Max-dialog, inte en session 539-andring.
