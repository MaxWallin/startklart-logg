# 614a — Kartlaggning NVI 3000-texter

Grep: `grep -rn -i -E 'nvi ?3000|branschstandard|bbr 5:4|1 m över nock|over nock'`

Spec OK: 1599 bytes.

docs/regler (ej detaljerat enligt spec): 5 traffar i 2 filer.

## AUJ — Sok

Status: OK

```
Spec-storlek: 1599 bytes (exakt).
Sokord: nvi ?3000 | branschstandard | bbr 5:4 | 1 m over nock | over nock
Inga traffar for 'bbr 5:4' eller '1 m över nock'/'over nock' i scope.
Antal traffar docs/regler (ej listade): 5 i 2 filer.
```

| Fil:rad | Typ | Ordagrann rad (kortad) |
|---|---|---|
| startklart/routes/eldstad.py:1167 | K | `upload_warnings.append('Under kravet enligt branschstandard (minst %s m \u00f6ver takt\u00e4ckningen).' % ...)` |
| startklart/routes/eldstad.py:1181 | K | `'Ritningen f\u00f6ljer branschstandarden NVI 3000 och h\u00e4r n\u00e5r skorstenen inte upp till nock. Kommunen kan beg\u00e4ra komplettering.'` |
| startklart/routes/eldstad.py:1474 | K | `'Ritningen f\u00f6ljer branschstandarden NVI 3000 och h\u00e4r n\u00e5r skorstenen inte upp till nock. Kommunen kan beg\u00e4ra komplettering.'` (kundguide-not) |
| startklart/generators/kundguide.py:283 | K | `'Sotaren kontrollerar vid besiktningen att den befintliga skorstenen uppfyller h\u00f6jdkravet enligt branschstandard.'` |
| startklart/generators/fasadritning.py:128 | R | `from startklart.rules import nvi3000 as _nvi` |
| startklart/generators/fasadritning.py:456 | R | `from startklart.rules import nvi3000 as _nvi` |
| startklart/generators/fasadritning.py:1305 | K | `bas = ('Krav enligt NVI 3000 (fall %d): minst %s m \u00f6ver takt\u00e4ckningen' % (info['fall'], hojd))` |
| startklart/generators/fasadritning.py:1325 | R | `from startklart.rules import nvi3000 as _nvi` |
| startklart/generators/fasadritning.py:1338 | K | `' m. Till\u00e5tet enligt branschstandard (' + namn + ', fall ' + str(info['fall']) + '): ...'` (Not 1 ritning) |
| startklart/generators/fasadritning.py:1354 | K | `'Befintlig skorsten: h\u00f6jden ej uppm\u00e4tt \u2014 ritad enligt kravet i NVI 3000.'` |
| startklart/generators/fasadritning.py:1357 | K | `bas = ('Krav enligt NVI 3000 (fall %d): minst %s m \u00f6ver takt\u00e4ckningen' ...)` (befintlig-radtext) |
| startklart/generators/fasadritning.py:1363 | K | `rader.append('Uppfyller inte kravet i NVI 3000.')` |
| startklart/generators/fasadritning.py:2131 | R | `from startklart.rules import nvi3000 as _nvi_mod` |
| startklart/rules/nvi3000.py:8 | R | `_REGEL_ID = 'skorstenshojd_nvi3000'` |
| startklart/rules/nvi3000.py:158 | R | docstring `'''Enda stallet som raknar skorstens-toppen fran NVI 3000.'''` |
| static/img/skorstenshojd_branschstandard.svg:1 | R | filnamn (SVG-bild som visas i UI-detaljer) |
| static/js/eldstad.js:2788 | K | `w.textContent = 'Under kravet enligt branschstandard (minst ' + hT + ' m \u00f6ver takt\u00e4ckningen).'` |
| static/js/eldstad.js:2960 | K | `beKrav.textContent = 'Krav enligt branschstandard: minst ' + h + ' m \u00f6ver takt\u00e4ckningen (fall ' + _eldFasadNvi.fall + ').'` |
| static/js/eldstad.js:2973 | K | `beWarn.textContent = 'Skorstenen uppfyller inte branschstandard (minst ' + hT + ...)` |
| static/js/eldstad.js:3022 | K | `skRad.textContent = 'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt branschstandard: ' + hT + ' m \u00f6ver takt\u00e4ckningen (fall ' + _eldFasadNvi.fall + ').'` |
| static/js/eldstad.js:4572 | K | `l.textContent = 'Visa detaljer f\u00f6r branschstandard'` |
| static/js/eldstad.js:4575 | K | `l.textContent = 'D\u00f6lj detaljer f\u00f6r branschstandard'` |
| static/js/eldstad.js:4578 | R | `fetch('/api/regler/skorstenshojd_nvi3000')` |
| static/index.html:898 | K | `>Visa detaljer för branschstandard</a>` |
| static/index.html:902 | K | `alt='Skorstenens höjd över tak enligt branschstandard (NVI 3000)'` + SVG-sokvag |
| data/regler/kontrollplan_eldstad.json:91 | K | `"kontrollen_avser": "Skorstenens höjd över tak kontrollerad på plats mot NVI 3000"` |
| data/regler/kontrollplan_eldstad.json:94 | K | `"kontroll_mot": "NVI 3000 och fasadritning"` |
| data/regler/skorstenshojd_nvi3000.json:2 | R | `"id": "skorstenshojd_nvi3000"` |
| data/regler/skorstenshojd_nvi3000.json:5 | R | `"dokument": "docs/regler/skorstenshojd_nvi3000.md"` |
| data/regler/skorstenshojd_nvi3000.json:6 | R | regelcitat `"NVI Skorstenssystem — NVI 3000-dokumentet, avsnitt Skorstenshöjd över tak..."` |
| data/regler/skorstenshojd_nvi3000.json:7 | R | `"utgivare": "NVI Industrier AB (NVI 3000)"` (visas som 'Kravet kommer fr\u00e5n ...' i UI via static/js/eldstad.js:4584) |
| data/regler/skorstenshojd_nvi3000.json:9 | R | `"dokument": "docs/regler/skorstenshojd_nvi3000.md"` |
| data/regler/skorstenshojd_nvi3000.json:10 | R | `"foton": ["docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg"]` |
| data/regler/skorstenshojd_nvi3000.json:14 | R | `"kontrollerad_av": "NVI 3000-dokumentet via Åkersberga Vedspisar, 2026-11-05"` |
| data/regler/_sparrar/kanda_forekomster.json:85 | S | monster NVI, fil fasadritning.py rad 646 (`'krav enligt nvi 3000 (fall %d) ...'`) |
| data/regler/_sparrar/kanda_forekomster.json:91 | S | monster NVI, fil fasadritning.py rad 662 (`'ritad enligt kravet i nvi 3000.'`) |
| data/regler/_sparrar/kanda_forekomster.json:97 | S | monster NVI, fil fasadritning.py rad 665 (`'krav enligt nvi 3000 (fall %d) ...'`) |
| data/regler/_sparrar/kanda_forekomster.json:103 | S | monster NVI, fil fasadritning.py rad 671 (`'uppfyller inte kravet i nvi 3000.'`) |
| data/regler/_sparrar/kanda_forekomster.json:112 | S | monster NVI, fil rules/nvi3000.py rad 120 (`'''enda stallet... fran nvi 3000.'''`) |
| data/regler/_sparrar/kanda_forekomster.json:181 | S | monster NVI, fil routes/eldstad.py rad 1181 (`'ritningen f\u00f6ljer branschstandarden nvi 3000 och '`) |
| data/regler/_sparrar/kanda_forekomster.json:187 | S | monster NVI, fil routes/eldstad.py rad 1474 (`'ritningen f\u00f6ljer branschstandarden nvi 3000 och '`) |
| data/regler/_sparrar/kanda_forekomster.json:505 | S | monster NVI, fil static/index.html rad 881 (SVG-ref med 'branschstandard (nvi 3000)') |
| tests/test_kommunprofil_2380_595.py:223-224 | T | assert text `'Ritningen f\u00f6ljer branschstandarden NVI 3000 och h\u00e4r n\u00e5r skorstenen inte upp till nock.'` |
| tests/test_kolumnbredd_455.py:4 | T | docstring: tryck-text under branschstandardritningen i index.html |
| tests/test_kolumnbredd_455.py:165 | T | `innehall.find('skorstenshojd_branschstandard.svg')` (filnamn — andras ej) |
| tests/test_skorstenshojd_544.py:67 | T | `assert 'Uppfyller inte kravet i NVI 3000' not in text` |
| tests/test_befintlig_skorsten_424.py:86 | T | `assert 'Uppfyller inte kravet i NVI 3000.' in text` |
| tests/test_befintlig_skorsten_424.py:150 | T | `assert 'Skorstenens h\u00f6jd \u00f6ver tak kontrollerad p\u00e5 plats mot NVI 3000' in text` |
| tests/test_befintlig_skorsten_424.py:172 | T | `assert 'kontrollerad p\u00e5 plats mot NVI 3000' not in text2` |
| tests/test_befintlig_skorsten_424.py:189 | T | `assert 'branschstandard' in text` |
| tests/test_befintlig_skorsten_424.py:226 | T | `assert 'Skorstenen uppfyller inte branschstandard' in norm` |
| tests/test_befintlig_skorsten_424.py:369 | T | `assert 'uppfyller inte branschstandard' in varning, varning` |
| tests/test_not_layout_496b.py:197,200 | T | funk `_nvi3000_inte_delad` + `test_fall2_nvi3000_inte_delad_over_radbryt` kraver 'NVI 3000' samlat pa en rad |
| tests/test_visa_skorsten_472.py:248 | T | `assert 'Krav enligt branschstandard: minst ' in js` |
| tests/test_steg4_rader_414.py:291 | T | `nyckelfraser = ('NVI 3000', 'A-punkt', ...)` |
| tests/test_fasadlayout_449.py:62,92 | T | `'NVI 3000' in s['txt']` / `'NVI 3000' in t` (ritningsrader) |
| tests/test_fasad_nvi3000_408.py:71 | T | `assert 'Krav enligt NVI 3000' in text` |
| tests/test_fasad_nvi3000_408.py:161 | T | `assert 'branschstandard' in s` |
| tests/test_fasad_nvi3000_408.py:166 | T | `assert 'Under kravet enligt branschstandard' in s` |
| tests/test_fasadvarning_varfor_589.py:32,42,52,61 | T | asserts `'... (NVI 3000 fall 1).'` / `'... (NVI 3000 fall 2).'` / `'... (NVI 3000 fall 3).'` i motiveringstext |
| tests/test_fasadvarning_varfor_589.py:84 | T | `assert 'NVI 3000' in m['motivering']` |
| tests/test_fasadvarning_varfor_589.py:122,152 | T | `'(NVI 3000 fall 2)'` i JS-rad och assert |
| tests/test_rattning_425.py:73-74 | T | `assert 'kontrollerad p\u00e5 plats mot NVI 3000' in sammanslaget_full` |
| tests/test_rattning_425.py:247 | T | `assert 'Krav enligt branschstandard' in krav` |
| tests/test_rattning_425.py:280 | T | `assert 'uppfyller inte branschstandard' in varning` |
| tests/test_not_under_nock_496.py:68 | T | assert text `'branschstandard (NVI 3000, fall 2): avst\u00e5nd ...'` |
| tests/test_not_under_nock_496.py:86 | T | assert text `'branschstandard (NVI 3000, fall 3): avst\u00e5nd ...'` |
| tests/test_regelgaranti_434.py:116,135,136 | T/R | `regelregister.las('skorstenshojd_nvi3000')` + assert `kontrollerad_av == 'NVI 3000-dokumentet via Åkersberga Vedspisar, 2026-11-05'` |
| tests/test_skorstenshojd_svg_453.py:3,12,22,24,29,34,46,51,73 | T | filnamn `skorstenshojd_branschstandard.svg` + git ls-files + alt-text (filnamn andras ej) |
| tests/data/kontrollplan_eldstad_befintlig_fore.txt:55,59 | T | fixture-rader `NVI 3000` / `NVI 3000 och fasadritning` (speglar data/regler/kontrollplan_eldstad.json) |

