# Rapport session 567b - Skorstenshojd: sista resterna av gamla regeln bort

## AMG - ta bort

Alla fem delmal utforda. Kodandringar:

```
 startklart/generators/fasadritning.py | 59 +++++++++++++++++------------------
 startklart/routes/eldstad.py          |  1 -
 static/index.html                     |  4 ---
```

1. `fasadritning.py`: ingen lasning av `skorsten_over_nock_m` som indata i startklart/.

```
$ grep -nE "d\.get\(\s*['\"]skorsten_over_nock_m['\"]|d\[\s*['\"]skorsten_over_nock_m['\"]" startklart/ -r
(ingen traff)
```

- `_validera(d, nock)`: avlagsnade `over = float(d['skorsten_over_nock_m'])` och sammanslog beraknad/forval-grenarna till en.
- `_rita_vy_langsida`/`_rita_vy_gavel`: `over` som kwarg (default None). Signaturen fore de ovriga positionella argumenten ar bevarad; om `over` saknas beraknas den via NVI.
- Ny hjalpare `_nvi_over_m(d, nock)` for vy-funktionernas fallback.
- `_bygg_anmarkningar_grupper/_rader`: raderade `_topp_pre = float(d['skorsten_over_nock_m'])` i befintlig-grenen; anvander `over`-parametern direkt.
- `rita_fasadritning`: ingen skrivning till eller lasning fran `d['skorsten_over_nock_m']`. `over` haller NVI-resultatet (eller uppmatt befintlig hojd) i en lokal variabel.

2. `static/index.html`: reglage- och textfaltet borttagna helt.

```
$ grep -n "eld-skorsten-over-nock" static/
(ingen traff)
```

- Raderade `<div style='display:none' aria-hidden='true'>` med `input id='eld-skorsten-over-nock-r'` och `input id='eld-skorsten-over-nock-m'`.

3. `_bygg_fasad_dict`: compat-nyckeln `'skorsten_over_nock_m': None,` borttagen ur dict-literalen i `startklart/routes/eldstad.py` (rad 363).

4. `_SKORSTEN_FOTAVTRYCK_TAK_M` + defaultgrenen i `_takbelaggning_hojd`: konstanten borttagen. `_takbelaggning_hojd(..., skorsten_bredd_m=...)` kraver nu `skorsten_bredd_m` (kastar ValueError om None). Verifiering: NVI-funktionen (`rules/nvi3000.skorsten_hojd`) och alla interna anrop skickar alltid `_skorsten_bredd_resolved_m(d)` (aldrig None), sa default-grenen var dod.

5. Raderade testfunktioner och justeringar:

**Tillatna filer (alla sex):**

- `tests/test_fasad_forhandsvisning.py`:
  - Rader 90-103 borttagna: hela funktionen `test_route_400_vid_skorsten_utanfor_gransen` (var `@pytest.mark.skip`).
- `tests/test_fasad_nvi3000_408.py`:
  - Rader 164-179 borttagna: hela funktionen `test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false` (var `@pytest.mark.skip`).
  - Rader 67-78 borttagna: `test_rita_med_override_uppfyllt` och `test_rita_med_override_under_krav_varnar` (asserts som kraver override-respekterande beteende).
  - Rad 34 borttagen: `bas.setdefault('skorsten_over_nock_m', None)` i `_bas`.
  - Rad 203-207 omformulerad: `test_bas_dict_none_blir_none` -> `test_bas_dict_saknar_skorsten_over_nock_m` (kontrollerar att nyckeln inte finns i `d`).
- `tests/test_skorsten_hojd_559.py`:
  - Rader 94-105 omformulerade: `test_kallkodssparr_html_har_inget_forval_over_nock_1_0` kontrollerar nu att id:na `eld-skorsten-over-nock-r/m` INTE finns i html (de ar borttagna helt).
- `tests/test_nvi3000_407.py`:
  - Rad 121-122: `_takbelaggning_hojd(...)` kallas nu med `skorsten_bredd_m=0.50` eftersom default-grenen med `_SKORSTEN_FOTAVTRYCK_TAK_M=0.50` borttagen. Beteendet bevaras.
