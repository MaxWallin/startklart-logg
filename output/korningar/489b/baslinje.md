BASLINJE session 489b

HEAD lokalt = 47e5b2d661bef0773b5e14cbba56c13a99d7b320
origin/main = 47e5b2d661bef0773b5e14cbba56c13a99d7b320
488/KLAR = finns (/Users/max/StartKlart/output/ko/488/KLAR, 149 bytes, Nov 11 06:48)

## SELECT: skorstens-/Premodul/Schiedel/NVI-rader i produkt
Total 19 rader (fore.json). Fordelning:
  - 3 Premodul (130, 150, 200) - typ=skorsten, status=verifierad, en_standard='EN 1856-1:2009'
  - 11 Schiedel skorsten:
      5 PERMETER SMOOTH 130-200 (verifierad, en_standard='EN 1856-1', kalla='schiedel_katalog')
      6 PERMETER SMOOTH AIR 120-200 (verifierad, en_standard='EN 1856-1', kalla='schiedel_katalog')
  - 5 Schiedel eldstader (Fornax, Mimas 150, Proteus, Sargas 1, Sargas 3 (LAS)) - typ=eldstad
  - 0 Schiedel PERMETER 25 (ny produktlinje; kommer med ny-rader i 489)
  - 0 NVI-rader (kommer med 2 nya i 489)
  - 0 Isokern / Flex i registret (utanfor_scope i 487)

## R2 / dokument tabell
- `dop/<sha256>.pdf` ar nyckelmonstret for DoP-PDF (284 rader med doktyp='dop').
- `dokument(produkt_id, doktyp='dop', sha256, storage_key='dop/<sha256>.pdf', filstorlek, kalla_url)`.
- `kalla_url` = original URL dar PDF:en laddades ned fran tillverkaren.
- `produkt.kalla` = text (URL eller 'schiedel_katalog' m fl); INTE sjalv PDF-nyckel.
- startklart/routes/admin.py:289 `storage_key = 'dop/%s.pdf' % sha`; put sker i startklart/storage.py:65 (local/r2).
- Eldstadernas DoP ligger alltsa som `dop/<sha256>.pdf` i R2; (produkt_id, doktyp='dop') dokumentrad knyter PDF <-> produkt.

## Nyckelmonster for sessionens 9 nya DoP-PDF
Alla PDF-sha256 (ur manifest + lokal shasum) blir R2-nyckeln `dop/<sha256>.pdf`:
  premodul_Prestandadeklaration_T450_T600_130_130_AIR.pdf
    ef98d813e2276789c05c09e100d8f5044b8a564626ea1cf26d5bd39c0b2c5a3a
  premodul_Prestandadeklaration_T450_T600_150_150_TL.pdf
    1b512cf824f50b06628453c4693ac501829fe79cf2d5106072e9fab14a25743e
  premodul_Prestandadeklaration_T450_T600_200_200_AIR.pdf
    afa81386ee3173b3fcc27bcb4d17747ab81531f9708a8ccd5479704e1d1011be
  schiedel_DoP_PERMETER_SMOOTH_2026_08_01PDF_524_94_KB.pdf
    3411b2dec9d7709a4997e1658ef46f40e2bd08272670f638b7a45ed488d726ee
  schiedel_Prestandadeklaration_PERMETER25-316LPDF_332_23_KB.pdf
    29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0
  nvi_dop_file_119.pdf (NVI 3000 T450)
    106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
  nvi_dop_file_117.pdf (NVI 3000 T450 Combi)
    aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6

Grep-stod (R2/DoP-monster):
  startklart/routes/admin.py:26:_DOP_JSONL_PATH = os.environ.get('DOP_JSONL_PATH', 'inbox/dop/contura_granskning.jsonl')
  startklart/routes/admin.py:289:storage_key = 'dop/%s.pdf' % sha
  startklart/routes/admin.py:374:(produkt_id, 'dop', sha, storage_key, filstorlek, kalla_url)
  startklart/routes/admin.py:380:storage.put(storage_key, pdf_bytes)
  startklart/routes/admin.py:1004: SELECT ... d.storage_key, d.filstorlek
  startklart/routes/eldstad.py:618:dop_eld_bytes = _storage.get(storage_key)
  startklart/storage.py:65:def put(key, data, ...):
  startklart/storage.py:87:def exists(key):   # head_object mot R2 bucket

BASLINJE
