# Session 713 — rapport

## BIO — felanalys, rotorsak per grupp

### Kommando 1: topp-80 testfil per felstatus (fasA+fasB1)

```
     13 tests/test_genomforing_steg_577.py in
     11 tests/test_steg3_355.py in
     10 tests/test_placering_zoner_ui_319.py in
      9 tests/test_fyra_andringar_396.py in
      8 tests/test_pil_innervagg_369.py in
      7 tests/test_rad_som_pil_367.py in
      7 tests/test_mejl_ui.py in
      7 tests/test_innervagg_356.py in
      6 tests/test_steg1_353.py in
      6 tests/test_planritning_rum_ui_316.py in
      6 tests/test_ordning_steg3_284.py in
      6 tests/test_kh_kundflode_522.py in
      6 tests/test_faktaruta_rokror_387.py in
      5 tests/test_visa_hamtade_470.py in
      5 tests/test_steg4_rader_414.py in
      5 tests/test_rokror_stos150_282.py in
      5 tests/test_iphone_steg3_329.py in
      5 tests/test_ingen_fraga_vid_yttervagg_ui_332.py in
      5 tests/test_ingen_a_377.py in
      4 tests/test_zoom_dator_378.py in
      4 tests/test_visa_skorsten_472.py in
      4 tests/test_steg3_nara_yttervagg.py in
      4 tests/test_steg3_dator_overlay_368.py in
      4 tests/test_mobilzoom_331.py in
      4 tests/test_mejl_kund_541_playwright.py in
      4 tests/test_innervagg_klipp_480.py in
      4 tests/test_hook_rot_516.py in
      4 tests/test_fasad_steg2.py in
      4 tests/test_fasad_siffror_178.py in
      4 tests/test_fasad_forhandsvisning_463.py in
      4 tests/test_etiketter_overlapp_362.py in
      3 tests/test_takform_mobil.py in
      3 tests/test_stavning_steg3_333.py in
      3 tests/test_skorstenslista_ofiltrerad_512.py in
      3 tests/test_skorstenar_ofiltrerade_500.py in
      3 tests/test_rokror_alternativ_297.py in
      3 tests/test_rattning_320.py in
      3 tests/test_pilar_kant_363.py in
      3 tests/test_not_under_nock_618.py in
      3 tests/test_luckans_riktning_337.py in
      3 tests/test_knapp_efter_utskick.py in
      3 tests/test_justeringar_376.py in
      3 tests/test_inre_linje_ui_339.py in
      3 tests/test_innervagg_knappar_528b.py in
      2 tests/test_stegmatare_rokkanal.py in
      2 tests/test_skorsten_bredd_529.py in
      2 tests/test_pilotkommuner_180.py in
      2 tests/test_handlingar_spinner_185.py in
      2 tests/test_frontend_pilot_j4.py in
      2 tests/test_fastighetstyp_tilluft_469.py in
      2 tests/test_fasadvarning_varfor_589.py in
      2 tests/test_dolj_vaggruta_324.py in
      2 tests/test_byggval_272.py in
      1 tests/test_steg3_ingen_nocklinje_185.py in
      1 tests/test_sidnamn_532.py in
      1 tests/test_rivning_pilot_laddning_257.py in
      1 tests/test_os_kvalitet_444.py AssertionError
      1 tests/test_nvi_kandidat_507.py AssertionError
      1 tests/test_karta_byggnader_255.py in
```

Alla utom tva slutar pa " in " (fel i setup/fixture); bara test_os_kvalitet_444 och test_nvi_kandidat_507 ar riktiga AssertionError.

### Kommando 2: topp-60 felrader (^E) raknat pa radnivaa

```
    416 E       playwright._impl._errors.Error: BrowserType.launch: Chromium distribution 'chrome' is not found at /opt/google/chrome/chrome
    416 E       Run "playwright install chrome"
      4 E       FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/nvi/nvi_dop_file_119.pdf'
      4 E       FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/dryrun_502.csv'
      4 E                   FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output'
      2 E                   FileNotFoundError: [Errno 2] No such file or directory: '/Users/max/startklart'
      1 E       FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/kartlaggning_391/g1_klar_ids.txt'
      1 E       FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/nvi/nvi_dop_file_117.pdf'
      1 E       AssertionError: assert False
      1 E        +  where False = exists()
      1 E        +    where exists = PosixPath('/home/ko/StartKlart/output/dop/dryrun_502.csv').exists
      1 E           FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_kontrollplan.pdf'
      1 E               assert False
      1 E               FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_situ.png'
      1 E               FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_plan.pdf'
      1 E               AssertionError: spar-drift.md: hanvisning till icke-existerande fil: output/spar/drift/LAGE.md
      1 E                +  where False = exists()
      1 E                +    where exists = PosixPath('/home/ko/StartKlart/output/spar/drift/LAGE.md').exists
```

### Kommando 3: FileNotFoundError/OSError-grupper

```
     19 FileNotFoundError
      6 OSError) and hex_errno:
      4 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/nvi/nvi_dop_file_119.pdf'
      4 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/dryrun_502.csv'
      4 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output'
      2 FileNotFoundError: [Errno 2] No such file or directory: '/Users/max/startklart'
      1 OSError: If the file could not be written.  The file
      1 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_situ.png'
      1 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_plan.pdf'
      1 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/tests/../output/e2e_414/_titel_kontrollplan.pdf'
      1 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/kartlaggning_391/g1_klar_ids.txt'
      1 FileNotFoundError: [Errno 2] No such file or directory: '/home/ko/StartKlart/output/dop/nvi/nvi_dop_file_117.pdf'
```

### Kommando 4: forekomster av misstankta monster i fasA-loggen