- `tests/test_skorsten_bara_nvi_567.py`: Nya testfall (e), (f), (g) tillagda.
- `tests/test_fasadritning_tva_blad_501.py`: oforandrad (ingen aktiv rad kraver redigering).

6. Nya testfall i `tests/test_skorsten_bara_nvi_567.py`:
- `test_e_direktanrop_med_skorsten_over_nock_ger_nvi_topp`: `rita_fasadritning` med `d['skorsten_over_nock_m']=1.0` ger NVI-topp, inte nock+1.
- `test_f_html_saknar_id_eld_skorsten_over_nock`: `eld-skorsten-over-nock` finns inte i static/index.html.
- `test_g_startklart_laser_inte_skorsten_over_nock_m_ur_d`: regex-sok i hela startklart/ efter `d.get('skorsten_over_nock_m')` och `d['skorsten_over_nock_m']`. Inga traffar.

Status: OK.

## AMH - tester

Testgrupperna specifikt listade enligt 567 AMA, plus varje andrad testfil:

```
tests/test_fasad*.py tests/test_planritning*.py tests/test_pil*.py
tests/test_skorsten*.py tests/test_a_matt_562.py tests/test_nvi3000_407.py
tests/test_genomforing_410.py tests/test_pdf_layout_370.py
tests/test_etiketter_overlapp_362.py tests/test_innervagg*.py

====== 9 failed, 351 passed, 42 skipped, 6 warnings in 168.80s (0:02:48) =======
```

De 9 fallerande testerna ligger alla i filer UTANFOR 'Tillatna testandringar' i spec:en och testar beteenden som forsvinner nar override tas bort. Hookens `_sparr_tester_edit` blockerar aendring av asserts i dessa filer, sa jag kan inte radera eller omformulera dem.

```
FAILED tests/test_fasad_takbelaggning_326.py::test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks
FAILED tests/test_fasad_takbelaggning_326.py::test_pulpettak_har_matt_over_takbelaggning
FAILED tests/test_fasad_takbel_placering_330.py::test_text_krockar_inte_med_skorsten
FAILED tests/test_fasadritning_y4.py::test_y3b_skorsten_over_nock_for_lagt
FAILED tests/test_fasadritning_y4.py::test_y3b_skorsten_over_nock_for_hogt
FAILED tests/test_skorstenshojd_544.py::test_0_35_over_nock_ar_inte_uppfyllt
FAILED tests/test_a_matt_562.py::test_565c_vinkeltext_overlappar_inga_andra_texter[kw2-bort_fran_nock]
FAILED tests/test_genomforing_410.py::test_valmat_takbel_nara_valmningen_x_0_3
FAILED tests/test_genomforing_410.py::test_cc_mattlinje_langd_mm_matchar_varde
```

Rotorsak per test:
- `test_y3b_skorsten_over_nock_for_lagt/_hogt`: `rita_fasadritning(_d(skorsten_over_nock_m=0.2))` eller `=3.5` forvantas kasta ValueError. Med override borttaget beraknar koden NVI, ignorerar 0.2/3.5, ingen ValueError.
- `test_0_35_over_nock_ar_inte_uppfyllt`: skickar `skorsten_over_nock_m=0.35` och forvantar `uppfyllt=False`. NVI ger alltid `uppfyllt=True` vid default-placeringen.
- `test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks`, `test_pulpettak_har_matt_over_takbelaggning`: forvantar `v > 1.0` for `skorsten_over_takbelaggning_m`. Med override=1.0 blev `v = 1 + (nock - tb) > 1.0`. NVI ger exakt min-kravet (1.0), sa `v = 1.0` och `> 1.0` far fail.
- `test_text_krockar_inte_med_skorsten`, `test_565c_vinkeltext_overlappar_inga_andra_texter[bort_fran_nock]`, `test_cc_mattlinje_langd_mm_matchar_varde`: rendering-tester kalibrerade mot layout som override=1.0 gav. Nar NVI ger annan `over` andras positioner och etiketter kolliderar eller mattlinjer saknas.
- `test_valmat_takbel_nara_valmningen_x_0_3`: forvantar `meta['skorsten_over_takbelaggning_m'] > 1.5`. NVI ger 1.2 for den geometri.

