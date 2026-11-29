# Kort granskning session 387

## COMMITS
befbc69 feat(session387): rokrorsdiametern i faktarutan + Schiedel bort

## FALLNA KOMMANDON
- 2026-11-04T10:15:07Z exit=2 grep -n endast_ytterdiameter startklart/
- 2026-11-04T10:17:24Z exit=2 grep -n _eldStoRydsel\\\|eld-rokror-redigering\\\|eld-rok-hint\\\|eld-rokror-forifylld\\\|eldRokrorForifyll\\\|eldRokror
- 2026-11-04T10:22:10Z exit=1 python3 -m pytest tests/test_faktaruta_rokror_387.py tests/test_rokror_stos150_282.py tests/test_rokror_forifyllning_211
- 2026-11-04T10:29:19Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock -x -v
- 2026-11-04T10:30:15Z exit=1 python3 -m pytest tests/test_faktaruta_rokror_387.py -v
- 2026-11-04T10:46:49Z exit=1 lsof -i :8000
- 2026-11-04T10:47:08Z exit=1 git push origin main

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert "id='eld-rok-hint'" in block, 'eld-rok-hint ska ligga i wrap'
  - gammal: assert label < hint < forifylld, (
  + ny: assert "id='eld-rok-hint'" not in HTML, 'eld-rok-hint ska vara borttagen (387)'
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert label_y < hint_y, (
  + ny: assert 'R\u00f6kr\u00f6rsdiameter' in box_text, box_text
- Edit tests/test_rokror_stos150_282.py (HEAD)
  - gammal: assert _syns(p, 'eld-rokror-wrap'), 'wrap ska synas'
  - gammal: assert _syns(p, 'eld-rokror-forifylld'), 'raden ska synas'
  + ny: assert _FAKTARUTA_RAD in box, box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillve
  - gammal: assert red_dold, 'redigering ska vara dold vid forifyllning'
  + ny: assert dold, 'sektionen ska vara dold vid riktigt varde'
- Edit tests/test_stosledtext_219.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillve
  - gammal: assert _hint_dold(p), 'stos-ledtexten ska vara dold vid forifyllning'
  + ny: assert id_ not in HTML, id_ + ' ska vara borttagen'
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert _syns(p, 'eld-rokror-wrap'), 'wrap ska synas'
  - gammal: assert _text(p, 'eld-rokror-forifylld-text') == _EXAKT_TEXT
  + ny: assert not _syns(p, 'eld-rokror-wrap'), 'sektionen ska vara dold'
- Write tests/test_faktaruta_rokror_387.py (ny)
- Edit tests/test_faktaruta_rokror_387.py (ny)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in JS, 'ny rad i faktarutan saknas'
  + ny: assert 'R\\u00f6kr\\u00f6rsdiameter' in JS, 'ny rad i faktarutan saknas'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IM — baslinje
Status: OK
## IN — faktaruta och sektionen
Status: OK
## IO — Schiedel och tester
Status: OK
## IP — bilder och avslut
Status: OK

## FORSLAG
- (1) En liten riktig e2e for `/api/generate/eldstad` med giltig LAHALL 12:9-placering (hamta koordinat ur Lantmateriet-cachen) sa att spec-kravet `200 och zip` kan uppfyllas utan mock. Medel nytta, lag risk.
- (2) test_frontend_eldstad_behavior.py test_c3_* ar KUNDFLODE-kansliga och spararr fel i granskningen om servern korde med KUNDFLODE=1. Dela upp fixturen eller skippa de fasad-fokuserade testerna nar `_KUNDFLODE === true`. Lag risk.
- (3) `rokror_endast_ytterdiameter` returneras fortfarande av API:t men ingen klient laser det — kan tas bort i nasta session (routes/produkter.py:78 + de 76 B-raderna som fortfarande har flaggan avflaggas). Minskar forvirring.
HEAD lokalt: `befbc6968ef2eec170936f8d46da91a52842c5c5`
origin/main: `befbc6968ef2eec170936f8d46da91a52842c5c5`
VPS: ej kontrollerad.