Ovriga tester som enbart namner `NVI 3000` som **produktmodell** (skorsten-sortiment, DoP, namn-migrering, kandidat/satt, diameter, yttermatt) beror inte av formulering A och redovisas ej som K/T:
`tests/test_matpunkt_546.py`, `tests/test_skorstenslista_ofiltrerad_512.py`, `tests/test_amne_548.py`, `tests/test_nvi_kandidat_507.py`, `tests/test_skorsten_bara_nvi_567.py`, `tests/test_skorstenar_ofiltrerade_500.py`, `tests/test_nvi_namn_518.py`, `tests/test_satt_kandidat_490c.py`, `tests/test_yttermatt_529_skript.py`, `tests/test_mejl_kund_542.py`, `tests/test_skriv_dop_489.py`, `tests/test_nvi_diameter_490e.py`, `tests/test_skorsten_bredd_529.py`, `tests/test_genomforing_410.py`, `tests/test_skorsten_nock_475.py`, `tests/test_nvi3000_407.py` (regelmodulens matematik-tester — anropar krav()/avstand_till_nock_m()/kontroll(), inga kundtexter).

## AUK — Forslag

Status: OK

```
Formulering A: 'Skorstenen mynnar minst 1,0 m \u00f6ver takt\u00e4ckningen
(BFS 2024:7 4 kap. 16 \u00a7). H\u00f6jden \u00f6ver nock f\u00f6ljer
tillverkarnas anvisningar (bl.a. Premodul, NVI).'
Fallreferens: '(fall N enligt tillverkarnas anvisningar)' ersatter '(NVI 3000 fall N)'.
```

