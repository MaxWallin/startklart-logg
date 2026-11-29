# AVSLUTSRAPPORT session 377

Spec: `output/spec/377_ingen_bokstav_a.md` (4000 B).
HEAD vid start: `13819c63edfe099a102a0865787afdf8809212e2` (origin/main).

## HG — skarm och PDF utan A

Status: OK

`git switch main` + `git pull --ff-only` + `baslinje.py`:

```
Already on 'main'
Already up to date.
BASLINJE OK
```

Grep i `tests/` efter `eld-zbl|zq-badge|omr\u00e5de A|_bokstav_a_pos` (bara tillåtna testfiler):

```
tests/test_steg3_dator_overlay_368.py:102:            a_label: pos('.eld-zbl'),
tests/test_rattning_320.py:126:                '() => Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_rattning_320.py:156:                '() => Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_mobilzoom_331.py:118:                '  var zbl = Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_innervagg_356.py:75:                    '() => Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_innervagg_356.py:94:            assert 'Finns det en innerv\u00e4gg inom omr\u00e5de A' in txt, txt
tests/test_placering_zoner_ui_319.py:117:                '() => Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_iphone_steg3_329.py:4:(b) .eld-zbl har transparent bakgrund och ingen ram; en bokstav A
tests/test_iphone_steg3_329.py:103:                '() => Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_iphone_steg3_329.py:118:                '  var zbl = Array.from(document.querySelectorAll(".eld-zbl"))'
tests/test_pdf_layout_370.py:16:    _ELD_D, _ELD_W, _bokstav_a_pos, _bygg_innervaggrad, _draw_planritning_content,
tests/test_etiketter_overlapp_362.py:86:        '#eld-overlay .eld-innerv-label, #eld-overlay .eld-zbl";\n'
tests/test_stavning_steg3_333.py:103:            assert 'Finns det en innerv\u00e4gg inom omr\u00e5de A' in txt, txt
```

JS: `static/js/eldstad.js:871-873` zq-head utan `<span class="zq-badge">A</span>` + ny fragetext; `1739-1766` `_eldAHornPos` + `_eldOverlayAdd('eld-zbl', ...)`-anropet borttagna; `1674` selektorn utan `.eld-zbl`.
CSS: `static/css/main.css:249,255` `.eld-zbl`-regler borttagna.
PDF: `startklart/generators/planritning_inomhus.py:519-548,707-717` — `_bokstav_a_pos` + `a_t = ax.text(... 'A' ...)` + `a_bbox`/`blocked.append(a_bbox)` borttagna.

## HH — tester och bilder

Status: OK

Berorda tester (`-q -rs`, lokal server, port 8000):

```
149 passed, 4 skipped, 6 warnings in 872.66s (0:14:32)
```

De 4 skippade: `tests/test_pdf_layout_370.py:255` `pytest.skip('ingen innervagg')` i `test_vald_innervagg_har_langd` for de tre `_FALL`-raderna med `innervagg_finns: 'nej'` (pre-existerande skip; antal oforandrat).

Bilder i `output/e2e_377/` (via `skarmar.py`):

```
      125187  plan_fv.png
      124669  plan_horn.png
      126562  plan_mitt.png
       97939  steg3_dator.png
       90512  steg3_iphone_ja.png
```

Beskrivning efter Read:
- `steg3_dator.png`: steg 3 pa 1440x900, Nej vald. Markerat omrade = ljusbla streckad kvadrat runt eldstadssymbolen, ingen bokstav A. Fragan 'Finns det en innervagg inom det markerade omradet?' med undertext 'Inom 1 m fran eldstaden.'. Pil-etiketter `3,5 m` och `3,1 m`.
- `steg3_iphone_ja.png`: steg 3 pa 390x844, Ja + Framfor + brannbar Ja. Lila omrade runt eldstaden med lila innervagg-streck, pil-etiketter `< 1 m` och `3,5 m`. Ingen bokstav A.
- `plan_mitt.png`: 0160 Taby Lahall 12:9, eldstad i mitten, `3,5 m`/`3,1 m`-pilar, VARDAGSRUM-rumsnamn under eldstaden, 'Ingen innervagg inom 1 m fran eldstaden.' Ingen A.
- `plan_horn.png`: 0160, eldstad i horn, tva `0,0 m`-pilar, VARDAGSRUM norr om eldstaden. Ingen A.
- `plan_fv.png`: 0160, eldstad i mitten + Ja Framfor+Vanster brannbar. Lila omrade + tva lila innerv-streck + tva `< 1 m`-pilar. VARDAGSRUM-rumsnamn. 'Innervagg inom 1 m fran eldstaden: framfor, vanster (brannbar).' Ingen A.

