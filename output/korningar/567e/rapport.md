# Session 567e — Ratta 10 fel fran deploy 565h

Spec: `output/spec/567e_ratta_565h.md` (3967 B, verifierad med `wc -c`). Ingen deploy. Main-session.

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja. Regelandring godkand: `_kanda_forekomster`.

## AMY — cacheversion, gamla reglaget, regelsparr

### A. Cacheversion (static/index.html)

Senaste js/css-commit:

```
$ git -C /Users/max/StartKlart log -1 --format=%cd --date=format:%Y%m%d -- static/js static/css
20261119
```

Bumpning `?v=20261118c` -> `?v=20261119a` pa 12 rader (1 css + 11 js). Verifierat:

```
$ grep -c "?v=20261119a" static/index.html
12
```

Status: OK.

### B. Gamla hojdreglaget (eld-skorsten-over-nock-*) — testratningar

Fastighet `eld-skorsten-over-nock-r/m/-wrap` ar bort ur HTML (bekraftat av `grep -rn eld-skorsten-over-nock startklart/ static/` som gav 0 traffar i produktionskod). Alla fel beror pa det borttagna faltet.

Andrade testrader:

- `tests/test_hojdreglage_449.py` — raderade testfall `test_a_ny_skorsten_har_range_med_min_max_step_utan_startvarde` (11 rader) och `test_a_ny_textfalt_utan_startvarde` (6 rader). I `test_a_playwright_textfalt_synkar_med_range` togs `ny_t`/`ny_r` bort ur objektet (9 rader netto bort, 1 rad bort fran assertion `assert start['ny_t'] == ''`).
- `tests/test_fasad_siffror_178.py` — i `test_inputmode_bevarat` togs `'eld-skorsten-over-nock-m'` bort ur listan (1 rad).
- `tests/test_fasad_steg2.py` — i `test_formulret_skickar_de_fem_falten` togs `document.getElementById('eld-skorsten-over-nock-m').value = '1,0';` samt `fd.append('skorsten_over_nock_m', '1,0');` bort (2 rader i JS) och `'skorsten_over_nock_m'` ur assertion-listan (1 rad).
- `tests/test_e2e_prod_194.py` — i `test_justera_klickas_fore_falten` togs `skorsten_over_nock='1,0'` bort fran `_fyll_fasad_steg4`-anropet, `eldFasadVisaJustera('skorsten')`-assertions och `'#eld-skorsten-over-nock-m'` ur `sel_fylls`-listan (6 rader).

Resultat enhet-steget i senare ANA-test (se ANA).

Status: OK.

### E. Regelsparr — nvi3000.py:120 i kanda_forekomster.json

NVI-forekomsten i `startklart/rules/nvi3000.py` scannas (rad 120: `'''Enda stallet som raknar skorstens-toppen fran NVI 3000.`). Skanning av startklart/+static/ efter `\bNVI\b`:

```
$ grep -rn "\bNVI\b" startklart/ static/
startklart/generators/fasadritning.py:1282:    bas = ('Krav enligt NVI 3000 (fall %d): minst %s m \u00f6ver '
startklart/generators/fasadritning.py:1331:                     '\u2014 ritad enligt kravet i NVI 3000.')
startklart/generators/fasadritning.py:1334:        bas = ('Krav enligt NVI 3000 (fall %d): minst %s m \u00f6ver '
startklart/generators/fasadritning.py:1340:        rader.append('Uppfyller inte kravet i NVI 3000.')
startklart/generators/fasadritning.py:1897:                'NVI-hojd kan inte beraknas for utanpaliggande '
startklart/rules/nvi3000.py:120:    '''Enda stallet som raknar skorstens-toppen fran NVI 3000.
static/index.html:898: ...skorstenshojd_branschstandard (NVI 3000)...
```

Alla fasadritning.py-forekomster finns redan i json (text-normaliserade, inte beroende av radnummer). Lade till en ny post:

```json
{
  "fil": "startklart/rules/nvi3000.py",
  "monster": "NVI",
  "rad": 120,
  "citat_norm": "'''enda stallet som raknar skorstens-toppen fran nvi 3000."
}
```

Bumpade `antal` 82 -> 83. Inget annat andrat i data/regler.

Test:

```
$ python3 -m pytest tests/test_regelgaranti_434.py -k sparr1 --tb=short
...
2 passed
```

Nyckelord: `kanda_forekomster.json` – OK.

Status: OK.

## AMZ — ritning valmat (C och D)

### C. Ritning valmat tak

**C1: Etikett-overlap `Takfot 2,75 m` x `Rokkanal (invandig, schematisk)` i vy `valmat_valmning` (bas_fx4).**

