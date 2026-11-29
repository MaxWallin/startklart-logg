# Session 565f — Deploy av 562-565d (a-matt, eldstad pa golv, schematisk rokkanal, vinkel vid takfot, planritning)

Spec: `output/spec/565f_deploy_a_matt.md` (4425 B). Max 'DEPLOY_GODKAND' 2026-11-19 (chatten).
V (VPS-HEAD ur `output/korningar/561c/rapport.md`, raden VPS) = `c850042`.

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## ALH — forkontroll (STOPP: svit failed=6, omkorning av fallna testfiler ger samma failed=6)

### KO-status
```
output/ko/562:   KLAR
output/ko/562b:  AVBRUTEN
output/ko/562c:  AVBRUTEN
output/ko/565:   KLAR
output/ko/565b:  KLAR
output/ko/565c:  AVBRUTEN
output/ko/565d:  KLAR
```

### SAMLAT: OK i rapporterna
```
output/korningar/562b/rapport.md: SAMLAT: OK
output/korningar/562c/rapport.md: SAMLAT: OK
output/korningar/565/rapport.md:  SAMLAT: OK
output/korningar/565c/rapport.md: SAMLAT: OK
```

### git log --oneline V..HEAD
```
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
1945b09 Fasad: vinkel vid takfot, rokkanal schematisk (565c)
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
```
Alla commits tillhor 562/562b/562c/565/565b/565c/565d (inga 'docs:'-commits mellan V och HEAD).

### git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
```
(tomt)
```

### SVITEN startad EN gang
```
$ pgrep -fl svit.sh   # fore start
(tomt)

$ nohup bash scripts/svit.sh 565f ... & disown
started PID=28561

$ grep -c 'FAS A START' /tmp/svit_565f.log
1

$ head -1 /tmp/svit_565f.log
SVIT MEJL_TRANSPORT=mock
```

### SVIT-resultat
```
FAS A RESULTAT: passed=3893 failed=6 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3969 failed=6 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=6 errors=0
```
passed 3969 (> 3930). failed=6 \u2192 omkorning av fallna testfiler enligt STOPP-regel (4).

### Fas A -rs (SKIPPED)
```
SKIPPED [4] tests/test_pdf_layout_370.py:284: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

### Fallna tester (Fas A)
```
FAILED tests/test_fasadritning_tva_blad_501.py::test_501f_inga_textspans_korsas_av_linjer
FAILED tests/test_fasadritning_tva_blad_501.py::test_501l_taklutningsbagen_vid_takfoten
FAILED tests/test_fasadritning_tva_blad_501.py::test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad
FAILED tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060
FAILED tests/test_pil_etikett_531.py::test_528b_rg0_framfor_065
FAILED tests/test_pil_etikett_531.py::test_528b_rg0_framfor_080
```

### Omkorning av varje fallen testfil (lokal server MEJL_TRANSPORT=mock, samma lage som sviten)
```
$ bash scripts/server.sh start MEJL_TRANSPORT=mock
NEON VAKEN 0.3
SERVER OK