Nya tester i `tests/test_ingen_a_377.py` (176 rader): ingen `.eld-zbl` i #eld-overlay 1440x900 + 390x844, ingen `.zq-badge` med 'A', fragetext exakt 'Finns det en innervagg inom det markerade omradet?', ingen 'omrade A' i static/, PDF utan textspan 'A' for mitt/horn/framfor+vanster.

Tillatna teststandringar (10 filer, inga nya skip, inga borttagna kontroller utover de som galler A):
- `test_pdf_layout_370.py`: docstring + import utan `_bokstav_a_pos`; `test_a_inom_inre_och_omrade` → `test_ingen_bokstav_a_i_pdf`; A-check tog bort ur `test_pil_etikett_utan_overlapp`.
- `test_stavning_steg3_333.py:103`: 'omrade A' → 'det markerade omradet'.
- `test_innervagg_356.py`: docstring + `test_ett_omrade_utan_bokstav_och_en_innervaggsfraga` (labels == []) + ny fragetext.
- `test_placering_zoner_ui_319.py`: docstring + `labels == []`.
- `test_iphone_steg3_329.py`: docstring + `test_ingen_zbl_i_overlay` + `test_ingen_zbl_oavsett_placering` (asserts n == 0).
- `test_rattning_320.py`: `test_ingen_zonbokstav_pa_iphone_390` + `test_ingen_omradesbokstav` (asserts n == 0 / labels == []).
- `test_etiketter_overlapp_362.py`: docstring + selektor utan `.eld-zbl`.
- `test_steg3_dator_overlay_368.py`: `assert m['a_label'] is None` i tre tester.
- `test_mobilzoom_331.py`: docstring + `zbl_n == 0`.
- `test_innervagg_server_356.py`: docstring + `test_pdf_saknar_bokstav_a` + `assert not a_rects`.

## HI — avslut

Status: OK

STATUS.md: `## Session 377 (2026-11-03) — Ingen bokstav A: det markerade området` overst, 'Senast uppdaterad: 2026-11-03 (session 377)', session 374 flyttad till `docs/status_arkiv.md` (overst).

```
   16496 STATUS.md
```

Commit + push:

```
[main fe68645] feat(session377): ingen bokstav A
 16 files changed, 252 insertions(+), 198 deletions(-)
 create mode 100644 tests/test_ingen_a_377.py
To https://github.com/MaxWallin/StartKlart.git
   13819c6..fe68645  main -> main
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad (port 8000 fri):

```
stoppad
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/377.md
```

Fallna kommandon ur granskning (inte kodkorningar, inte produktion):

- 2026-11-03T16:57:17Z exit=2 `python3 scripts/baslinje.py 13819c63edfe099a102a0865787afdf8809212e2` (fel syntax; direkt korrigerat med `--head`)
- 2026-11-03T17:14:03Z exit=1 `sleep 1` (satt efter kommandot som provade kat av bakgrundstask-fil)
- 2026-11-03T17:41:28Z exit=1 `lsof -i :8000` (ingen trafik pa port, exit 1 vantat)

VPS: ej kontrollerad.

granska.

## Forslag

- Byggsession 378 nasta: punkt 4 (dator-zoom) ur `output/spec/375_kartlaggning_resultat.md` Byggsession 380-forslaget. Nytta: dator-anvandaren ser inzoomad bild som pa iPhone. Risk: `test_mobilzoom_331.py` maste skrivas om helt.
- `_rects_overlap` + `_hamta_rects` i `tests/test_iphone_steg3_329.py` ar nu dod kod efter session 377. Nytta: Mindre underhall. Risk: Trivial.

## HEAD

- HEAD lokalt: `fe68645fea47bbb19c5e65965ef92285864b6686`
- origin/main: `fe68645fea47bbb19c5e65965ef92285864b6686`
- VPS: ej kontrollerad