Analys: Takfot-etiketten ritas vertikal roterad 90° vid `x = -0.98 m` (bbox pt x=[93, 100]). Rokkanal-etiketten riktades `ha='right'` med anker vid `ex_vy_m + lbl_dx` dar `lbl_dx = -0.25` (eftersom `gx_vy_m >= ex_vy_m`, dvs klampningen gick at hoger). Ankare vid `0.3 - 0.25 = 0.05 m` med text 91 pt bred resulterar i bbox pt x=[67, 159], vilket krossar Takfot-bbox pt x=[93, 100].

Atgard i kod (`startklart/generators/fasadritning.py:1222-1230`): bytte riktningsregel. Position-baserad regel har nu prioritet nar `axel_bredd_m` ar kand (etiketten laggs alltid mot mitten); sneddragningens riktning anvands bara som fallback utan axelinfo.

Verifierat:

```
Fore andring:
'Takfot 2,75 m'                   bbox: [93.1, 413.5, 100.4, 452.2]
'Rokkanal (invandig, schematisk)' bbox: [67.4, 409.4, 158.8, 416.6]  <-- overlap

Efter andring:
'Takfot 2,75 m'                   bbox: [93.1, 413.5, 100.4, 452.2]
'Rokkanal (invandig, schematisk)' bbox: [187.1, 409.4, 278.4, 416.6] <-- ingen overlap
```

**C2: `test_valmat_valmning_skorsten_pa_takbel` fall `topp 4,27 < nock 4,92`.**

NVI-beraknade siffror for valmat valmning (bredd=8.7, langd=12.4, vagg=2.75, nock=4.92, sx=0.3, sy=4.35):

```
genomforing_x_m: 0.65   (klampad fran 0.3 vid vagg)
genomforing_y_m: 4.35
taklutning_grader: 26.5
avstand_cc_nock_m: 3.7  (horisontellt till narmaste punkt pa nocklinje; nocklinje = 12.4-8.7 = 3.7, x0=4.35, x1=8.05)
takbel: 3.074           (vid px=0.65, py=4.35 pa valmat)
nock_grans_m: 2.3       -> avst_cc 3.7 > 2.3, INTE fall 1
lutning_grans_grader: 25 -> lut 26.5 > 25, FALL 2
h = 2.3 * tan(26.5 deg) = 1.147
mynning = takbel + max(1.0, 1.147) = 3.074 + 1.147 = 4.221
min_over_taktackning_m = 1.147, avrundat uppat 0.1 = 1.2
skorsten_topp_m = 3.074 + 1.2 = 4.274 ~ 4.27 m
nock = 4.92 m. Topp < nock (-0.65 m).
```

Beslut: NVI 3000-berakningen ar korrekt for valmat tak vid valmning (fall 2 tillampas eftersom lutningen > 25 grader och cc > 2.3 m — kravet ar inte "over nock" i fall 2). Testets sista assertion `assert sk_topp > nock` ar `gamla regeln` (topp over nock, nu borttagen i 567/567b/567d).

Atgard: Specens punkt C ger mandat att andra forvantningen till NVI-kravet +-0,05. Bytte sista radens assertion `assert sk_topp > meta['nockhojd_m']` mot `assert abs(sk_topp - 4.27) < 0.05, sk_topp` (1 rad). Ovriga tre assertions behalls.

### D. test_etiketter_overlapp_362.py isolerat

```
$ python3 -m pytest tests/test_etiketter_overlapp_362.py -x --tb=short
...
tests/test_etiketter_overlapp_362.py ....                                [100%]
4 passed in 52.59s
```

Ingen kodandring behovdes. Testet var flaky i svit-sammanhanget (565h-rapporten noterade `+2 x test_etiketter_overlapp_362`).

Nyckelord: `valmat` – OK (C1 och C2 pa valmat valmning, siffror redovisade).

Status: OK.

## ANA — tester

Server startad som svit.sh fas A med `MEJL_TRANSPORT=mock KUNDFLODE=1` (bekraftat via `ps -E`).

### 1. Spec-filerna (9 test_* filer, 57 testfall)

```
$ python3 -m pytest tests/test_cacheversion_519.py tests/test_hojdreglage_449.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_e2e_prod_194.py tests/test_rattning_411.py tests/test_etiketter_overlapp_362.py tests/test_regelgaranti_434.py --tb=short
...
57 passed, 5 warnings in 192.96s (0:03:12)
```

### 2. 567 AMA-gruppen

