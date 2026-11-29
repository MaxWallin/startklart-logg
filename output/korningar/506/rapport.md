# Avslutsrapport Session 506 - Leaflet sjalvhostad

## AAE - andring och test
Status: OK

```
HEAD vid start lokalt = origin/main = 25be524b1fc20fafb0af31df30f8bd5a954cd7ed

grep unpkg i static/ startklart/:
  static/index.html:7:<link rel='stylesheet' href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css'/>
  static/index.html:8:<script src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js'></script>
grep unpkg i templates/: katalogen saknas
integrity/crossorigin pa raderna: inga

Nedladdning till static/vendor/leaflet/1.9.4/ (sha256 ur SHA256SUMS):
  leaflet.css                14806 B  a7837102824184820dfa198d1ebcd109ff6d0ff9a2672a074b9a1b4d147d04c6
  leaflet.js                147552 B  db49d009c841f5ca34a888c96511ae936fd9f5533e90d8b2c4d57596f4e5641a
  images/layers.png            696 B  1dbbe9d028e292f36fcba8f8b3a28d5e8932754fc2215b9ac69e4cdecf5107c6
  images/layers-2x.png        1259 B  066daca850d8ffbef007af00b06eac0015728dee279c51f3cb6c716df7c42edf
  images/marker-icon.png      1466 B  574c3a5cca85f4114085b6841596d62f00d7c892c7b03f28cbfa301deb1dc437
  images/marker-icon-2x.png   2464 B  00179c4c1ee830d3a108412ae0d294f55776cfeb085c60129a39aa6fc4ae2528
  images/marker-shadow.png     618 B  264f5c640339f042dd729062cfc04c17f8ea0f29882b538e3848ed8f10edb4da

static/index.html:7-8 byter href/src till /static/vendor/leaflet/1.9.4/leaflet.css resp .js
(inga integrity/crossorigin att ta bort, inga CSP-regler som namner unpkg)

Playwright-origins (config/playwright_origins_bas.txt:54 = https://unpkg.com) oforandrad - Max beslutar.
LICENSE: upstream unpkg.com/leaflet@1.9.4/ serverar ingen separat LICENSE-fil (404),
licensen star i leaflet.js (BSD-2-Clause, Copyright Volodymyr Agafonkin).

Nytt test tests/test_leaflet_lokal_506.py:
  test_inga_unpkg_i_static           PASSED
  test_inga_unpkg_i_templates        PASSED
  test_vendorfiler_finns_och_sha256_stammer  PASSED
  test_index_html_laddar_leaflet_fran_static PASSED
  test_playwright_karta_laddar_utan_unpkg    PASSED (lokal server kordes)

Kundflode OFF (default). Testkorning av begard lista:
tests/test_leaflet_lokal_506.py + test_frontend_kontrakt + test_dockerbild_422 +
test_docs_storlek + 7 tester som klickar #eld-btn-sok + test_rivning_karta_236/238:

  1 failed, 104 passed, 2 skipped, 5 warnings in 425.43s

Failen: tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator
  AssertionError: {'aktivt_steg': 'eldp4', 'dolt_text': '1,0',
    'rad_text': 'Beraknas nar eldstaden ar placerad.', 'reglage': '1', ...}
  assert ('taktackningen' in 'Beraknas nar eldstaden ar placerad.')

AVVIKELSE jamfort med specens '0 failed': Pre-existing failure.
Verifierat via `git stash` pa ostagade andringar och ny baseline-korning av
samma test ger samma assertionerror. Fallet finns i 505:s commit 11d789b
(nivatrianglar), inte i 506. Orelaterat till Leaflet-biblioteket.

De 2 skipped ligger i test_rivning_karta_238.py och var skipped redan innan.
```

Nyckelord: vendor

## AAF - avslut
Status: OK

```
STATUS.md: ny sektion "Session 506 (2026-11-12) - Leaflet sjalvhostad" overst,
"Senast uppdaterad: 2026-11-12 (session 506)", storlek 13785 B (< 20000).
Session 501f flyttad till docs/status_arkiv.md overst.
test_docs_storlek: 5 passed in 0.15s

git log --oneline -4:
  661ac8e docs: uppdatera CLAUDE.md och STATUS.md
  af6d158 506: leaflet 1.9.4 sjalvhostad i static/vendor
  25be524 docs: uppdatera CLAUDE.md och STATUS.md
  11d789b 505: nivatrianglar fria fran utanpaliggande skorsten

git push: 25be524..661ac8e  main -> main

spegla_docs.py: Speglat 37 filer till /Users/max/StartKlart/output/docs
server.sh stop -> status: stoppad
granska.py --session 506 --bas 25be524b1fc20fafb0af31df30f8bd5a954cd7ed:
  SKREV /Users/max/StartKlart/output/granskning/506.md
```

Nyckelord: granska

## Forslag
- Pre-existing failure i test_skorsten_nock_475::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator rapporteras separat - rad_text i 'eldp4'-reglaget visar "Beraknas nar eldstaden ar placerad." istallet for en text som innehaller "taktackningen". Fallet finns i 505:s commit 11d789b, inte i 506. Fix kraver egen session.
- Playwright-origins unpkg.com (config/playwright_origins_bas.txt:54) lamnad kvar enligt spec - framtida session kan ta bort den nar inga lokala/CI-tester langre behover blockera unpkg-trafik mot sin cache.

## HEAD
```
Lokalt     : 661ac8eb9b6ca4ca9d8f5c79fc1fa1232ad01b94
origin/main: 661ac8eb9b6ca4ca9d8f5c79fc1fa1232ad01b94
(VPS ej kontrollerad)
```
