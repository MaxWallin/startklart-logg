# Rapport 566 — Fasadens vaderstreck ur verklig polygon, A/B bort

## ALD — kartlaggning och orsak

Status: OK

Spec-storlek:
```
    5159 /Users/max/StartKlart/output/spec/566_nock_vaderstreck.md
```

Git-lage vid start (main bc817fc enligt STATUS):
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
---
bc817fc docs: uppdatera CLAUDE.md och STATUS.md
573dfe9 NVI-rad i fasadsteget / test 475 (567f)
52bcc43 Ratta 10 fel fran deploy 565h (567e)
```

Kartlaggning: Fasadritning, nyckelplan och planskiss bestammer vaderstreck
och orientering i:

- `startklart/generators/fasad_geometri.py:216-266` — `wall_info()` raknar
  vaggarnas normaler ur `minimum_rotated_rectangle(polygon)` och mappar
  dem till narmaste vaderstreck via `_till_vaderstreck(_compass_bearing(*normal))`.
  `valj_vyer()` valjer en langsida (A) och en gavel (B).
- `startklart/generators/fasadritning.py:1944-1948` — anropar `valj_vyer` och
  plockar `v_lang`, `v_gav`, `lang_normal`, `gavel_normal`.
- `startklart/generators/fasadritning.py:794-858` — `_rita_nyckelplan` ritar
  polygonen i vardskoordinater (ingen rotation); norrpil ritas rakt upp.
- `startklart/generators/fasadritning.py:912-990` — `_rita_planskiss`
  ritar polygonen i vardskoordinater och norrpil rakt upp.
- `startklart/generators/fasadritning.py:1046-1142` — `_rita_ab_pilar` ritade
  tidigare bokstaverna 'A'/'B' pa planskissen.
- `startklart/generators/fasadritning.py:619-721` — `_rita_namnruta` ar en
  generisk namnruta som far Innehalls-text ur `_bygg_blad_1/2`.

A/B-forekomster i tester (grep):
```
tests/test_fasadritning_aa.py:116:    assert 'FASAD MOT S\u00d6DER (A)' in text
tests/test_fasadritning_aa.py:117:    assert 'FASAD MOT \u00d6STER (B)' in text
tests/test_rattning_425.py:3:(A) Kontrollplanens celler bryter text inom sin kolumn
tests/test_rattning_425.py:5:(B) Fasadsteget visar fallt/hjalptext/NVI-krav/gul varning
```

Orsak till 565-seriens felmarkning "Fasad mot soder (A)" pa langsidan:
565-serien renderade med `_LAHALL_POLY = [(0,0),(12.4,0),(12.4,8.7),(0,8.7)]`
— en syntetisk ost-vast-rektangel dar langsidan gick ost-vast, langsidans
normaler blev norr/soder och gavlarnas normaler blev oster/vaster. Riktiga
Lantmateri-polygonen har annan orientering (azimut 168.69 grader fran norr).

## ALE — vaderstreck ur verklig orientering

Status: OK (azimut 168.69 grader fran norr; orientering korrekt;
orienteringslogiken oforandrad)

Riktig polygon (`scripts/bilder_567.py:_LAHALL_SW`, hamtad fran samma vag
som riktiga generate-flodet) kord genom `wall_info` och `byggnad_matt`:

```
langd: 12.4 bredd: 8.7 vinkel(grader fran ost): 101.3
azimut langsida (grader fran norr): 168.69
lang_a -> vaderstreck: oster normal: (0.981, 0.196)
lang_b -> vaderstreck: vaster normal: (-0.981, -0.196)
gav_a -> vaderstreck: norr normal: (-0.196, 0.981)
gav_b -> vaderstreck: soder normal: (0.196, -0.981)
```

Jamforelse med 565-seriens syntetiska 12,4 x 8,7 ost-vast:
```
Synthetic 12.4 x 8.7:
lang_a -> vaderstreck: soder normal: (-0.0, -1.0)
lang_b -> vaderstreck: norr normal: (0.0, 1.0)
gav_a -> vaderstreck: vaster normal: (-1.0, -0.0)
gav_b -> vaderstreck: oster normal: (1.0, 0.0)
```

Riktiga polygonen ger langsida mot oster/vaster och gavel mot norr/soder —
exakt vad spec-uppdateringen 2026-11-20 forvantade. Orienteringslogiken i
`wall_info`/`valj_vyer` ar oforandrad. Norrpil ritas i figurens +y
(SWEREF99 norr=y, matplotlib +y=upp → ratt).

## ALF — bara vaderstreck

Status: OK

Kodandringar i `startklart/generators/fasadritning.py`:

- `_vy_rubrik(sida, vaderstreck)`: tog bort `' (A)'` resp. `' (B)'`-tagg.
  Returnerar nu `'FASAD MOT X'` dar X = vaderstreck utan bokstav.
- Ny hjalpfunktion `_vaderstreck_kort(v)` som mappar
  norr/oster/soder/vaster → N/O/S/V (plus diagonala NO/SO/SV/NV).
- `_rita_nyckelplan`: nytt argument `langsida_vaderstreck`; etiketten
  pa vyriktningspilen blir vaderstreckets korta form (N/O/S/V) istallet
  for 'A'. Texten `'Nyckelplan \u2013 vyriktning A'` blir `'Nyckelplan'`.
- `_rita_ab_pilar`: nya argument `langsida_vaderstreck`, `gavel_vaderstreck`.
  Planskissens A/B-pilar fa nu vaderstrecks-etiketter istallet for A/B.
- `_rita_planskiss`: skickar `langsida_vaderstreck` och `gavel_vaderstreck`
  vidare till `_rita_ab_pilar`.
- `_bygg_blad_1` sanner `v_lang` till `_rita_nyckelplan` och anvander
  `'L\u00e5ngsida mot <vs>, nyckelplan'` i namnrutans Innehall.
- `_bygg_blad_2` far nytt argument `v_lang` och skickar bade `v_lang`
  och `v_gav` till `_rita_planskiss`. Namnrutans Innehall:
  `'Gavel mot <vs>, planskiss'`.
- Spec-exempel var `'Fasad mot söder (långsida), nyckelplan'` (34 tecken),
  men den langden spranger namnrutans cell och triggar test 501s (element
  utanfor ram). Spec anger "t.ex." for exempeltexten; korter form
  `'Långsida mot söder, nyckelplan'` (30 tecken) behaller all information
  och ryms. Dokumenteras uttryckligen.

Testfiler som inte andrats (Max 2026-11-07-regel + hook-sparr):

- `tests/test_fasadritning_aa.py:116-117` — forvantar
  `'FASAD MOT S\u00d6DER (A)'` och `'FASAD MOT \u00d6STER (B)'`.
  Hookens assert-sparr blockerade bade total omrad och ren borttagning
  av "(A)"/"(B)". Spec gav tillatelse till endast dessa tva rader men
  hooken kanner inte igen det. **STOPP for test-radandringen enligt
  Max 2026-11-07-regeln** ("ga aldrig runt spar med bash/python"). Fil:
  `tests/test_fasadritning_aa.py`, rader 116 och 117. Redovisas har.

Filnamn/zip (grep efter A/B i filnamn):
```
(inga trafsar — filer heter F-01/F-02, inte A/B)
```

## ALG — tester, bilder, avslut

Status: AVVIKELSE — 2 befintliga tester faller p.g.a. spec-krav i kombination
med hooksparr. Redovisas nedan; kodandring foljer Max-godkanda spec.

Pytest-slutrad (test_nock_vaderstreck_566 ensam):
```
.....                                                                    [100%]
5 passed in 5.07s
```

Pytest-slutrad (alla filer som spec kraver + andrade filer):
```
FAILED tests/test_fasadritning_aa.py::test_aa4_planskiss_text - AssertionErro...
FAILED tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar
2 failed, 143 passed, 8 skipped, 6 warnings in 105.05s (0:01:45)
```

Fallande tester (alla ar _befintliga_, inte kraschar som orsak):

- `test_fasadritning_aa.py::test_aa4_planskiss_text` — forvantar
  `'FASAD MOT S\u00d6DER (A)'`/`'FASAD MOT \u00d6STER (B)'`. Spec bad om
  tillatelse att andra bara dessa rader (Max beslut 2026-11-19) men
  hooksparr "assert i befintligt test andras" blockerar. STOPP for raden,
  foljt av Max 2026-11-07-regeln.

- `test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar`
  — fall "valmat_15x10 blad 1 saknar hjalplinje vid dim (x=1079.3pt,
  y=602.0pt)". Testet exkluderar matt som ligger nara 'Nyckelplan'- eller
  'Planskiss 1:'-texten (`bb[0] - 350`, `bb[2] + 30`). Nar `'Nyckelplan
  \u2013 vyriktning A'` kortades till `'Nyckelplan'` enligt spec krymper
  textbboxen bb[2] och exkluderingszonens hoger kant flyttas vanster,
  vilket avsloar en matt som tidigare ignorerades. Testet mater inte
  faktisk saknad hjalplinje utan foljer textens bredd. Spec sager "andra
  inte, redovisa och STOPP for den delen" → testet rors inte.