Forslag per (K):

| Fil:rad | Ny text (formulering A) |
|---|---|
| startklart/routes/eldstad.py:1167 | `'Under kravet enligt BFS 2024:7 4 kap. 16 \u00a7 (minst %s m \u00f6ver takt\u00e4ckningen enligt tillverkarens anvisningar).'` |
| startklart/routes/eldstad.py:1181 | `'Ritningen f\u00f6ljer tillverkarens anvisningar (BFS 2024:7 4 kap. 16 \u00a7) och h\u00e4r n\u00e5r skorstenen inte upp till nock. Kommunen kan beg\u00e4ra komplettering.'` |
| startklart/routes/eldstad.py:1474 | lika som 1181 |
| startklart/generators/kundguide.py:283 | `'Sotaren kontrollerar vid besiktningen att den befintliga skorstenen uppfyller h\u00f6jdkravet (BFS 2024:7 4 kap. 16 \u00a7 och tillverkarens anvisningar).'` |
| startklart/generators/fasadritning.py:1305 | `bas = ('Krav: minst %s m \u00f6ver takt\u00e4ckningen (BFS 2024:7 4 kap. 16 \u00a7, fall %d enligt tillverkarens anvisningar)' % (hojd, info['fall']))` — ordning fall/hojd justeras i patchen |
| startklart/generators/fasadritning.py:1338 (Not 1) | `' m. Till\u00e5tet enligt tillverkarens anvisningar (' + namn + ', fall ' + str(info['fall']) + '): ...'` |
| startklart/generators/fasadritning.py:1354 | `'Befintlig skorsten: h\u00f6jden ej uppm\u00e4tt \u2014 ritad enligt kravet (BFS 2024:7 4 kap. 16 \u00a7).'` |
| startklart/generators/fasadritning.py:1357 | lika som 1305 |
| startklart/generators/fasadritning.py:1363 | `rader.append('Uppfyller inte kravet (BFS 2024:7 4 kap. 16 \u00a7).')` |
| static/js/eldstad.js:2788 | `'Under kravet (BFS 2024:7 4 kap. 16 \u00a7): minst ' + hT + ' m \u00f6ver takt\u00e4ckningen enligt tillverkarens anvisningar.'` |
| static/js/eldstad.js:2960 | `'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst ' + h + ' m \u00f6ver takt\u00e4ckningen (fall ' + _eldFasadNvi.fall + ' enligt tillverkarens anvisningar).'` |
| static/js/eldstad.js:2973 | `'Skorstenen uppfyller inte kravet (BFS 2024:7 4 kap. 16 \u00a7, minst ' + hT + ' m \u00f6ver takt\u00e4ckningen). Fr\u00e5ga kommunen...'` |
| static/js/eldstad.js:3022 | `'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt BFS 2024:7 4 kap. 16 \u00a7: ' + hT + ' m \u00f6ver takt\u00e4ckningen (fall ' + _eldFasadNvi.fall + ' enligt tillverkarens anvisningar).'` |
| static/js/eldstad.js:4572 | `'Visa detaljer om skorstenens h\u00f6jd'` |
| static/js/eldstad.js:4575 | `'D\u00f6lj detaljer om skorstenens h\u00f6jd'` |
| static/index.html:898 | `>Visa detaljer om skorstenens höjd</a>` |
| static/index.html:902 | alt=`'Skorstenens höjd över tak (BFS 2024:7 4 kap. 16 §, tillverkarnas anvisningar)'` — SVG-sokvagen behalls (filnamnet R). |
| data/regler/kontrollplan_eldstad.json:91 | `"Skorstenens höjd över tak kontrollerad på plats mot BFS 2024:7 4 kap. 16 § och tillverkarens anvisningar"` (regelandring — kraver 'Regeländring godkänd: kontrollplan_eldstad' per CLAUDE.md regelgaranti 434). |
| data/regler/kontrollplan_eldstad.json:94 | `"BFS 2024:7 4 kap. 16 § och tillverkarens anvisningar (fasadritning)"` (regelandring, se ovan). |

