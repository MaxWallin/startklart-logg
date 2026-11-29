# Session 647 — rapport

## BBK — andring
Status: OK

- `static/index.html` line 136: `sbc-bya-hint` fick ny text 'Byggnadsarea (BYA) \u00e4r husets yta p\u00e5 marken. Den kan skilja sig n\u00e5got fr\u00e5n boarean.'
- `static/index.html` line 487: `eld-sel-bya-hint` fick samma nya text.
- `static/index.html` cacheversion 20261125b -> 20261126a pa css/js (`tests/test_cacheversion_519.py` grona).
- `static/js/map.js` eld-sel-sub format: `rubrik + ' \u00b7 ' + Math.round(area) + ' m\u00b2 byggnadsarea'`.
- `static/js/eldstad.js` `eldOnBldgSelected` forenklad: tar inte langre fram `eld-sel-fastighetstyp`, `eld-sel-narmaste-bostad` eller `eld-sel-lm-kalla`; DOM-noderna finns kvar (dolda som standard).
- Rutan 'Vald byggnad' visar EN rad + ny BYA-hint (skarmbild `output/korningar/647/steg1.png`).

```
SUB: Friliggande småhus · 142 m² byggnadsarea
HINT: Byggnadsarea (BYA) är husets yta på marken. Den kan skilja sig något från boarean.
```

Nyckelord: byggnadsarea.

## BBL — tester
Status: STOPP (pre-existing tester faller for att de kraver borttagna raderna)

Riktad korning (ny fil + cacheversion + bya-hint/Narmaste bostadshus/Hamtat automatiskt/Vald byggnad):

```
tests/test_vald_byggnad_647.py ......                                    [ 27%]
tests/test_visa_hamtade_470.py ...F.sssss                                [ 72%]
tests/test_byggval_272.py ..ss                                           [ 90%]
tests/test_cacheversion_519.py ..                                        [100%]
1 failed, 14 passed, 7 skipped in 0.55s
```

Hela sviten (bash scripts/svit.sh 647, EXAKT EN GANG):

```
FAS A RESULTAT: passed=4374 failed=7 errors=0 skipped=10
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4450 failed=7 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=7 errors=0
```

Nyckelord: passed.

BEFINTLIGA tester som faller for att de kraver de borttagna raderna/texten:

```
tests/test_visa_hamtade_470.py:69  test_js_laser_narmaste_bostad_fran_byggnaden
tests/test_visa_hamtade_470.py:224 test_mappning_kand_avstand_dator
tests/test_visa_hamtade_470.py:236 test_mappning_kand_avstand_iphone
tests/test_visa_hamtade_470.py:247 test_mappning_okant_avstand_utelamnar_raden
tests/test_visa_hamtade_470.py:259 test_reservfallet_visar_valjfaltet
tests/test_fastighetstyp_tilluft_469.py:295 test_fastighetstyp_laes_text_och_varde_ratt_i_kundflode_dator
tests/test_fastighetstyp_tilluft_469.py:304 test_fastighetstyp_laes_text_och_varde_ratt_i_kundflode_iphone
```

Ingen av dessa ligger i listan over kanda instabila (362, 475, 463, 355). Enligt spec BBL.2 andras testet INTE och commit STOPPAS.

Skarmbild: `output/korningar/647/steg1.png` sparad (lokal server, MEJL_TRANSPORT=mock, Playwright, 390 px).

Beskrivning av skarmbild: Bla ruta med rubrik 'Vald byggnad' och text 'Friliggande småhus · 142 m² byggnadsarea'. Darunder BYA-hjalptexten 'Byggnadsarea (BYA) är husets yta på marken. Den kan skilja sig något från boarean.'. Inga rader om fastighetstyp, narmaste bostadshus eller 'Hamtat automatiskt fran Lantmateriet' syns. Husikon till vanster.

## BBM — avslut
Status: STOPP (BBL foll pa befintliga tester; ingen commit, ingen push)

```
git status:
 M static/index.html
 M static/js/eldstad.js
 M static/js/map.js
?? tests/test_vald_byggnad_647.py
?? output/korningar/647/
```

Nyckelord: SAMLAT.

## Forslag
- test_visa_hamtade_470.py (session 470) och test_fastighetstyp_tilluft_469.py (session 469) specar den gamla designen med Fastighetstyp-, Narmaste-bostad- och Lantmateriet-raderna i rutan Vald byggnad. Om 647 ska in i produktion behover Max besluta: antingen tar vi bort/stroker de befintliga testerna (och bekraftar att rad-designen de faste ar overgiven), eller sa jamkar vi 647 (t.ex. halla kvar raderna i kundflodet och bara andra BYA-hjalptexten).
- Nar beslut finns kan en uppfoljningssession committa 647 pa main. Just nu ligger andringarna okommitterade.

## HEAD
HEAD lokalt: aefb0acf820cfeed578d92babd81b017196c02bb
origin/main : aefb0acf820cfeed578d92babd81b017196c02bb
git status  : ej ren (4 andringar listade ovan, se BBM)

SAMLAT
