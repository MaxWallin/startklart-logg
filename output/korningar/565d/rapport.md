# 565d — rapport

## AKW — etikettplacering

Hittade 'Skorsten (genom tak)' i `startklart/generators/planritning_inomhus.py:889`
(blocket for `_a_matt > 0.01`, dvs. invandig rokkanal med A-matt). Fick
tidigare en fast placering `(sx + half + lbl_dx, sy)` med default
`ha='left'`, va='center', utan overlapp-koll — ritades FORE pilarna sa
ingen check mot gronmarkerade pil-segment var mojlig i befintligt flode.

Atgard:

- Infort kandidat-regel. I `_a_matt > 0.01`-blocket skapas nu en pending-dict
  i `_a_matt_info['skorsten_label_pending']` (rader 888-893 nya). Sjalva
  texten placeras forst efter att pil_resultat och A-matt-texten byggts
  (nytt anrop `_placera_skorsten_label` i blocket `if _a_matt_info is not
  None:`).
- Ny hjalpare `_placera_skorsten_label` (rader 322-394 nya, placerade
  direkt efter `_bbox_poly`). Provar kandidater i ordning:
  1. hoger (narnara), 2. vanster (narnara), 3. under (narnara),
  4. over (narnara), 5-8. samma fyra riktningar med `lbl_dx*3`
  (fjarr) och hjalplinje. Tar forsta som inte overlappar: A-matt-text,
  skorstenskvadrat, eldstad, nagon pil-etikett-bbox, strackad
  rokkanal eller nagot pil-segment (start→fot fran `_pil_resultat`).
- Aven A-matt-placeringen (`_a_matt_info is not None` blocket) utokades
  med kontroll mot pil-segmenten (shapely LineString intersects), sa
  "Samma kandidatregel ... for 'A-matt'-texten om den overlappar nagot".
  Samma shift pa 4 faktorer (1.0, 1.5, 2.2, 3.0) som tidigare.

Nyckelord: genom tak. Status: OK

```
startklart/generators/planritning_inomhus.py (diff hunk, forandrade rader)
318 def _bbox_poly(bbox):
321     return ShapelyPolygon(...)
322
323 def _placera_skorsten_label(ax, pending, pil_resultat, arrow_segs,
324                              rok_seg, eld_bbox, rect_bbox, a_matt_bb, ...):
...  (74 rader ny helper)
...
888-893 _skorsten_label_pending = { ... }   (ersatte ax.text(...))
910-911 _a_matt_info += { 'skorsten_label_pending': ..., 'ex': ex, 'ey': ey }
1055-1073 _arrow_segs + _rok_seg byggs ur _pil_resultat
1082-1101 A-matt-kandidaterna kollar nu ocksa mot _arrow_segs
1134-1140 _placera_skorsten_label kallas efter A-matt-placeringen
```

Bilden `output/korningar/565d/bilder/planritning_med_amatt_1_5_bort_fran_nock.png`
visar nu etiketten placerad vanster om skorstenskvadraten, 'S' fri fran
den gronmarkerade pilen mot sodervaggen. Mot nock-fallet far etiketten
ovanfor kvadraten (med leader-linje).

## AKX — tester, bilder, avslut

Nytt testfall i `tests/test_planritning_565.py`:
`test_565d_textbbox_overlappar_ingen_gron_pil` parametriserat for
`skorsten_pos` = None, (6.2, 4.0), (6.2, 1.0). Samlar gronmarkerade
pil-segment fran `info['pilar']` (start→fot) och fran matplotlib
`Annotation.arrow_patch` dar edgecolor = `#15803d`. Asserterar att ingen
text-bbox i planritningen `intersects` nagot pil-segment.

Specificerade tester:

```
tests/test_planritning_565.py           13 passed
tests/test_a_matt_562.py                 .
tests/test_pdf_layout_370.py             .
tests/test_etiketter_overlapp_362.py     .
tests/test_planritning_namnruta_537.py   .
tests/test_innervagg_etikett_361.py      .
Samlat: 82 passed, 8 skipped, 5 warnings in 24.70s
```

Bildgenerering via samma generate-flode som /api/generate/eldstad
(`scripts/bilder_565d.py`, 150 dpi, A4 PDF → PNG via pymupdf).
`sammanfattning.json`:

```
[
  {"fall": "utan_genomforing", "nvi_fall": 1, "nockhojd_m": 4.92,
   "skorsten_topp_m": 5.36, "a_matt_m": null, "genomforing_y_m": 2.5,
   "taklutning_grader": 26.5},
  {"fall": "med_amatt_1_5_mot_nock", "nvi_fall": 1, ...,
   "a_matt_m": 1.5, "genomforing_y_m": 4.0},
  {"fall": "med_amatt_1_5_bort_fran_nock", "nvi_fall": 2, ...,
   "a_matt_m": 1.5, "genomforing_y_m": 1.0}
]
```

Filer:

```
output/korningar/565d/bilder/
  lahall_utan_amatt_F-01.png / F-02.png
  lahall_med_amatt_1_5_mot_nock_F-01.png / F-02.png
  lahall_med_amatt_1_5_bort_fran_nock_F-01.png / F-02.png
  planritning_utan_amatt.pdf / .png
  planritning_med_amatt_1_5_mot_nock.pdf / .png
  planritning_med_amatt_1_5_bort_fran_nock.pdf / .png
  sammanfattning.json
```

Commit + push pa main:

```
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
To https://github.com/MaxWallin/StartKlart.git
   1945b09..f99f236  main -> main
```

Nyckelord: SAMLAT. Status: OK

## Forslag

- Fasad-bilderna (F-01, F-02) genererades men inga fasadforandringar
  gjordes i 565d — de har bara for ar som referens mot 565c.
- `test_565d_textbbox_overlappar_ingen_gron_pil` kollar inte Line2D-
  leader-linjer (de ar konstruerade att anda vid texten). Om nagon
  framtida leader-linje borjar krysas forbi texten kan en kompletterande
  kontroll bli aktuell.

HEAD lokalt (main): f99f2361a5438bcdecf1fd1b56dba88e79ff64b0
origin/main (EFTER push): f99f2361a5438bcdecf1fd1b56dba88e79ff64b0
VPS: ej kontrollerad.

SAMLAT: OK