Forslag per (T) — assertions som maste andras:

| Testfil:rad | Ny assert |
|---|---|
| tests/test_kommunprofil_2380_595.py:223-224 | strang `'tillverkarens anvisningar (BFS 2024:7 4 kap. 16 §)'` i stallet for `'branschstandarden NVI 3000'` |
| tests/test_skorstenshojd_544.py:67 | `assert 'Uppfyller inte kravet (BFS 2024:7' not in text` |
| tests/test_befintlig_skorsten_424.py:86 | `assert 'Uppfyller inte kravet (BFS 2024:7 4 kap. 16 \u00a7).' in text` |
| tests/test_befintlig_skorsten_424.py:150 | `'kontrollerad p\u00e5 plats mot BFS 2024:7 4 kap. 16 \u00a7 och tillverkarens anvisningar'` |
| tests/test_befintlig_skorsten_424.py:172 | spegla:150-text (not in) |
| tests/test_befintlig_skorsten_424.py:189 | byt `'branschstandard'` -> `'BFS 2024:7'` |
| tests/test_befintlig_skorsten_424.py:226 | `'uppfyller inte kravet (BFS 2024:7'` |
| tests/test_befintlig_skorsten_424.py:369 | `'uppfyller inte kravet (BFS 2024:7'` |
| tests/test_not_layout_496b.py:193,197,200 | byt flagga `'NVI 3000 delad'`-check till `'tillverkarens anvisningar'` eller `'fall N'` (holistiskt — radbryt-regeln ska folja ny strang) |
| tests/test_visa_skorsten_472.py:248 | `'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst '` |
| tests/test_steg4_rader_414.py:291 | `nyckelfraser = ('tillverkarens anvisningar', 'A-punkt', ...)` eller `('BFS 2024:7', ...)` |
| tests/test_fasadlayout_449.py:62,92 | heuristiken `'NVI 3000' in txt` ersatts med `'tillverkarens anvisningar' in txt` eller `'BFS 2024:7' in txt` |
| tests/test_fasad_nvi3000_408.py:71 | `'Krav: minst '` eller `'BFS 2024:7'` |
| tests/test_fasad_nvi3000_408.py:161 | `'BFS 2024:7'` eller `'tillverkarens anvisningar'` |
| tests/test_fasad_nvi3000_408.py:166 | `'Under kravet (BFS 2024:7'` |
| tests/test_fasadvarning_varfor_589.py:32,42,52,61 | parentesen `'(NVI 3000 fall N).'` ersatts med `'(fall N enligt tillverkarens anvisningar).'` |
| tests/test_fasadvarning_varfor_589.py:84 | `'tillverkarens anvisningar' in m['motivering']` (eller behall 'fall ') |
| tests/test_fasadvarning_varfor_589.py:122,152 | `'(fall 2 enligt tillverkarens anvisningar)'` |
| tests/test_rattning_425.py:73-74 | se test_befintlig_skorsten_424.py:150 |
| tests/test_rattning_425.py:247 | `'Krav (BFS 2024:7'` |
| tests/test_rattning_425.py:280 | `'uppfyller inte kravet (BFS 2024:7'` |
| tests/test_not_under_nock_496.py:68,86 | `'tillverkarens anvisningar (fall N): ...'` i stallet for `'branschstandard (NVI 3000, fall N): ...'` |
| tests/data/kontrollplan_eldstad_befintlig_fore.txt:55,59 | uppdatera fixture-rader till `BFS 2024:7 4 kap. 16 § ...` (speglar regelandring i kontrollplan_eldstad.json) |

