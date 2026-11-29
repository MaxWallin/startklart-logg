# Kort granskning session 377

## COMMITS
fe68645 feat(session377): ingen bokstav A

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_pdf_layout_370.py (HEAD)
  - gammal: assert a_bbs, (namn, bbs)
  - gammal: assert inner.contains(pt), (namn, bb)
  + ny: assert 'A' not in bbs, (namn, list(bbs.keys()))
- Edit tests/test_pdf_layout_370.py (HEAD)
  - gammal: assert _rect_overlap_area(bb, abb) == 0.0, (
- Edit tests/test_stavning_steg3_333.py (HEAD)
  - gammal: assert 'Finns det en innerv\u00e4gg inom omr\u00e5de A' in txt, txt
  + ny: assert 'Finns det en innerv\u00e4gg inom det markerade omr\u00e5det' in txt, txt
- Edit tests/test_innervagg_356.py (HEAD)
  - gammal: assert labels == ['A'], (vp, labels)
  + ny: assert labels == [], (vp, labels)
- Edit tests/test_innervagg_356.py (HEAD)
  - gammal: assert 'Finns det en innerv\u00e4gg inom omr\u00e5de A' in txt, txt
  + ny: assert 'Finns det en innerv\u00e4gg inom det markerade omr\u00e5det' in txt, txt
- Edit tests/test_placering_zoner_ui_319.py (HEAD)
  - gammal: assert labels == ['A'], labels
  + ny: assert labels == [], labels
- Edit tests/test_iphone_steg3_329.py (HEAD)
  - gammal: assert len(data) == 1, data
  - gammal: assert d['bg'] in ('rgba(0, 0, 0, 0)', 'transparent'), d
  + ny: assert n == 0, n
- Edit tests/test_iphone_steg3_329.py (HEAD)
  - gammal: assert not _rects_overlap(z, r['eld'], 1.0), (pos, z, r['eld'])
  - gammal: assert z['x'] >= r['cv']['x'] - 1, (pos, z)
  + ny: assert n == 0, (pos, n)
- Edit tests/test_rattning_320.py (HEAD)
  - gammal: assert len(heights) == 1, heights
  - gammal: assert h >= 14.0, (h, heights)
  + ny: assert n == 0, n
- Edit tests/test_rattning_320.py (HEAD)
  - gammal: assert labels == ['A'], labels
  + ny: assert labels == [], labels
- Edit tests/test_steg3_dator_overlay_368.py (HEAD)
  - gammal: assert m['a_label'] is not None, m
  + ny: assert m['a_label'] is None, m
- Edit tests/test_mobilzoom_331.py (HEAD)
  - gammal: assert len(data['zbl']) == 1, data['zbl']
  - gammal: assert z['t'].strip() == 'A', z
  + ny: assert data['zbl_n'] == 0, data
- Edit tests/test_innervagg_server_356.py (HEAD)
  - gammal: assert re.search(r'(^|\n)A(\n|$)', txt), txt
  + ny: assert not re.search(r'(^|\n)A(\n|$)', txt), txt
- Write tests/test_ingen_a_377.py (ny)
- Edit tests/test_ingen_a_377.py (ny)
  - gammal: assert 'A' not in ov_txt, (vp, ov_txt)
  + ny: assert t != 'A', (vp, texter)
- Edit tests/test_ingen_a_377.py (ny)
  - gammal: assert '\\u00e5de A' not in data, pth
  - gammal: assert 'omrade A' not in data.lower() or True
  + ny: assert 'omr\\u00e5de A' not in data, pth
- Edit tests/test_innervagg_server_356.py (HEAD)
  - gammal: assert a_rects, spans
  + ny: assert not a_rects, spans

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HG — skarm och PDF utan A
Status: OK
## HH — tester och bilder
Status: OK
## HI — avslut
Status: OK

## FORSLAG
- Byggsession 378 nasta: punkt 4 (dator-zoom) ur `output/spec/375_kartlaggning_resultat.md` Byggsession 380-forslaget. Nytta: dator-anvandaren ser inzoomad bild som pa iPhone. Risk: `test_mobilzoom_331.py` maste skrivas om helt.
- `_rects_overlap` + `_hamta_rects` i `tests/test_iphone_steg3_329.py` ar nu dod kod efter session 377. Nytta: Mindre underhall. Risk: Trivial.