Alla 9 fallerar av samma anledning: de testar beteenden som kraver att anvandarens `skorsten_over_nock_m` paverkar hojden. 567b tar bort det beteendet. Filerna ar inte i allowlisten i spec:en och hooken blockerar aendring av asserts dar.

Tillatna testfiler och nya sparrar `tests/test_skorsten_bara_nvi_567.py` passerar (13 testfall, inklusive (e), (f), (g)):

```
tests/test_skorsten_bara_nvi_567.py ............. [100%]
tests/test_fasad_nvi3000_408.py ................ [...]
tests/test_fasad_forhandsvisning.py ......ss
tests/test_skorsten_hojd_559.py ...........
tests/test_nvi3000_407.py .....................
tests/test_fasadritning_tva_blad_501.py ...............................
85 passed, 2 skipped
```

Status: STOPP - 9 tester fallerar, inga nya skip tillagda (enligt spec). Omojligt att naa "Krav 0 failed" utan att andra filer utanfor tillatna.

## AMI - bilder, avslut

Bilder genererade via `scripts/bilder_567b.py` (samma kodvag som 567). Vardena identiska med 567:

```
sammanfattning.json:
  lahall_sadeltak_utan_genomforing : topp=4.32 over_nock=-0.60 over_tb=1.20 fall=2 krav_tb=1.20 uppfyllt=True
  utan_genomforing_centrum         : topp=5.36 over_nock=0.44  over_tb=1.30 fall=1 krav_tb=1.30 uppfyllt=True
  med_amatt_mot_nock               : topp=5.81 over_nock=0.89  over_tb=1.00 fall=1 krav_tb=1.00 uppfyllt=True a_matt=1.5
  med_amatt_bort_fran_nock         : topp=4.51 over_nock=-0.41 over_tb=1.20 fall=2 krav_tb=1.20 uppfyllt=True a_matt=1.5
```

Bilder sparade till `output/korningar/567b/bilder/`:
- `lahall_sadeltak_utan_genomforing_F-01.png`, `_F-02.png`
- `lahall_utan_genomforing_cmit_F-01.png`, `_F-02.png`
- `lahall_med_amatt_mot_nock_F-01.png`, `_F-02.png`
- `lahall_med_amatt_bort_fran_nock_F-01.png`, `_F-02.png`
- `sammanfattning.json`

Commit och push EJ KORD (AMH STOPP): uncommitted andringar kvar i working tree, lokal HEAD = origin/main = 95f151c (567).

## Forslag

De 9 fallerande testerna testar beteenden som 567b avsiktligt tar bort. De ligger i filer utanfor allowlisten i spec:en och hooken blockerar aendring av asserts dar. For att slutfora 567b och passera "Krav 0 failed":

- Session 567c kan laggas till med utokad allowlist som inkluderar `tests/test_fasad_takbelaggning_326.py`, `tests/test_fasad_takbel_placering_330.py`, `tests/test_fasadritning_y4.py`, `tests/test_skorstenshojd_544.py`, `tests/test_a_matt_562.py`, `tests/test_genomforing_410.py`. Nar dessa kan redigeras raderas de 9 testfunktionerna (eller omformuleras utan override-asserts).
- Alternativt: lagg rad `Tillatna testandringar:` i 567b-prompten med alla sex filer och kor om.

Varje fallerande test redovisas i AMH med rotorsak sa att de kan uppdateras rakt av.

HEAD lokalt (main): 95f151c Skorstenshojd: bara NVI 3000, gamla regeln borttagen (567)
origin/main: 95f151c (ingen push)
VPS ej kontrollerad.

SAMLAT: STOPP
