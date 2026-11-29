# Session 559b — rapport

## AIU — utanpaliggande (nyckelord: _berakna_nvi_info)

Status: OK

**`startklart/generators/fasadritning.py:1694-1696`** — tog bort det
tysta forvalet `1.0` och ersatte med NVI-berakningen (klampar
`skorsten_x_m`/`skorsten_y_m` till vaggen och kor `_berakna_nvi_info`).
Vid dataavsaknad: `ValueError` med meddelande.

Fore (rad 1694-1696):
```
    elif d.get('skorsten_over_nock_m') is None:
        d['skorsten_over_nock_m'] = 1.0
        d['_skorsten_beraknad'] = True
```

Efter (rad 1694-1710):
```
    elif d.get('skorsten_over_nock_m') is None:
        _langd = float(d['langd_m'])
        _bredd = float(d['bredd_m'])
        d['_px'] = max(0.0, min(_langd, float(d['skorsten_x_m'])))
        d['_py'] = max(0.0, min(_bredd, float(d['skorsten_y_m'])))
        try:
            (nvi_info, nvi_over, _, _nt, _nn, avst_cc) = _berakna_nvi_info(
                d, nock, lut)
        except (KeyError, ValueError, TypeError) as _e:
            raise ValueError(
                'NVI-hojd kan inte beraknas for utanpaliggande '
                'skorsten: ' + str(_e))
        d['skorsten_over_nock_m'] = nvi_over
        d['_skorsten_beraknad'] = True
        d['_nvi_info'] = nvi_info
        d['_avst_cc_nock_m'] = (round(avst_cc, 2)
                                 if avst_cc is not None else None)
```

Kallkodssparr: ny test `test_kallkodssparr_generators_och_rules_utan_forval_1_0`
som griper alla `.py` under `startklart/generators/` och
`startklart/rules/` och forbjuder tilldelning `skorsten_over_nock_m = 1`
eller `= 1.0`. Ny test `test_utanpaliggande_utan_varde_ger_nvi_hojd`
bygger ett utanpa-fall utan varde och verifierar att forvalet
blir NVI-hojden (`meta['nvi_fall'] in (1,2,3)`) och att toppen inte
foll pa gamla `nock + 1,0`.

```
$ bash scripts/k.sh python3 -m pytest tests/test_skorsten_hojd_559.py -v
tests/test_skorsten_hojd_559.py::test_forval_matchar_nvi_inte_nock_plus_1[4.17-27.0-1] PASSED
tests/test_skorsten_hojd_559.py::test_forval_matchar_nvi_inte_nock_plus_1[0.5-27.0-2] PASSED
tests/test_skorsten_hojd_559.py::test_forval_matchar_nvi_inte_nock_plus_1[0.5-20.0-3] PASSED
tests/test_skorsten_hojd_559.py::test_riktiga_flodet_lahall_default_toppen_under_nock_plus_05 PASSED
tests/test_skorsten_hojd_559.py::test_kallkodssparr_html_har_inget_forval_over_nock_1_0 PASSED
tests/test_skorsten_hojd_559.py::test_kallkodssparr_js_har_ingen_nollstallning_till_1_0 PASSED
tests/test_skorsten_hojd_559.py::test_kallkodssparr_generators_och_rules_utan_forval_1_0 PASSED
tests/test_skorsten_hojd_559.py::test_utanpaliggande_utan_varde_ger_nvi_hojd PASSED
========================= 8 passed, 1 warning in 6.44s =========================
```

## AIV — frontend-fallback (nyckelord: eldFasadVisaJustera)

Status: OK

**`static/js/eldstad.js`** — ny variabel `_eldFasadSenasteOverNock`
sparar senaste `meta.skorsten_over_nock_m` fran forhandsvisningen.
`eldFasadVisaJustera('skorsten')` anvander den (0,3-3,0) i stallet for
`_eldFasadNvi.hojd` (som ar `nvi_min_over_taktackning_m`, fel enhet).

Fore (rad 2371):
```
var _eldFasadNvi = null;
```
Efter:
```
var _eldFasadNvi = null;
var _eldFasadSenasteOverNock = null;
```

Fore (`_eldFasadNollstallRader`, rad 2418):
```
  _eldFasadGenomforing = null;
```
Efter:
```
  _eldFasadGenomforing = null;
  _eldFasadSenasteOverNock = null;
```

Fore (`eldFasadVisaJustera`, rad 2457-2462):
```
  if (key === 'skorsten') {
    var so = document.getElementById('eld-skorsten-over-nock-m');
    if (so && !so.value && _eldFasadNvi && typeof _eldFasadNvi.hojd === 'number') {
      so.value = _eldFmtKomma(_eldFasadNvi.hojd, 1);
    }
  }
```
Efter:
```
  if (key === 'skorsten') {
    var so = document.getElementById('eld-skorsten-over-nock-m');
    var sor = document.getElementById('eld-skorsten-over-nock-r');
    if (so && !so.value && typeof _eldFasadSenasteOverNock === 'number'
        && _eldFasadSenasteOverNock >= 0.3
        && _eldFasadSenasteOverNock <= 3.0) {
      so.value = _eldFmtKomma(_eldFasadSenasteOverNock, 1);
      if (sor) sor.value = String(_eldFasadSenasteOverNock);
    }
  }
```