Ej andras (identifier/filnamn/regel-id):
- `startklart/rules/nvi3000.py` (filnamn, _REGEL_ID, docstring — rorelsen 'tillverkarens anvisningar' andrar inte var berakningen bor; `kortnamn()` fortsatter returnera 'NVI 3000' sa att fasadritningens Not 1 kan ange "NVI, fall X" dar tillverkaren faktiskt ar NVI. Om kortnamn() ska vidgas tas det i 614-prompten.).
- `data/regler/skorstenshojd_nvi3000.json` (regel-id/kalla/dokument-stig — regelforekomsten galler fortsatt).
- `static/img/skorstenshojd_branschstandard.svg` (filnamn).
- `/api/regler/skorstenshojd_nvi3000` (endpoint).
- `tests/test_regelgaranti_434.py:116,135,136`, `tests/test_skorstenshojd_svg_453.py:*`, `tests/test_kolumnbredd_455.py:165` — asserts pa regel-id/filnamn.

Forslag per (S) — kanda_forekomster.json:

| Rad | Atgard |
|---|---|
| 85, 97 | citat_norm uppdateras till ny `'krav: minst %s m ...'`-strang |
| 91 | tas bort (ny formulering utan 'nvi 3000') ELLER citat_norm bytes till `'ritad enligt kravet (bfs 2024:7...)'` |
| 103 | citat_norm bytes till `'uppfyller inte kravet (bfs 2024:7 4 kap. 16 §).'` |
| 112 | behalls (docstring i `rules/nvi3000.py`) |
| 181, 187 | citat_norm bytes till `'ritningen f\u00f6ljer tillverkarens anvisningar (bfs 2024:7 4 kap. 16 §) och '` |
| 505 | citat_norm bytes till ny alt-text (BFS 2024:7 + tillverkarnas anvisningar) |