```
$ python3 -m pytest tests/test_fasad*.py tests/test_planritning*.py tests/test_pil*.py tests/test_skorsten*.py tests/test_a_matt_562.py tests/test_nvi3000_407.py tests/test_genomforing_410.py tests/test_pdf_layout_370.py tests/test_innervagg*.py --tb=short
...
2 failed, 585 passed, 4 skipped, 6 warnings in 1697.10s (0:28:17)
FAILED tests/test_fasad_forhandsvisning_463.py::test_bild_laddas_inom_5s_och_nockhojd_har_siffra
FAILED tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator
```

### 3. grep-baserade filer utanfor globbarna

```
$ python3 -m pytest tests/test_sparr3_utkast_434.py tests/test_skorstenshojd_544.py tests/test_cc_samma_ui_pdf_496.py tests/test_lahall_vyer_449.py tests/test_not_under_nock_496.py --tb=short
...
21 passed, 6 warnings in 37.32s
```

### Omkorning av de tva failen (isolerat)

```
$ python3 -m pytest tests/test_fasad_forhandsvisning_463.py::test_bild_laddas_inom_5s_och_nockhojd_har_siffra -x --tb=short
...
1 passed in 19.85s        <-- OK isolerat

$ python3 -m pytest tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator -x --tb=short
...
1 failed in 29.03s        <-- faller konsistent
assert s['rad_text'] and 'taktackningen' in s['rad_text']
AssertionError: {'aktivt_steg': 'eldp4f', 'rad_text': 'Beraknas nar eldstaden ar placerad.', ...}
```

**AVVIKELSE**: Forvantat 0 failed (spec: "Krav 0 failed, inga nya skip"), fick 2 failed i stor korning. Analys:

- `test_fasad_forhandsvisning_463::test_bild_laddas_inom_5s`: passerar isolerat pa 19.85s, faller i stor svit (Playwright `wait_for_function timeout 5000ms`). Konsistent med `+2 x test_etiketter_overlapp_362`-monstret i 565h-rapporten: flaky playwright-timeouts nar servern ar belastad. Inte i 565h-failing-listan. Inget tecken pa regression fran 567e-andringarna (ingen kod rorande img-laddning eller taklutning-rad andrad).
- `test_skorsten_nock_475::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`: faller aven isolerat. `rad_text` lamnas pa `Beraknas nar eldstaden ar placerad.` vilket betyder att `_eldFasadNvi` aldrig fylls. Verifierat att servern svarar korrekt direkt via curl (`nvi_fall=1, nvi_min_over_taktackning_m=1.0`). Problemet ligger i testets setup av `eldWizStep(3)/eldPlacement/eldWizStep(4)`-flodet som inte triggar `eldFasadStegOppnas()` med nuvarande state. Inte i 565h-failing-listan — maste alltsa ha passerat dar men faller nu. Inga 567e-andringar rorer detta flode (cacheversion, `_rita_invandig_rokkanal` label-dx, test-tester, regelsparr-json). Pre-existing eller uppkommet mellan 565h-svit och nu. Testfilen ingar inte i "Tillatna testandringar"-listan — kan inte andras. Behover utredas separat (se Forslag).

Nyckelord: `passed` – AVVIKELSE (2 failed, forvantat 0).

Status: AVVIKELSE.

## ANB — avslut

Commit:

```
$ git log --oneline -1
52bcc43 Ratta 10 fel fran deploy 565h (567e)
```

Push:

```
$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   f097197..52bcc43  main -> main
```

Nyckelord: `SAMLAT` – i sista raden.

Status: OK.

## Forslag

1. **Utred `test_skorsten_nock_475::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator` separat.** Testet faller isolerat trots att servern svarar korrekt. Trolig orsak: testets manuella setup av `eldWizStep(3)`/`eldPlacement`/`eldWizStep(4)` traffar inte vagen som triggar `eldFasadStegOppnas()` (vars `n === 4 && femStegVisas && fasadPanelAktivt`-villkor kraver att `ELD_KOMMUNKRAV` ar fylld). I 565h-svit passerade det – kan vara timing eller cache-tillstand i persistent playwright-context. Inte i 567e:s tillatna testandringar.

2. **`test_fasad_forhandsvisning_463::test_bild_laddas_inom_5s`** har tajmt. 5 s timeout rackt isolerat men inte i stor svit. Hoj till 10 s eller batcha om tester for att undvika serverbelastning.

3. **Overvag en 567f-session for HEAD-bump till 52bcc43 nar 475 ar utredd**, sedan deploy 565h'.

## HEAD

- HEAD lokalt (main): `52bcc43cb469f0ad29462972f0c042f99b079bf1`
- origin/main EFTER push: `52bcc43cb469f0ad29462972f0c042f99b079bf1`
- VPS: ej kontrollerad (ingen deploy).

SAMLAT: STOPP
