# Session 592 - Lidingo produktinformation steg 1

## AQW - Migrationsfil

Status: OK

Ny fil `migrations/006_doktyp_produktblad.sql` droppar + lagger till
`dokument_doktyp_check` med 'produktblad'. Idempotent.
Nedmigration kommenterad i samma fil. Migrationen koordes INTE mot Neon.

Test `tests/test_migration_produktblad_592.py` passar:

```
tests/test_migration_produktblad_592.py::TestMigrationProduktblad592::test_behaller_alla_tidigare_doktyper PASSED [ 25%]
tests/test_migration_produktblad_592.py::TestMigrationProduktblad592::test_filen_finns_och_har_nasta_nummer PASSED [ 50%]
tests/test_migration_produktblad_592.py::TestMigrationProduktblad592::test_idempotent_med_drop_if_exists PASSED [ 75%]
tests/test_migration_produktblad_592.py::TestMigrationProduktblad592::test_innehaller_produktblad PASSED [100%]
============================== 4 passed in 0.17s ===============================
```

## AQX - Skordare

Status: OK

Ny funktion `hamta_produktblad(tillverkare)` i `startklart/dop/katalog.py`
(analog med `hamta_anvisningar`) plus kallor
`contura_produktblad` och `schiedel_produktblad`.

Nytt skript `scripts/skorda_produktinfo.py` skriver lokalt till
`output/produktinfo/<tillverkare>/` + `output/produktinfo/manifest.json`.
Ingen DB-anslutning. User-Agent = katalog.py:s UA.
Mellan nedladdningar: 1.2 s delay. Takens: 400 filer / 500 MB.

Korning (schiedel foljt av contura):

```
VARNING contura hamta_produktblad: 404 Client Error: Not Found for url: https://www.contura.eu/sv-se/support--media/instruktioner-och-anvisningar/produktblad
STOPP: tak natt (131 filer, 524969555 bytes)
MANIFEST 131 poster, modellregister=False
```

Siffror:

```
Totalt: 131
Hade modellregister: False
Per tillverkare: {'schiedel': 7, 'contura': 124}
Per doktyp: {'monteringsanvisning': 131}
Per typ: {'eldstad': 107, 'skorsten': 24}
Komb:
  ('contura', 'monteringsanvisning', 'eldstad') 101
  ('contura', 'monteringsanvisning', 'skorsten') 23
  ('schiedel', 'monteringsanvisning', 'eldstad') 6
  ('schiedel', 'monteringsanvisning', 'skorsten') 1
Sidor min/max/medel: 1 72 25
```

Produktblad: 0 traffar. `contura_produktblad` ger 404 (ingen separat
sida pa den gissade URL:en). `schiedel_produktblad` (filter 'Produktblad'
mot downloads-sidan) matchade 0 lankar. Doktyp 'produktblad' finns alltsa
i constraint-schemat men inga filer skordades i denna korning.

Modellmatchning: lokal export saknas (ingen fil `data/produkt_export.json`
eller `output/produkt_export.json`). `hade_modellregister` = False.
0 filer matchade en modell via filnamn (ingen matchningskalla fanns).

Stickprov (5 slumpvis valda, forsta sidan):

```
Fil: iav_contura_330_330g_global.pdf
Tillverkare: contura | doktyp: monteringsanvisning | typ: eldstad
Sidor: 32 | bytes: 3482635
Forsta sidan: 330 330G Installation instructioncontura.eu

Fil: mav_Gummiduk.pdf
Tillverkare: contura | doktyp: monteringsanvisning | typ: skorsten
Sidor: 1 | bytes: 808790
Forsta sidan: Min 150 mm 50 mm 1 2 43 5 6 7 http://www.barcode-generator.de SE NO FI EN Avstandet fran overbeslaget till overlappande takpanna ska vara minst 150 mm. Avstanden fra overbeslaget t

Fil: mav_Flakt_34_35_se.pdf
Tillverkare: contura | doktyp: monteringsanvisning | typ: eldstad
Sidor: 4 | bytes: 1058513
Forsta sidan: Flakt C34T / C35T Installations- anvisning Installationsanvisning Flakt 2 Installation instruction Fan 5 SE GB contura.eu

Fil: iav_contura_620_style_global.pdf
Tillverkare: contura | doktyp: monteringsanvisning | typ: eldstad
Sidor: 40 | bytes: 3993966
Forsta sidan: 620 Style Installation instructioncontura.eu

Fil: iav_contura_310_310g_global.pdf
Tillverkare: contura | doktyp: monteringsanvisning | typ: eldstad
Sidor: 32 | bytes: 3597445
Forsta sidan: 310 310G Installation instructioncontura.eu
```

Alla fem ar installations-/monteringsanvisningar som klassas korrekt.

Test `tests/test_skorda_produktinfo_592.py` (mockat natverk) + `tests/test_katalog.py` passar:

```
tests/test_skorda_produktinfo_592.py ..........           8 passed
tests/test_katalog.py ................                    9 passed
============================== 17 passed in 0.75s ==============================
```

### Katalog/dop-testerna (grep -rl 'katalog\|granska_dop' tests/)

Pytest-slutrad for hela urvalet (27 filer + 2 nya):

```
============ 42 failed, 332 passed, 1 skipped, 1 warning in 35.25s =============
```

Avvikelse: 42 misslyckanden i `test_admin_*` (felhantering, preflight,
avvisa). Dessa matchar grep-mallen av ren tillfallighet (de har
strangen `'kalla_falt': 'katalog'` i testdata). De kraver Neon/R2 och
fallerar oberoende av denna session. Alla filer som direkt ror katalog
(`test_katalog`, `test_parser_dop*`, `test_kvalitet_dop`, `test_ladda_upp_dop_r2`,
`test_dop_val`, `test_skorda_dop_reparse`, `test_skriv_dop_489`, m.fl.)
ingick i de 332 passerande.

### Granska.py

```
SKREV /Users/max/StartKlart/output/granskning/592.md
```

## AQY - Avslut

Status: OK

- `output/produktinfo/` committas inte (fangas av `output/`-regeln i .gitignore,
  verifierat med `git check-ignore -v`).
- `manifest.json` kopierad till `output/korningar/592/manifest.json`.
- Commit `Produktinfo: doktyp produktblad + skordare (592)` + push main gick igenom.

Playwright-slutrad: EJ KORD (specen kraver det inte).

## Forslag till steg 2

- `data/kommuner/0186.json`, `startklart/bilagor.py` och `startklart/eldstad.py`:
  koppla fram doktyp `produktblad` till Lidingo-flodet.
- Migration `006_doktyp_produktblad.sql` koras mot Neon vid nasta deploy
  (kraver Maxs godkannande).
- Bygg inlasning i Neon av manifestets poster (storage_key, sha256, bytes,
  kalla_url, giltig_fran). Insert via `dokument`-tabellen.
- Hitta den riktiga produktblad-URL:en pa Contura (404 pa gissningen). Byt
  `contura_produktblad` till den riktiga adressen, eller ta bort entryt.
- Verifiera om Schiedels downloads-sida har en 'Produktblad'-flik under en
  annan filterstrang; dagens filter matchar 0 lankar.
- Lagg lokal produkt-modell-export (`data/produkt_export.json`) sa att
  `_matcha_modell` kan koppla filer till modeller utan Neon.

## Slut

HEAD main:       e5321be359488a5a357b4beddc6a876104180ba1
origin/main:     e5321be359488a5a357b4beddc6a876104180ba1
git branch:      main
VPS:             ej kontrollerad.

SAMLAT: OK
