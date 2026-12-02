# Rapport session 736 - ssh-jobb mot ko-servern

Prompt: kopiera main (2df5d6c eller senare) till ko-servern 37.27.46.167, kor hela sviten, redovisa. Ingen kodandring. Produktionsservern rord: nej.

HEAD main pa Macen vid start: 74a04cd ("Ko 735: pilotkontrollen laser etjanst_svar ur kommunprofilen") - alltsa senare an 2df5d6c.

## BLF - kopiera kod

rsync till ko@37.27.46.167:/home/ko/StartKlart/ kord utan output (ingen fel). Stickprov:

```
3
-rw-r--r-- 1 ko ko 2342 Nov 11 21:06 /ho
```

`grep -c "fasad_forhandsvisning"` returnerade 3 i `test_fasad_forhandsvisning_463.py` - dvs filen fran main (2df5d6c eller senare, ko 734:s mock pa plats). `dryrun_502.csv` finns i /home/ko/StartKlart/output/dop/.

Status: OK

## BLG - sviten

Start kl 2026-12-01T18:17:42Z, pid=135427, logg=/tmp/svit_736.log.

FAS A:
```
FAS A RESULTAT: passed=4659 failed=0 errors=0 skipped=25
4659 passed, 25 skipped, 6 warnings in 747.86s (0:12:27)
```

FAS B (B1 + B2):
```
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
```

SVIT RESULTAT:
```
SVIT RESULTAT: passed=4735 failed=0 errors=0 skipped=25
SVIT STOPP: skipped=25 failed=0 errors=0
```

Tid: fas A 747.86s (~12:27), hela sviten klar runt 2026-12-01T18:31Z (~13-14 min totalt). Ingen uppstickande process kvar (`ss -ltn | grep -c ":8000 "` = 0, ingen `/tmp/startklart_svit.pid`).

Status: OK

## BLH - felanalys

Kvarvarande fel:

```
```

Inga `^_+ test` eller `^E  `-rader i fas A/B1/B2-loggarna. Noll fel.

Skip-skal (25 pa servern):

```
SKIPPED [4] tests/test_pdf_layout_370.py:284: ingen innervagg
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 0160
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 0115
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 0188
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 0117
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 0162
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:238: ingen vikt-rad med prestandadeklarationen for 2580
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:252: kommun 0160 har ingen byggstart i profilen
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:252: kommun 0115 har ingen byggstart i profilen
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:252: kommun 0162 har ingen byggstart i profilen
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:252: kommun 0163 har ingen byggstart i profilen
SKIPPED [1] tests/test_kundguide_faltnamn_729c.py:252: kommun 2580 har ingen byggstart i profilen
SKIPPED [1] tests/test_kommunprofil_2380_595.py:157: Villkoret skorsten_topp_m < nockhojd_m intraffade inte for MASEN 6 i detta fall; varningen testas via _skulle_varna.
SKIPPED [1] tests/test_pilot_modell.py:45: PIL/piexif saknas
SKIPPED [1] tests/test_rivning_sista_sidan_250.py:50: node saknas
SKIPPED [1] tests/test_rivning_sista_sidan_250.py:60: node saknas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_bevakare_449.py:69: caffeinate anvands bara pa darwin
SKIPPED [1] tests/test_fasad_bild_pdf.py:44: piexif saknas
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Jamforelse med Macens 21 skippade (output/korningar/734/rapport.md):

- Servern har 5 extra: `test_pilot_modell.py:45` (PIL/piexif saknas), `test_rivning_sista_sidan_250.py:50` + `:60` (node saknas), `test_bevakare_449.py:69` (caffeinate anvands bara pa darwin - skippas pa Linux), `test_fasad_bild_pdf.py:44` (piexif saknas). Alla miljoberoende: pa ko-servern saknas piexif/PIL, node och darwin-specifika verktyg.
- Macen har 1 extra: `test_kundguide_r5.py:115` (qrcode-paketet installerat men ska ej anvandas). Servern har inte qrcode installerat, dar faller testet inte som skip utan passerar villkoret.

25 - 21 = 4 diff; 5 extra pa servern - 1 extra pa Macen = 4. Overensstammer.

Bedomning: sviten gron pa servern. Noll fel, inga tester fran de kanda instabila (tests/test_ordning_steg3_284.py) utloste denna gang. 463-mocken (fran 734/2df5d6c) foll bort som vantat.

Rotorsak till skillnaden mot Macen: miljoberoende paketlager (piexif, node) och OS-specifika verktyg (caffeinate). Inte en regression.

Status: OK

## HEAD lokalt / origin / VPS

```
HEAD main (Macen): 74a04cd Ko 735: pilotkontrollen laser etjanst_svar ur kommunprofilen
origin/main: 74a04cd (up to date)
VPS: ej kontrollerad (produktionsservern rors ej i denna session)
```

git status Macen:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## Forslag

- Harmonisera skip-skalen: installera `piexif`/`PIL` och `node` pa ko-servern eller konvertera skippen till `@pytest.mark.skipif` med motivering, sa att diffen mellan Mac och ko-server blir 0 (eller noll forutom darwin-specifika). Mindre brus i framtida jamforelser.
- Installera `qrcode` inte pa servern? Alternativt lagga till en forsvarare i testet pa servern sa det skippas aven dar. Liten sak, men gor skip-raderna symmetriska.
- Tester fran `test_ordning_steg3_284.py` foll denna gang utan AVVIKELSE - lampligt att overvaka utan egen atgard forran de rammer igen.