Nya `S`-poster behovs inte om mallen 'NVI' inte langre aterkommer i de K-radiga filerna (kvar bara i R-rader: rules/nvi3000.py docstring). Om nya kundtext-strangar namner 'NVI' kravs tillagg i `_sparrar/kanda_forekomster.json` per regelgaranti 434 i CLAUDE.md.

Regelandring i `data/regler/kontrollplan_eldstad.json` kraver forhandsgodkannande per CLAUDE.md (Regelgaranti 434): `'Regeländring godkänd: kontrollplan_eldstad'`.

Testfiler: tests/test_kommunprofil_2380_595.py, tests/test_skorstenshojd_544.py, tests/test_befintlig_skorsten_424.py, tests/test_not_layout_496b.py, tests/test_visa_skorsten_472.py, tests/test_steg4_rader_414.py, tests/test_fasadlayout_449.py, tests/test_fasad_nvi3000_408.py, tests/test_fasadvarning_varfor_589.py, tests/test_rattning_425.py, tests/test_not_under_nock_496.py, tests/data/kontrollplan_eldstad_befintlig_fore.txt

## AUL — Avslut

Status: OK

HEAD main:
```
73a722d Merge dag/606 (606, 607 Jotul)
```

git branch --show-current:
```
main
```

git status:
```
(rapporten + filer under output/korningar/614/ ar nya; inga andringar i startklart/, static/, tests/, scripts/, data/ eller config/)
```

VPS ej kontrollerad.

SAMLAT: OK

## Forslag

- Behall `kortnamn()` i `startklart/rules/nvi3000.py` sa att fasadritningen kan skriva 'NVI, fall 2' i Not 1 nar skorstenen de facto ar en NVI-produkt; en kommande vidgning bor lasa produktens tillverkare (Premodul/NVI/Schiedel) och visa det, inte hardkoda NVI.
- Nar regelandringen i `data/regler/kontrollplan_eldstad.json` ska godkannas: bifoga BFS 2024:7-citat i `kalla` eller skapa `data/regler/bfs_2024_7_skorstenshojd.json` sa att `skorstenshojd_nvi3000.json` kan hanvisa till den primart och NVI-dokumentet blir sekundar kalla.
- `/api/regler/skorstenshojd_nvi3000` levererar fortsatt utgivaren 'NVI Industrier AB (NVI 3000)' till UI-detalj-rutan (eldstad.js:4584). Om Max vill att detaljrutan ska leda med 'BFS 2024:7 4 kap. 16 §' kraver det en kompletterande regel-post i `data/regler/`, inte bara en textpatch.