$ env MEJL_TRANSPORT=mock python3 -m pytest tests/test_fasadritning_tva_blad_501.py tests/test_pil_etikett_531.py -q --tb=no
...
FAILED tests/test_fasadritning_tva_blad_501.py::test_501f_inga_textspans_korsas_av_linjer
FAILED tests/test_fasadritning_tva_blad_501.py::test_501l_taklutningsbagen_vid_takfoten
FAILED tests/test_fasadritning_tva_blad_501.py::test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad
FAILED tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060
FAILED tests/test_pil_etikett_531.py::test_528b_rg0_framfor_065 - AssertionEr...
FAILED tests/test_pil_etikett_531.py::test_528b_rg0_framfor_080 - AssertionEr...
6 failed, 30 passed, 5 warnings in 68.71s (0:01:08)
```

Samma 6 fall ur samma 2 filer gar inte grona pa omkorningen \u2192 **STOPP** per STOPP-regel (4). Inget mer mot servern. Bara ALL.

Nyckelord: passed (beteckning: STOPP med failed=6).

Status: STOPP (orsak: 6 failed i svit, samma 6 fall pa omkorningen).

### Felexempel (test_501f)
```
tests/test_fasadritning_tva_blad_501.py:270: in test_501f_inga_textspans_korsas_av_linjer
    raise AssertionError(
E   AssertionError: lahall_sadeltak sida 2: linje korsar text '27\u00b0': (192.34671020507812, 342.0843811035156, 204.36317443847656, 353.0003356933594, 195.30238342285156, 354.04522705078125, 205.4075164794922, 348.8963928222656)
```

## ALI — deploy

Status: EJ KORD (orsak: STOPP i ALH, svit failed=6 pa bada korningarna). Inga kommandon mot servern.

## ALJ — kontroll efter deploy

Status: EJ KORD (orsak: STOPP i ALH).

## ALK — dokumenten

Status: EJ KORD (orsak: STOPP i ALH). Ingen docs-commit, ingen push, ingen VPS git pull.

## ALL — avslut

### scripts/pilotklart.py
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```
Status: OK

### scripts/sok_personnummer.py
```
Inga personnummer hittade.
```
Status: OK

### scripts/kontrollera_integritet.py
```
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     ...
RESULTAT: 3 FEL
```
Status: AVVIKELSE (forvantat: ingen regression; PERMETER SMOOTH AIR och NVI 3000 DOPSE-T450 nya 2 FEL utover de 7 pre-existing Schiedel PERMETER 25 Bet.1-7 fran 561c; samma `RESULTAT: 3 FEL` totalt som 561c).

### bash scripts/server.sh status
```
stoppad
```
Status: OK

### scripts/granska.py --session 565f --bas c850042
```
SKREV /Users/max/StartKlart/output/granskning/565f.md
```
Status: OK

Nyckelord: granska.

## Forslag

1. **Svit faller 6 ur 2 testfiler pa ritningsregressioner fran 565c + 531-pil-etikett** (ALH STOPP). Fallna tester och vad som behovs:
   - `tests/test_fasadritning_tva_blad_501.py::test_501f_inga_textspans_korsas_av_linjer` \u2014 565c la in taklutningsbagen vid takfoten; bagen korsar textspannet '27\u00b0' pa sida 2 (lahall_sadeltak). Antingen flytta '27\u00b0' langre fran bagen eller gor bagen kortare.
   - `tests/test_fasadritning_tva_blad_501.py::test_501l_taklutningsbagen_vid_takfoten` \u2014 ny bage som ska ligga vid takfoten (565c); testets geometriska krav matchar inte rendringen. Verifiera position/radie mot testet.
   - `tests/test_fasadritning_tva_blad_501.py::test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad` \u2014 ny mattlinje efter 565c/565 korsar textrad. Flytta text eller matt.
   - `tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060`, `::test_528b_rg0_framfor_065`, `::test_528b_rg0_framfor_080` \u2014 565b flyttade planritningens mattexter utanfor byggnaden; 565d friade skorstensetiketten fran pilar; nagon av dessa andringar har flyttat en etikett narmare en annan pil an sin egen. Verifiera i `_bygg_pil_etikett` eller motsvarande.

   Ny session (565g): fixa de 6 testerna, kor sviten igen (krav passed >= 3930 + failed=0). Fore dess ingen deploy. Rapporterna 565, 565b, 565c och 565d ska granskas: nagra av dessa commits borde ha fallit sviten i sina egna korningar (ritningstesten ovan fanns fore 562).

2. **Preexisting integritet FEL utokat med 2 nya rader** (ALL AVVIKELSE). `NVI NVI 3000` och `NVI NVI 3000 Combi` registreras numera med `reg='DOPSE-T450-CPR-265403'` som parsern inte kanner igen. Antingen uppdatera parsern att acceptera formatet `DOPSE-T450-CPR-NNNNNN` eller justera registret. Schiedel PERMETER 25 Bet.1-7-raden (`009-DOP-2018-06-04`) ar oforandrad fran 561c; samma forslag 4 fran 561c kvarstar.

3. **'5 kandidat-rader borde vara verifierad'**: `PERMETER SMOOTH AIR 180/120/130/150/160` listas som kandidater som borde vara `verifierad`. Scripts/omvardera_status.py bor koras (men skriver inte till DB utan Maxs godkannande).

4. **Ingen output-volym i docker-compose** \u2014 kvarstaende fran 554/561c AJD/AHY (AVVIKELSE). Inte provad denna session (deploy skippad).

## HEAD

- HEAD lokalt (main): `f99f2361a5438bcdecf1fd1b56dba88e79ff64b0`
- origin/main: `f99f2361a5438bcdecf1fd1b56dba88e79ff64b0`
- VPS: EJ KONTROLLERAD (ALI/ALK EJ KORD; serverns HEAD ar fortsatt `c850042` fran 561c)
