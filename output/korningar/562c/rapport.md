# Rapport 562c — A-matt sista rattningar (taklutning i Not 1, teckenforklaring planritning)

Startlage: HEAD `dbba671` (A-matt rattningar (562b)), arbetstrad ren. Ingen deploy.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/562c_a_matt_sista.md
    2564 /Users/max/StartKlart/output/spec/562c_a_matt_sista.md
```

## AJU — git-lage. Status: OK

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
$ git log --oneline -3
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
c850042 docs: uppdatera CLAUDE.md och STATUS.md
$ git rev-parse origin/main
dbba6713998eba483b2d13e5dd1bf16a075b31e7
$ git rev-parse HEAD
dbba6713998eba483b2d13e5dd1bf16a075b31e7
```

562b:s andringar ar committade som `dbba671` och pushade (origin/main = HEAD). Inga ocommittade filer kvar fran 562b.

## AJV — taklutning i Not 1 och vinkelmarkering. Status: OK

Orsak: `startklart/generators/fasadritning.py:1735` gjorde `nock, lut = _rakna_nock(d)` men skrev inte tillbaka det beraknade `lut` till `d`. Nar anvandaren skickade `nockhojd_m` men inte `taklutning_grader` (vilket ar fallet fran `_bygg_fasad_dict`-flodet), lamnade `d` saknande `taklutning_grader`. `_bygg_not1_text` (fasadritning.py:1304) och arc-ritningen i `_rita_vy_langsida` (fasadritning.py:1590) laser `d.get('taklutning_grader') or 0.0` och fick darfor 0 — darav "taklutning 0°" i Not 1 och saknad vinkelbage pa F-02 nar genomforing anges. Utan genomforing visas Not 1 inte alls (fall 1 har tillrackligt hog skorsten), sa buggen var inte synlig dar.

Rattning i `startklart/generators/fasadritning.py`:
- Rad 1736 ny: `d['taklutning_grader'] = lut` (efter `nock, lut = _rakna_nock(d)`). Samma lutning gar nu till Not 1-texten (`_bygg_not1_text`), arc-ritningen i `_rita_vy_langsida` och meta-utdata.

Verifierat via `scripts/bilder_562c.py` for fallet `med_amatt_1_5_bort_fran_nock` (NVI fall 2 → Not 1 skrivs):

```
Not 1: Skorstenen under nock 0,41 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten–nock 3,35 m (minst 2,3 m) och taklutning 26,5° (över 25°) ger krav minst 1,2 m över taktäckningen.
```

Inga forekomster av `taklutning 0°` i PDF:erna (alla tre fallen).

Testandringar i `tests/test_a_matt_562.py`:
- Nytt test `test_562c_not1_taklutning_fran_nockhojd_med_genomforing` (13 rader, bort-fran-nock, fall 2) — PDF innehaller `Not 1`, `taklutning 26,5°`, aldrig `taklutning 0°`.
- Nytt test `test_562c_not1_taklutning_fran_nockhojd_mot_nock` (10 rader, mot nock, fall 1) — meta innehaller `taklutning_grader == 26.5` och PDF innehaller `26,5°`, aldrig `taklutning 0°`.

Not: lutningen 26,5° foljer av `atan((4.92-2.75)/(8.7/2)) ≈ 26,52°` som `_rakna_nock` avrundar till en decimal (fasadritning.py:77). Max skrev 27° i specen — den exakta siffran ur dagens data ar 26,5° och den visas konsekvent i alla texter och i vinkelbagen.

```
$ python3 -m pytest tests/test_a_matt_562.py -q
11 passed, 5 warnings in 7.99s
```

## AJW — teckenforklaring planritning. Status: OK

Orsak: `startklart/generators/planritning_inomhus.py:1010` ritade `ax.legend(loc='upper right', fontsize=7)` som placerar teckenforklaringen inne i axeln vid ovre hogra hornet. Byggnaden tacker ca 0–bw, 0–bh i axelns koordinater, och med axlarnas xlim/ylim lamnas bara ca 10 % marginal i varje hogra/overkant. Legendens bbox hamnar da pa byggnadens topplinje.