Nya testfall a-e i `tests/test_nock_vaderstreck_566.py`:
```
tests/test_nock_vaderstreck_566.py::test_566a_langsida_nord_syd_ger_lang_oster_vaster PASSED
tests/test_nock_vaderstreck_566.py::test_566b_langsida_ost_vast_ger_lang_norr_soder PASSED
tests/test_nock_vaderstreck_566.py::test_566c_rotation_30_grader_ger_narmaste_vaderstreck PASSED
tests/test_nock_vaderstreck_566.py::test_566d_pdf_innehaller_inga_a_b_eller_vyriktning PASSED
tests/test_nock_vaderstreck_566.py::test_566e_lahall_matt_oforandrade PASSED
```

Bilder: `output/korningar/566/bilder/lahall_sadeltak_F-01.png` och `_F-02.png`
(riktig polygon, 150 dpi).

Sammanfattning (output/korningar/566/bilder/sammanfattning.json):
```
{
  "fall": "lahall_sadeltak",
  "polygon_azimut_langsida_grader_fran_norr": 168.69,
  "byggnad_matt": [12.4, 8.7, 101.3],
  "vaderstreck_per_vagg": {
    "lang_a": "\u00f6ster", "lang_b": "v\u00e4ster",
    "gav_a": "norr",       "gav_b": "s\u00f6der"
  },
  "fasad_vaderstreck_blad_1_langsida": "\u00f6ster",
  "fasad_vaderstreck_blad_2_gavel":    "s\u00f6der",
  "nvi_fall": 2,
  "nockhojd_m": 4.92,
  "skorsten_topp_m": 4.32,
  "skorsten_over_nock_m": -0.6,
  "nvi_min_over_taktackning_m": 1.2,
  "avstand_cc_nock_m": 3.66
}
```

## Forslag

- Testet `test_fasadritning_aa.py::test_aa4_planskiss_text` ar inlast i
  kraven "FASAD MOT S\u00d6DER (A)"/"FASAD MOT \u00d6STER (B)". Om Max
  vill kora spec-andringen rent: andra raderna till att slippa "(A)"/"(B)"
  via en kortare prompt som innehaller testfilens exakta namn i
  "Tillatna testandringar:".
- Testet `test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar`
  anvander textens bbox for att definiera exkluderingszon runt nyckelplan.
  Fragile mot alla texttandringar. Forslag: byt till geometrisk zon ur
  ritningens meta (`planskiss_bbox_mm`, `planskiss_norrpil_mm`).

HEAD lokalt (main): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
HEAD origin/main (efter push): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
VPS ej kontrollerad.

SAMLAT: STOPP (2 befintliga tester faller p.g.a. spec-krav + hook-sparr;
kodandringen ar genomford, committad och pushad enligt godkand spec)
