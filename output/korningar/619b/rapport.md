# 619b — Testerna foljer 618:s Not 1-text

## AVT — Ratta
Status: OK

grep `-E "Tillåtet enligt|tillverkarnas anvisningar \(fall|Not 1"` tests/ traffade 5 filer. Bara en assertion var pa gammal Not 1-text (tests/test_a_matt_562.py:145). Resten anvander antingen 618:s nya text (test_not_under_nock_618.py, test_not_under_nock_496.py rad 67, 85), negativa asserts pa gamla formuleringar (rad 73, 91, 52, 79), eller enbart raden 'Not 1' som fortfarande ar giltig rubrik (test_fasadritning_tva_blad_501.py:1586, 1591).

Fil:rad fore (tests/test_a_matt_562.py:134-145):
```python
def test_562c_not1_taklutning_fran_nockhojd_med_genomforing():
    # AJV: med genomforing (bort fran nock, NVI fall 2) ska Not 1
    # visa samma lutning som anvandaren angett via nockhojd_m, aldrig 0.
    d = _d(genomforing_x_m=6.2, genomforing_y_m=1.0, a_matt_m=1.5,
            skorsten_over_nock_m=None)
    pdf, _, _ = rita_fasadritning(d)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    text = ''.join(p.get_text() for p in doc).replace('\n', ' ')
    doc.close()
    assert 'Not 1' in text
    assert 'taklutning 0\u00b0' not in text
    assert 'taklutning 26,5\u00b0' in text
```

Fil:rad efter (tests/test_a_matt_562.py:134-145):
```python
def test_562c_not1_taklutning_fran_nockhojd_med_genomforing():
    # AJV: med genomforing (bort fran nock, NVI fall 2) ska Not 1 finnas.
    # 618 gjorde Not 1 neutral (BFS 2024:7) utan taklutning-text; vinkeln
    # testas via test_562c_not1_taklutning_fran_nockhojd_mot_nock.
    d = _d(genomforing_x_m=6.2, genomforing_y_m=1.0, a_matt_m=1.5,
            skorsten_over_nock_m=None)
    pdf, _, meta = rita_fasadritning(d)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    text = ''.join(p.get_text() for p in doc).replace('\n', ' ')
    doc.close()
    assert 'Not 1' in text
    assert meta.get('taklutning_grader') == 26.5
```

Motivering: 618:s Not 1-text innehaller inte langre ordet 'taklutning'. Vinkelns korrekthet (26,5°) tacks fortfarande av syskontestet test_562c_not1_taklutning_fran_nockhojd_mot_nock (rad 148-157) via `meta.get('taklutning_grader') == 26.5` och `'26,5\u00b0' in text`. Ingen produktionskod andrad.

Fore (rodtest):
```
tests/test_a_matt_562.py:145: AssertionError
FAILED tests/test_a_matt_562.py::test_562c_not1_taklutning_fran_nockhojd_med_genomforing
1 failed, 71 passed, 3 skipped, 6 warnings in 101.58s (0:01:41)
```

## AVU — Prova och avslut
Status: OK

Kor de traffade filerna + test_not_under_nock_618, test_not_under_nock_496, test_not_layout_496b:
```
72 passed, 3 skipped, 6 warnings in 100.87s (0:01:40)
```

Commit + push:
```
[main cbdd0c2] Tester foljer Not 1 (619b)
 1 file changed, 5 insertions(+), 5 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   c4ae37e..cbdd0c2  main -> main
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/619b.md
```

## HEAD
```
main         cbdd0c2 Tester foljer Not 1 (619b)
origin/main  cbdd0c2 Tester foljer Not 1 (619b)
```

SAMLAT: OK