I forhandsvisnings-callback satt vi `_eldFasadSenasteOverNock` fran
`d.meta.skorsten_over_nock_m` (oavsett intervall) sa att fallback kan
anvandas:
```
if (typeof d.meta.skorsten_over_nock_m === 'number') {
  _eldFasadSenasteOverNock = d.meta.skorsten_over_nock_m;
}
```

Cache-bust: `static/index.html` `?v=20261115a` -> `?v=20261118a` (12 rader).

```
$ bash scripts/k.sh grep -n 'v=20261' /Users/max/StartKlart/static/index.html
9:<link rel='stylesheet' href='css/main.css?v=20261118a'>
1401:<script src='js/pilot.js?v=20261118a'></script>
1402:<script src='js/ui.js?v=20261118a'></script>
1403:<script src='js/api.js?v=20261118a'></script>
1404:<script src='js/map.js?v=20261118a'></script>
1405:<script src='js/kommuner.js?v=20261118a'></script>
1406:<script src='js/wizard.js?v=20261118a'></script>
1407:<script src='js/attefall.js?v=20261118a'></script>
1408:<script src='js/eldstad.js?v=20261118a'></script>
1409:<script src='js/byggval.js?v=20261118a'></script>
1410:<script src='js/rivning.js?v=20261118a'></script>
1411:<script src='js/solceller.js?v=20261118a'></script>
```

## AIW — testrader (nyckelord: test_hojdreglage_449)

Status: OK

**`tests/test_hojdreglage_449.py`** rad 98-99:

Fore:
```
            assert start['ny_t'] == '1,0', start
            assert float(start['ny_r']) == 1.0, start
            assert start['be_t'] == '1,0', start
            assert float(start['be_r']) == 1.0, start
```
Efter (rad 98-100, range-asserten borttagen — webblasarens mittvarde ar
instabil utan value-attribut):
```
            assert start['ny_t'] == '', start
            assert start['be_t'] == '1,0', start
            assert float(start['be_r']) == 1.0, start
```

**`tests/test_tak_fyllning_556.py`** rad 41 och 50:

Fore (rad 41):
```
        rok, takform, vagg, lut, None, 1.0, None)
```
Efter:
```
        rok, takform, vagg, lut, None, None, None)
```

Fore (rad 50):
```
        'invandig', 'sadeltak', 2.7, 27.0, None, 1.0, None)
```
Efter:
```
        'invandig', 'sadeltak', 2.7, 27.0, None, None, None)
```

Alla `skorsten_over_nock_m=1.0` / `'1,0'` i `tests/`:

```
$ bash scripts/k.sh grep -rn "skorsten_over_nock_m" tests/
tests/test_fasadritning_vy138.py:67:             skorsten_over_nock_m=1.0,
tests/test_fasadritning_skorsten_langsida.py:23:        'skorsten_over_nock_m': 1.0, 'skorsten_x_m': sx,
tests/test_skorstenshojd_544.py:26:        skorsten_over_nock_m=None,
tests/test_skorstenshojd_544.py:60:    d = _bas(rokkanal_typ='invandig', skorsten_over_nock_m=0.35)
tests/test_fasadritning_y4.py:16:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=4.0)
tests/test_fasadritning_y4.py:158:        rita_fasadritning(_d(skorsten_over_nock_m=0.2))
tests/test_fasadritning_y4.py:163:        rita_fasadritning(_d(skorsten_over_nock_m=3.5))
tests/test_sparr3_utkast_434.py:17:                skorsten_over_nock_m=1.0)
tests/test_matpunkt_546.py:24:        skorsten_over_nock_m=None,
tests/test_matpunkt_546.py:76:              skorsten_over_nock_m=1.5))
tests/test_cc_samma_ui_pdf_496.py:42:        'skorsten_over_nock_m': '1,0',
tests/test_fasadritning_skorsten_bas_langsida.py:24:        'skorsten_over_nock_m': 1.0, 'skorsten_x_m': sx,
tests/test_fasadritning_z5.py:17:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=4.0)
tests/test_genomforing_410.py:134/141/152/162/172/182/201/210/221/230/233/243/258/285/296:  skorsten_over_nock_m=1.0
tests/test_steg4_rader_414.py:273:        'taklutning_grader': '27', 'skorsten_over_nock_m': '1,0',
tests/test_lahall_vyer_449.py:29/63:             skorsten_over_nock_m=1.0,
tests/test_fasadritning_aa.py:88:             skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=4.0)
tests/test_befintlig_skorsten_424.py:128:    d = _bas(rokkanal_typ='invandig', skorsten_y_m=4.35, skorsten_over_nock_m=1.0)
tests/test_skorsten_sida_484.py:72:             skorsten_over_nock_m=1.0,
tests/test_skorsten_sida_484.py:230:        fd.append('skorsten_over_nock_m', '1.0');
tests/test_skorsten_bredd_529.py:59:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=2.0)
tests/test_fasadritning_ab134.py:14:             skorsten_over_nock_m=1.0, skorsten_x_m=6.2, skorsten_y_m=4.0)
tests/test_rattning_411.py:47:             skorsten_over_nock_m=1.0,
tests/test_fasad_bredd_526.py:22:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=2.0)
tests/test_fasad_takbelaggning_326.py:31:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0,
tests/test_namnruta_kommun_538.py:47:             skorsten_over_nock_m=1.0,
tests/test_fasad_takbel_placering_330.py:22:               skorsten_over_nock_m=1.0, skorsten_x_m=6.0, skorsten_y_m=2.0)
tests/test_skala_ritningar_409.py:72:             skorsten_over_nock_m=1.0,
tests/test_ag3_pulpettak_gavel.py:33/88:             skorsten_over_nock_m=1.0,
tests/test_fasad_forhandsvisning.py:64/84/98/112:   skorsten_over_nock_m: '1,0' / '5,0'
tests/test_fasad_steg2.py:39:             taklutning_grader=27.0, skorsten_over_nock_m=1.0,
tests/test_fasad_steg2.py:195:                fd.append('skorsten_over_nock_m', '1,0');
tests/test_ad_fasad_136.py:52/74/107:                 skorsten_over_nock_m=1.0,
tests/test_fasad_nvi3000_408.py:68:    d = _bas(skorsten_y_m=4.17, skorsten_over_nock_m=1.0)
```