Rattning i `startklart/generators/planritning_inomhus.py`:
- Rad 1010–1013: `ax.legend` far `bbox_to_anchor=(1.01, 1.0)` + `loc='upper left'` + `borderaxespad=0.0` + `framealpha=0.95`. Teckenforklaringen placeras strax hoger om axlarna, i marginalen mellan axlar och namnruta (inte inne i ritningsytan).

`bbox_inches='tight'` (PNG) och axlarnas fasta placering i PDF:en (via `fig.add_axes`) tar med teckenforklaringen i utdata. Byggnadens bbox ligger kvar i x∈[0, bw] och berors inte.

Testandring i `tests/test_a_matt_562.py`:
- Nytt test `test_562c_teckenforklaring_overlappar_inte_byggnad` (ca 60 rader) — ritar `_draw_planritning_content` i ett testfigurspar, konverterar legendens window-bbox och byggnadens bounds till display-koordinater och assertar att skarningen ar noll i x- eller y-led.

```
$ python3 -m pytest tests/test_a_matt_562.py -q
11 passed, 5 warnings in 7.99s
```

## AJX — bilder, tester, avslut. Status: OK

`scripts/bilder_562c.py` nytt (kopierat fran `scripts/bilder_562b.py`, pekar mot `output/korningar/562c/bilder/`). Tillagg i sammanfattning: `taklutning_grader` och `not_1_text` for varje fall.

```
$ python3 scripts/bilder_562c.py
Klart: /Users/max/StartKlart/output/korningar/562c/bilder
  {'fall': 'utan_genomforing', 'nvi_fall': 1, 'nockhojd_m': 4.92, 'skorsten_topp_m': 5.36, 'skorsten_over_nock_m': 0.44, 'skorsten_over_takbelaggning_m': 1.3, 'nvi_min_over_taktackning_m': 1.3, 'a_matt_m': None, 'genomforing_y_m': 2.5, 'taklutning_grader': 26.5, 'not_1_text': ['Byggnadens matt...; vagghojd och taklutning angivna av sokanden', ...]}
  {'fall': 'med_amatt_1_5_mot_nock', ..., 'taklutning_grader': 26.5, 'not_1_text': ['...vagghojd och taklutning angivna av sokanden', ...]}
  {'fall': 'med_amatt_1_5_bort_fran_nock', ..., 'taklutning_grader': 26.5, 'not_1_text': ['Tillatet enligt branschstandard (NVI 3000, fall 2): avstand skorsten-nock 3,35 m (minst 2,3 m) och taklutning 26,5° (over 25°) ger krav minst 1,2 m over taktackningen', ...]}
```

Tolv bildfiler + `sammanfattning.json` i `output/korningar/562c/bilder/`.

Korda tester (specens lista):

```
$ python3 -m pytest tests/test_a_matt_562.py tests/test_skorsten_hojd_559.py tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py tests/test_planritning_namnruta_537.py tests/test_fasadritning_tva_blad_501.py tests/test_sparr3_utkast_434.py tests/test_genomforing_410.py tests/test_rattning_411.py tests/test_fasad_nvi3000_408.py tests/test_skorstenshojd_544.py tests/test_skorsten_nock_475.py tests/test_fasadlayout_449.py tests/test_lahall_vyer_449.py -q
182 passed, 10 skipped, 6 warnings in 136.81s (0:02:16)
```

Playwright kordes inte — ingen frontend-andring i 562c.

## Forslag

- STATUS.md bor uppdateras nar 562c pushats (separat `docs:`-commit per CLAUDE.md-reglerna).
- Overvag att lyfta `_rakna_nock`-returen till ett tydligt dict-fragment (`{'nock': ..., 'taklutning_grader': ...}`) sa att det inte gar att missa att skriva tillbaka alla beraknade falt till `d` — buggen i AJV uppkom just for att ett berakningsresultat lamnades utanfor dict:en. Ej gjort nu for att halla patchen minimal.

## HEAD och origin (efter push)

```
$ git rev-parse HEAD
cfa28be378ec05e316be87bef735aaa30edb4bb9
$ git rev-parse origin/main
cfa28be378ec05e316be87bef735aaa30edb4bb9
```

HEAD lokalt (main): `cfa28be` · origin/main: `cfa28be` · VPS: ej kontrollerad.

SAMLAT: OK
