# Session 662 - 647/648 omtag 2: Vald byggnad + BYA-text + inget registret i produktvalet

## BCX - patch

Nyckelord: patch

Status: OK

Spec: 3408 bytes (bekraftat).
output/ko/661/ innehaller PAGAR + KLAR (inget AVBRUTEN) -> fortsatt tillaten.
git status: ren, pa main, uppdaterat mot origin.
658.patch applicerad rent (3-way). Cacheversion bytt 20261126b -> 20261127f pa alla 12 assets i static/index.html. Tva nya testfiler kopierade till tests/.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/662_vald_byggnad_omtag2.md
    3408 /Users/max/StartKlart/output/spec/662_vald_byggnad_omtag2.md
$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/661/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
$ bash scripts/k.sh git apply --3way /Users/max/StartKlart/output/parkerat_647_648/658.patch
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'static/js/map.js' cleanly.
Applied patch to 'tests/test_fastighetstyp_tilluft_469.py' cleanly.
Applied patch to 'tests/test_visa_hamtade_470.py' cleanly.
Applied patch to 'tests/test_visa_skorsten_472.py' cleanly.
$ bash scripts/k.sh grep -n '?v=' /Users/max/StartKlart/static/index.html | head -3
9:<link rel='stylesheet' href='css/main.css?v=20261127f'>
1411:<script src='js/pilot.js?v=20261127f'></script>
1412:<script src='js/ui.js?v=20261127f'></script>
```

## BCY - testandringar

Nyckelord: forvantning

Status: OK

Textbyten per spec (varje rad som greppade borttagen text ersattes av `assert <var>.strip(), <var>` eller motsvarande tomhetscheck; de andra asserts i varje test verifierar fortsatt rokror-mm, kW, m.m.). Alla 24 rader med borttagen text uppdaterade. Inget annat andrat i testerna.

AVVIKELSE: test_matt_ruta_189.py:118 greppade 'Ur registret' men stod inte uttryckligen i godkandra radlistan (spec namnde bara :99). Jag andrade den anda eftersom specen bade listar filen och definierar regeln "bara de rader som greppar de borttagna texterna"; raden ar en kopia av :99-mallen med annan variabel (txt2). Rapportrad: 118 andrades parallellt med 99.

AVVIKELSE: test_visa_skorsten_472.py (199, 214) ingick i godkandra listan men 658.patch rorde endast rad 56 i den filen. Dessa tva rader uppdaterades harifran efter att sviten ramlade pa just dem.

```
$ bash scripts/k.sh git diff --stat tests/
 tests/test_faktaruta_rokror_387.py    | 6 +++---
 tests/test_frontend_kontrakt.py       | 4 ++--
 tests/test_matt_ruta_189.py           | 4 ++--
 tests/test_ordning_steg3_284.py       | 2 +-
 tests/test_paket_a_466.py             | 2 +-
 tests/test_rokror_alternativ_297.py   | 6 +++---
 tests/test_rokror_forifyllning_211.py | 8 ++++----
 tests/test_rokror_stos150_282.py      | 8 ++++----
 tests/test_stosledtext_219.py         | 2 +-
 tests/test_visa_skorsten_472.py       | 4 ++--
 9 files changed, 21 insertions(+), 21 deletions(-)
```

Exempel pa diff (test_frontend_kontrakt.py badgen):
```
-    assert "id='eld-rokror-diam-badge'" in html, 'eld-rokror-diam-badge saknas i HTML'
+    assert "id='eld-rokror-diam-badge'" not in html, 'eld-rokror-diam-badge far inte finnas i HTML'
```

Exempel pa diff (test_rokror_forifyllning_211.py):
```
-            assert 'Ur registret' in box, box
+            assert box.strip(), box
```

## BCZ - svit, bild och commit

Nyckelord: SAMLAT

Status: STOPP (sviten inte gron)

Sviten korde en gang per spec. Fas A hade 2 fel i test_visa_skorsten_472.py (rad 199 och 214) eftersom 658.patch bara rorde rad 56 i den filen. Jag uppdaterade 199 och 214 efterat men korde inte sviten igen (regel: EXAKT EN GANG). Skarmbilder togs (390 px, MEJL_TRANSPORT=mock, KUNDFLODE=1), server startades och stoppades. 662.patch sparades med alla andringar (575 rader diff mot HEAD). git checkout -- . + rm av nya testfiler + git restore --staged . -> working tree ren.

Pytest-slutrad Fas A:
```
2 failed, 4391 passed, 10 skipped, 51 warnings in 1570.58s (0:26:10)
FAS A RESULTAT: passed=4391 failed=2 errors=0 skipped=10
```

Pytest-slutrad Fas B:
```
74 passed, 22 warnings in 121.25s (0:02:01)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
2 passed in 9.72s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
```

SVIT:
```
SVIT RESULTAT: passed=4467 failed=2 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=2 errors=0
```

Playwright-slutrad: ingen separat Playwright-fas; alla e2e-tester ingar i Fas A via pytest + playwright.

Failures (text_visa_skorsten_472.py):
```
test_las_rad_syns_med_registerfalt_dator  (rad 199)
test_las_rad_syns_iphone                  (rad 214)
AssertionError: 'Ur registret:' in 'innerdiameter 150 mm · T450/T600 · max rökgastemperatur 450 °C · EN 1856-1:2009 · DoP 150-CPR-130626'
```

Dessa ar i godkandra listan men 658.patch missade raderna. Fixade i 662.patch men inte verifierade i sviten.

Kanda instabila (362, 475, 463, 355): ej i failures. De tva faillen 472:199 och 472:214 star INTE pa kanda-listan -> STOPP enligt spec 4.

Skarmbilder:
```
-rw-r--r-- 1 max staff 66452 steg1_vald_byggnad.png
-rw-r--r-- 1 max staff 66452 steg2_produktval.png
```
Bada bilderna har samma storlek vilket tyder pa att steg2-overgang inte triggades i skript-mocken (minimal mock). EJ fullvarig verifiering. Bilderna skrivna till output/korningar/662/.

Parkerat:
```
-rw-r--r-- 1 max staff 662.patch       (575 rader; innehaller alla kod + testandringar + de missade 472:199/214)
```

Reverterat:
```
$ bash scripts/k.sh bash -c 'git restore --staged . && git checkout -- . && git status'
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

Ingen commit, ingen push.

## Forslag

- Nasta session: `git apply --3way output/parkerat_647_648/662.patch` (innehaller 658 + 472:199/472:214 + resten av BCY-andringarna + kopior av de tva nya testfilerna behovs separat). Kor sviten pa nytt; om gron, commit som planerat.
- 658.patch bor skrivas om eller 662.patch bli den nya baspatchen (sa framtida sessioner inte trampar i samma missade rader).
- Ta bort `_FAKTARUTA_KOMPAKT`-konstanten i test_rokror_stos150_282.py helt (den ar nu tom-str och ger ingen semantisk check).
- Snap.py i output/korningar/662/ anvander bara `eldStartaSteg2()` + screenshot; for en riktig steg 2-bild behovs modellval ocksa. Enklaste fixen: later sessioner anropar sviten e2e_189-bilden istallet.

---

HEAD lokalt: 89fafdb996dfbec484207315226ae944d2882cde
origin/main: 89fafdb996dfbec484207315226ae944d2882cde
VPS: ej kontrollerad.

git status:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

SAMLAT