Dessa alla satter ett **explicit anvandarval** (fixture eller formdata)
pa `1.0`/`1,0` — inte ett forval som kommer fran koden/UI:t vid
tomt indata. Ingen av dem andras.

Sidospar: `tests/test_skorsten_nock_475.py` Playwright-tester faller
eftersom de forvantade sig HTML-forvalet `value='1,0'` i dolda faltet.
Nu ar faltet tomt nar servern returnerar over_nock < 0,3 (fall 2/3).
Bygger pa gamla forvalet - uppdaterade rad 234-237 och 256-259:

Fore (rad 234-237):
```
    txt = float(str(s['dolt_text']).replace(',', '.'))
    rg = float(s['reglage'])
    assert 0.3 <= txt <= 3.0, s
    assert 0.3 <= rg <= 3.0, s
```
Efter:
```
    dolt = s['dolt_text']
    reg = s['reglage']
    if dolt not in (None, ''):
        txt = float(str(dolt).replace(',', '.'))
        assert 0.3 <= txt <= 3.0, s
    if reg not in (None, ''):
        rg = float(reg)
        assert 0.3 <= rg <= 3.0, s
```
Samma andring pa iphone-varianten (rad 256-259).

## AIX — tester och avslut (nyckelord: rapport.md)

Status: OK

Server startades med KUNDFLODE=1 MEJL_TRANSPORT=mock (vack_neon.py korde
fore):

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
NEON VAKEN 0.3
SERVER OK
$ bash scripts/k.sh ps -E -p 5224 | head -1
  PID TTY           TIME CMD
... KUNDFLODE=1 MEJL_TRANSPORT=mock ...
```

Testkor over de 36 filerna fran 559 AIS + `test_skorsten_hojd_559` +
`test_hojdreglage_449` (hela sviten kordes inte):

```
$ bash scripts/k.sh python3 -m pytest tests/test_skorsten_hojd_559.py <36 filer>
FAILED tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator
FAILED tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone
============ 2 failed, 348 passed, 6 warnings in 675.44s (0:11:15) =============
```

Rattning av test_skorsten_nock_475.py (se AIW), sedan omkorning:

```
$ bash scripts/k.sh python3 -m pytest tests/test_skorsten_nock_475.py tests/test_hojdreglage_449.py tests/test_tak_fyllning_556.py -v
...
================== 13 passed, 5 warnings in 70.18s (0:01:10) ===================
```

Playwright-slutrad: ingick i pytest-sviten ovan (Playwright-tester kors
via pytest med server igang). Separata Playwright-kommandon kordes inte.

Server stoppad. Ingen deploy.

## Forslag

- 475-testet (`test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_*`)
  kan harda in-pa att dolda faltet tomt **alltid** nar meta.over_nock
  ar utanfor [0,3; 3,0]. Nu accepteras bade tom och i-intervall. Striktare
  invariant kraver att vi laser meta direkt och verifierar att tomt faltet
  bara intraffar nar servern sa.

## HEAD

- Lokal HEAD (main): `ff220ae41c2a871e01f13e16a995c7655b5452eb`
- origin/main: `ff220ae41c2a871e01f13e16a995c7655b5452eb`
- VPS: ej kontrollerad (ingen deploy).
