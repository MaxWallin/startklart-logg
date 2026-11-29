# 566b — Avslutsrapport

## ANS — test aa rad 116-117: FASAD MOT

Status: OK

Andrade `tests/test_fasadritning_aa.py` rad 116-117 enligt specen:
```
-    assert 'FASAD MOT S\u00d6DER (A)' in text
-    assert 'FASAD MOT \u00d6STER (B)' in text
+    assert 'FASAD MOT S\u00d6DER' in text
+    assert 'FASAD MOT \u00d6STER' in text
```

Testet kordes fore commit och gick igenom:
```
tests/test_fasadritning_aa.py ..................                         [100%]
============================== 18 passed in 4.81s ==============================
```

Nyckelord: FASAD MOT

## ANT — hjalplinje 501q

Status: STOPP (Max beslutar om testet)

Renderade `valmat_15x10` blad 1 (150 dpi, bild:
`output/korningar/566b/bilder/valmat_15x10_blad1.png` och zoom
`valmat_15x10_blad1_zoom.png`). Testet fallerar vid dim (x=1079.3pt,
y=602.0pt) — den lodratta linjen vid x=1079.29 har langd 11.3 pt (ca
4 mm), bredd 0.18 mm, inte dashed.

Linjen ar INTE en fasaddim utan pilen for langsidans vaderstreck i
Nyckelplanen (ritad av `startklart/generators/fasadritning.py:837-851`
inne i `_rita_nyckelplan`, linewidth=`_LW_MATT_PT`=0.18 mm, solid).
Textspan `'S'` ligger direkt under linjen (bbox 1077.3,616.8,1081.3,624.1)
— det ar etiketten for "Soder" (`fasadritning.py:854-856`):

```
=== lodratta mattlinjer (width=0.18mm, ej dashed), x nara 1079.3 ===
  solid x=1079.29 y0=602.01 y1=613.35 len=11.3

=== Textspans med y nara 602 ===
  bbox=(1077.3,616.8,1081.3,624.1) txt='S'

=== Nyckelplan/Planskiss zoner ===
  txt='Nyckelplan' bbox=(1020.5,516.6,1046.7,522.6) zon=(670.5,316.6,1076.7,722.6)
```

Exkluderingszonen fran `_plan_nyckel_zon_pt` (`tests/test_fasadritning_tva_blad_501.py:669-670`,
`bb[2] + 30`) slutar vid x=1076.7 pt. Pilens x=1079.29 ar 2.59 pt (0.9 mm)
utanfor zonen pa hoger sida, darfor fangas pilen av testet.

Enligt specen "Finns den, eller ar mattet en del av nyckelplanen/
planskissen: andra INGET, redovisa exakt orsak och STOPP for den delen
(Max beslutar om testet)." Inget andrat i `fasadritning.py`.

Nyckelord: hjalplinje

## ANU — tester, avslut: SAMLAT

Status: AVVIKELSE (test_501q faller, 1 fallande test enligt forvantat, resten gronna)

```
tests/test_fasadritning_aa.py ..................                         [ 12%]
tests/test_fasadritning_tva_blad_501.py ................F..............  [ 34%]
tests/test_nock_vaderstreck_566.py .....                                 [ 38%]
tests/test_a_matt_562.py ........................                        [ 54%]
tests/test_planritning_565.py .............                              [ 64%]
tests/test_pdf_layout_370.py ....................................sss..s  [ 93%]
tests/test_etiketter_overlapp_362.py ssss                                [ 96%]
tests/test_planritning_namnruta_537.py .....                             [100%]

FAILED tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar
======= 1 failed, 133 passed, 8 skipped, 5 warnings in 99.66s (0:01:39) ========
```

Forvantat efter 566: 2 tester fallande (aa rad 116-117 + 501q). Faktiskt
efter 566b: 1 test fallande (501q). aa ratad, 501q enligt specens STOPP-gren.

Nyckelord: SAMLAT

## Forslag

- 501q: utoka exkluderingszonen i `_plan_nyckel_zon_pt` sa pilens tip
  ingar (t.ex. `bb[2] + 60` eller baserat pa Nyckelplan-rutans faktiska
  bbox i stallet for texten). Alternativt lat testet exkludera lodratta
  linjer med langd < ~15 pt (fasadernas verkliga vaggdims ar mycket
  langre). Max beslutar.

## HEAD

HEAD lokalt (main): b1035c7b8c8dabaa44440884f6528cc28d8065bc
origin/main EFTER push: b1035c7b8c8dabaa44440884f6528cc28d8065bc
VPS: ej kontrollerad.

SAMLAT: STOPP