```
/Users/max 6
output/ 27
font 0
DejaVu 0
Helvetica 0
gdal 0
proj 0
Timeout 0
live_server 20
```

font/DejaVu/Helvetica/gdal/proj/Timeout = 0. Det ar INTE typsnitt eller systempaket.

### Kommando 5: tester som refererar `output/` (Mac, las-bart)

```
tests/test_rokror_forifyllning_211.py
tests/test_natdiagnos_308.py
tests/test_skorstenslista_ofiltrerad_512.py
tests/test_fasadvarning_varfor_589.py
tests/test_skorstenar_ofiltrerade_500.py
tests/test_fasad_text_666.py
tests/test_skillnadsprofiler_635.py
tests/test_skorsten_bredd_529.py
tests/test_fasad_takbel_placering_330.py
tests/test_fasad_bredd_526.py
tests/test_stosledtext_219.py
tests/test_handlingar_spinner_185.py
tests/test_zoom_dator_378.py
tests/test_fasad_takbelaggning_326.py
tests/test_mejl_kund_542.py
tests/test_rivning_karttext_260.py
tests/test_mejl_kund_541_playwright.py
tests/test_nummerfalt_347.py
tests/test_steg3_ingen_nocklinje_185.py
tests/test_mejl_kund_541.py
tests/test_matt_ruta_189.py
tests/test_placering_zoner_319.py
tests/test_entreprenor_bara_namn_591.py
tests/test_granska.py
tests/test_faltordning_341.py
tests/test_handlingar_spinner_kundflode_186.py
tests/test_knapp_efter_utskick.py
```

### Kommando 6: tester/skript som hardkodar `/Users/max` (Mac, las-bart)

```
tests/test_fasadvarning_varfor_589.py
tests/test_mejl_d3.py
tests/test_beteckning_format.py
tests/test_entreprenor_bara_namn_591.py
scripts/gallra_142.py
scripts/e2e_93b.py
scripts/backup_logg_sakerhet.py
```

### Rotorsak — grupper och forslag

| # | Rotorsak | Antal tester paverkas | Klass | Atgard | Sakert utan Max? |
|---|----------|----------------------|-------|--------|------------------|
| G1 | Chromium saknas pa servern (`/opt/google/chrome/chrome`). Playwright kan inte starta i Chrome-kanalen. | ~400 (>97% av faileds+errors; alla " in "-rader i setup/fixture) | 1 miljo | Kor `playwright install chrome` (eller byta till `chromium`-kanalen i svit.sh/konfig). | Ja — bara installation pa ko-servern, ror inte produktion eller Neon. |
| G2 | `output/`-trad saknas pa servern: `output/dop/nvi/nvi_dop_file_119.pdf`, `output/dop/dryrun_502.csv`, `output/`, `output/kartlaggning_391/g1_klar_ids.txt`, `output/dop/nvi/nvi_dop_file_117.pdf`, `output/e2e_414/*`, `output/spar/drift/LAGE.md`. | 15 (16 FileNotFoundError-rader, drar troligen flera tester per fil) | 1 miljo + 2 svit.sh | rsync av Macens `output/` (eller utvalda underkataloger) till `/home/ko/StartKlart/output/` fore svit, alternativt lagg steget i svit.sh. | Ja — lasande kopia fran Mac till ko-servern; inga produktionsdata. |
| G3 | Hardkodad sokvag `/Users/max/startklart` bryter pa Linux. Trafftes i 2 testfiler (sannolikt `test_fasadvarning_varfor_589.py` + `test_entreprenor_bara_namn_591.py`; ocksa `test_mejl_d3.py`, `test_beteckning_format.py` har samma monster). | 2 (sannolikt 4 nar G1/G2 ar fixade) | 3 kodandring | Byt `/Users/max/...` mot `Path(__file__).resolve().parent.parent / 'startklart'` eller miljovariabel. | NEJ — kodandring i tester kraver Max godkanner spec+ko. |
| G4 | Riktiga `AssertionError` i `test_os_kvalitet_444.py` och `test_nvi_kandidat_507.py`. | 2 | 3 kodandring | Behover egen felsokning av respektive test — kan inte avgoras ur aggregerade loggar. | NEJ — kraver spec. |
| G5 | `OSError ... hex_errno` 6 ggr + `live_server` 20 ggr. Tyder pa portkollision/race i `live_server`-fixture nar `pytest-xdist` kor parallellt. `-n 4` pa 2-karnig server sliter extra. | okant (plockar samma tester som G1 — dold av G1) | 2 svit.sh | Satt `-n 2` (eller `-n auto` som pa 2 karnor ger 2) i svit.sh pa ko-servern, eller tvinga `-n 1` tills G1 ar lost. | Ja — bara konfig i svit.sh pa ko-servern. |

Status: OK

## Forslag (ej beslut)

1. G1 ar klart dominant (416/416-rader): utan Chrome kan Playwright inte ens starta en browser — da faller setup for i princip alla UI-tester. Forsta steget ar `playwright install chrome` pa ko-servern (eller byta kanal till `chromium` som ar praxis i CI). Kor om sviten, dasum paverkan pa G2-G5.
2. G2 lages i svit.sh (rsync `output/` fran Mac eller bygg om fixturer sa de genererar sitt eget tempdata) — val av vilken ratt losning ar bor Max ta eftersom det paverkar hur sviten tanks pa servern.
3. G3+G4 kraver kodandring — vantar pa Max.
4. G5 kan testas forst nar G1 ar atgardat; `-n 4` pa 2 karnor ar varken billigt eller stabilt.

## Slut

```
HEAD main (Mac): 8648e8fedc35095e4bd797b7f1c72b96582e5713

git status (Mac):
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean

VPS: ej kontrollerad (prompten forbod produktionsservern).
```
