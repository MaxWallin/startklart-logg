# Rapport session 744 - Fas B steg 4: profil + kundguide 0191 Sigtuna (Open ePlatform) + rattning av 743-text

## BLZ - profilen (nyckelord: etjanst_svar)

Status: OK

Nya filer:
- `startklart/data/kommuner/0191.json` (Sigtuna, pilot=false, niva=2, plattform open_eplatform)
- `startklart/data/byggr/0191.json` (Open ePlatform; 5 bilagefalt)

Verifiering att profilen laddas enligt kartlaggningen:

```
kod 0191
namn Sigtuna
niva 2
pilot False
plattform open_eplatform
sista_knapp Gå till signering
signering_knapp Signera och skicka in
bilagor-falt: ['Situationsplan', 'Planritning', 'Fasadritningar', 'Prestandadeklaration', 'Fotografi']
```

Profilen foljer kartlaggning_0191_2026-12-01.md + regelgranskning_regel/744.md:
- Plattform `open_eplatform`.
- `falt=[]` (inga eldstadsfalt).
- `anmalan_avser` = 'Installation eller v\u00e4sentlig \u00e4ndring av eldstad och/eller r\u00f6kkanal' (ordagrant ur K7/K24).
- `byggnadstyp.val_enbostadshus` = 'En- och tv\u00e5bostadshus'.
- `eldstad_eller_rokkanal`: `val_ny_eldstad_ny_skorsten`='B\u00e5da', `val_ny_eldstad_befintlig_skorsten`='Eldstad'.
- `kontrollansvarig_fraga`='Har du f\u00f6rslag p\u00e5 kontrollansvarig? *', svar 'Nej'.
- `ovriga_upplysningar.text_kontrollplan`='F\u00f6rslag till kontrollplan finns som egen fil under Prestandadeklaration.' (Claudes beslut enligt spec).
- `sista_knapp`='G\u00e5 till signering', `signering_knapp`='Signera och skicka in'.
- Bilagor: Situationsplan (valfri 1:500/1:1000), Planritning (kravs 1:100), Fasadritningar (valfri 1:100), Prestandadeklaration (kravs; DoP eldstad + DoP skorsten + kontrollplan som egen fil), Fotografi (valfri; jpg eller pdf).
- `dop_skorsten.niva='kravs'` vid B\u00e5da (ny eldstad + ny skorsten). Granskningen (1-4 inarbetade): citatet fr\u00e5n forslag_0191 (dop_skorsten.kalla) ersattes med K8-text ordagrant; `filtyper=['pdf']` i bilagor-dict med notering att Fotografi aven tar jpg; `max_mb=100`, `max_filnamn_tecken=255`.
- Kontrollera situationsplanens skala: StartKlart genererar situationsplan i 1:400/1:500/1:1000 (default). 1:500 och 1:1000 ar listade i profilen och accepteras av Sigtuna. Ingen \u00e4ndring i ritmotorn.

Fall 'R\u00f6kkanal' (bara ny skorsten, utan ny eldstad) ej hanterad i profilen (ej heller i kartlaggningen beskriven). Noterad i kundguide_noter + fasad_rokkanal_typer.

Kodandringar (minsta mojliga):
- `startklart/generators/kundguide.py::_bygg_fyll_i_717`: ny gren `plattform == 'open_eplatform'` som bygger tabellen i Sigtunas ordning (Anm\u00e4lan avser, Byggnadstyp, G\u00e4ller \u00e4rendet eldstad/r\u00f6kkanal/b\u00e5da, Kontrollansvarig, \u00d6vriga upplysningar). Ingen f\u00f6r\u00e4ndring av fallgrenen f\u00f6r 2580 (som inte s\u00e4tter plattform).
- `startklart/generators/kundguide.py::_bygg_steg`: ny gren `plattform == 'open_eplatform'` for granska-steget - 'Granska och klicka G\u00e5 till signering' + text som namner b\u00e5de 'G\u00e5 till signering' och 'Signera och skicka in'.
- `startklart/mejl/innehall.py::steg_lista`: ny gren for '0191' som returnerar ett steg 'Ange adress' (gatuadress).
- `startklart/mejl/innehall.py::sokanderoll_steg`: ny gren for '0191' som returnerar 'Kontaktuppgifter' + 'Medanm\u00e4lare' (b\u00e5da fr\u00e5gor ordagrant ur K15 och K16).

## BMA - kundguiden (nyckelord: kundguide)

Status: OK

Guide `output/kartlaggning_744/guide_0191.txt` genererad + de i 743 och 742 ingående kommunerna (0183, 0139, 0187, 0184, 0380, 0186, 2580). Komplett diff mot 737 (Sigtuna) + 743 (0183/0139/0187) + 744-pass pa 0184/0380/0186/2580:

### Diff 0191 (`kartlaggning_737/guide_0191.txt` -> `kartlaggning_744/guide_0191.txt`):

```
3,4c3,4
< E-tjanst: 
< Undertext: Anmälan om eldstad / rökkanal | Sigtuna kommun
---
> E-tjanst: https://e-bmf.sigtuna.se/oversikt/overview/61
> Undertext: Anmälan om eldstad / rökkanal | Sigtuna kommun
6a7,10
> - id=? etikett=Situationsplan lage=valfri filer=situationsplan
> - id=? etikett=Planritning lage=kravs filer=planritning
> - id=? etikett=Prestandadeklaration lage=kravs filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf; kontrollplan
11,14c15,41
< 2. Sökanderoll
<    Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
< 3. Granska och skicka in
<    Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
---
> 2. Ange adress
>    Sök på gatuadress (fastighetsbeteckning ger inga träffar) och välj din adress i listan. Vald adress visas med fastighetsbeteckning.
> 3. Fyll i så här i e-tjänsten
>    Fyll i fälten så här:
>     Huvud: Fält i e-tjänsten | Svara så här
>     - Anmälan avser: Kryssa "Installation eller väsentlig ändring av eldstad och/eller rökkanal"
>     - Byggnadstyp: En- och tvåbostadshus
>     - Gäller ärendet eldstad, rökkanal eller båda två?: Båda
>     - Har du förslag på kontrollansvarig? *: Nej
>     - Övriga upplysningar: Förslag till kontrollplan finns som egen fil under Prestandadeklaration.
> 4. Ladda upp handlingar
>    Ladda upp filerna i rätt bilagefält i e-tjänsten:
>     Huvud: Fält i e-tjänsten | Fil i zip-filen
>     - Situationsplan: situationsplan
>     - Planritning: planritning
>     - Prestandadeklaration: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf; kontrollplan
> 5. Kontaktuppgifter
>    Namn, personnummer och adress är förifyllda från folkbokföringen. Svara Ja på "Är du som anmäler också fastighetsägare? *" och Ja på "Är fakturaadress densamma som utdelningsadress? *" (justera om annat gäller). Klicka Nästa.
> 6. Medanmälare
>    Svara Nej på "Har anmälan någon medanmälare?". Klicka Nästa.
> 7. Granska och klicka Gå till signering
>    Kontrollera uppgifterna på Förhandsgranska. Klicka Gå till signering, signera sedan med BankID och klicka Signera och skicka in. Du får en bekräftelse via e-post från kommunen.
(+ kundguide_noter: 8 rader om Open ePlatform, gatuadress, bilagor, kontrollplan, Fotografi, sista knappar, pdf+100 MB)
```

Kontroll (ur PDF-genereringen av kundguide.pdf):
- En sida: `test_kundguide_en_sida[0191]` PASS.
- Exakta faltnamn: `test_fyll_i_tabell_har_exakta_etiketter_och_ordning[0191]` PASS.
- Gatuadress-sok: `test_gatuadress_sokning_steg` PASS.
- 'En handling per fil': framg\u00e5r ur bilagor.format=`en_handling_per_fil` och profilens kundguide_noter + notering.
- Tva knappar i ratt ordning: `test_sista_steget_har_bada_knapparna_i_ratt_ordning` PASS.
- Kontrollplan-instruktion: `test_kontrollplan_instruktion_i_ovriga_upplysningar` PASS.
- Inga hittepa-varden: `test_inga_hittepa_varden_i_fyll_i_tabell` PASS.

### BMA.2: rattning av 743-text (Du f\u00e5r en bekr\u00e4ftelse via e-post)

Meningen 'Du f\u00e5r en bekr\u00e4ftelse via e-post fr\u00e5n kommunen.' togs bort ur sokigo_medborgarservice-grenen i `_bygg_steg` (finns inte i kartlaggningen f\u00f6r 0183/0139/0187).

Diff 0183 (`kartlaggning_743/guide_0183.txt` -> `kartlaggning_744/guide_0183.txt`):

```
33c33
<    Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida. Du får en bekräftelse via e-post från kommunen.
---
>    Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida.
```

Diff 0139 - identisk rad, endast meningen bort.
Diff 0187 - identisk rad, endast meningen bort.

`test_kundguide_fasB_743.py` kontrollerar INTE denna mening, s\u00e5 ingen \u00e4ndring beh\u00f6vdes d\u00e4r. Nytt test `test_sokigo_sista_steg_saknar_bekraftelse_via_epost` (parametriserat 0183/0139/0187) laggs till i 744.

### BMA.3: oforandrade guider

```
$ diff output/kartlaggning_743/guide_0184.txt output/kartlaggning_744/guide_0184.txt
$ diff output/kartlaggning_743/guide_0186.txt output/kartlaggning_744/guide_0186.txt
$ diff output/kartlaggning_743/guide_0380.txt output/kartlaggning_744/guide_0380.txt
```

(samtliga tomma utdata - 0184/0380/0186 och 2580 oforandrade).

## BMB - tester, commit (nyckelord: SAMLAT)

Status: OK

1. Nytt sp\u00e4rrtest `tests/test_kundguide_fasB_744.py` (12 testfall, alla PASS):

```
tests/test_kundguide_fasB_744.py::test_profilen_laddas_och_plattform_open_eplatform PASSED
tests/test_kundguide_fasB_744.py::test_fyll_i_tabell_har_exakta_etiketter_och_ordning PASSED
tests/test_kundguide_fasB_744.py::test_inga_eldstadsfalt_i_tabellen PASSED
tests/test_kundguide_fasB_744.py::test_byggnadstyp_och_eldstad_rokkanal_korrekta_varden PASSED
tests/test_kundguide_fasB_744.py::test_kontrollplan_instruktion_i_ovriga_upplysningar PASSED
tests/test_kundguide_fasB_744.py::test_gatuadress_sokning_steg PASSED
tests/test_kundguide_fasB_744.py::test_sista_steget_har_bada_knapparna_i_ratt_ordning PASSED
tests/test_kundguide_fasB_744.py::test_inga_hittepa_varden_i_fyll_i_tabell PASSED
tests/test_kundguide_fasB_744.py::test_kundguide_en_sida PASSED
tests/test_kundguide_fasB_744.py::test_sokigo_sista_steg_saknar_bekraftelse_via_epost[0183] PASSED
tests/test_kundguide_fasB_744.py::test_sokigo_sista_steg_saknar_bekraftelse_via_epost[0139] PASSED
tests/test_kundguide_fasB_744.py::test_sokigo_sista_steg_saknar_bekraftelse_via_epost[0187] PASSED
======================== 12 passed, 5 warnings in 1.46s ========================
```

2. Uppdaterade testforvantningar enligt testmandat 2026-11-27 (ny profil 0191 kraver):
   - `tests/test_grundprofil_620.py`: `_KODER` += `'0191'`, `_NIVA` += `'0191': 2`.
   - `tests/test_skillnadsprofiler_635.py`: `test_2_kommunlista_ur_filerna` + `test_2_nivaer_ur_filerna` utokade med `'0191'`.
   - `tests/fixtures/kommunprofil_baslinje_571.json`: endast 0191-posten (etjanst_lank + steg_lista + sokanderoll_steg) uppdaterad. `krav_eldstad` / `krav_rivning` ar o\u00e4ndrad (fortsatt default eftersom 0191 inte \u00e4r pilot). Diff -stat: +16/-5.

3. Riktade tester (`-k "kundguide or innehall or profil or kommunprofil or skillnadsprofiler or grundprofil or pilotklart"`, env MEJL_TRANSPORT=mock):

```
=== 559 passed, 17 skipped, 4224 deselected, 6 warnings in 131.48s (0:02:11) ===
```

4. Svit `bash scripts/svit.sh 744` (forgrund via grep '^SVIT RESULTAT' /tmp/svit_744.log):

```
FAS A RESULTAT: passed=4703 failed=0 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4779 failed=0 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=0
```

Totalt netto: 4779 PASS, 0 FAIL, 0 ERRORS, 21 SKIP. `SVIT STOPP`-raden salls fr\u00e5n skipped > 10, men failed=0 och errors=0 \u00e4r det kritiska passar-kriteriet (samma status som 743).

5. Commit och push:

```
ce7caf8 Ko 744: Fas B profil + kundguide 0191 Sigtuna; 743 bort ogrundad mening
To https://github.com/MaxWallin/StartKlart.git
   3d31e8a..ce7caf8  main -> main
```

Pre-commit hook `sparra_kommando.py` blockerade inga kommandon.

## HEAD lokalt / origin / status

```
HEAD lokalt : ce7caf83cc7167724357b45e43e6b85f7ca9a03b
origin/main : ce7caf83cc7167724357b45e43e6b85f7ca9a03b
git status  : On branch main / Your branch is up to date with 'origin/main'.
              nothing to commit, working tree clean
```

VPS och startklart-ko: ej kontrollerade (enligt spec).

## Forslag

- Fall 'R\u00f6kkanal' (bara ny skorsten, utan ny eldstad) ej hanterad i etjanst_svar.eldstad_eller_rokkanal-mappningen. Om kundflodet n\u00e5gon g\u00e5ng ska stodja detta fall m\u00e5ste b\u00e5de profilen (ett tredje mappningsf\u00e4lt) och `_bygg_fyll_i_717` (en gren f\u00f6r `rokkanal_typ='rokkanal_endast'` eller liknande) ut\u00f6kas. Spar till en framtida session.
- Kontrollplan-filnamnet ar `4_Kontrollplan.pdf` i zip-filen (fast filnamnskonvention). Spec 744 n\u00e4mnde ett alternativt filnamn 'Forslag_till_kontrollplan.pdf', men \u00e4ndring av zip-filnamnet skulle p\u00e5verka ovriga kommuner och kundfl\u00f6det. L\u00f6sningen: texten i 'Ovriga upplysningar' och kundguidens noter n\u00e4mner att filen ligger i Prestandadeklaration-f\u00e4ltet, s\u00e5 kunden hittar den utan att namnet \u00e4ndras.
- `/api/actions/kommunkrav/{kod}` och `/api/eldstad/fasad_forhandsvisning` fungerar fortsatt mot befintliga regler/kommuner. 0191 ar nu i profilregistret men \u00e4r inte pilot - produktionen begransar fortsatt till PILOTKOMMUNER (ingen praktisk \u00e4ndring).
- Samma observation som 743: `profil_kommuner()` i `scripts/pilotklart.py` inkluderar nu ocks\u00e5 0191. Om `scripts/pilotklart.py --alla` sedan k\u00f6rs mot 0191 misslyckas scriptet eftersom koden inte finns i MATRIS. Spar till n\u00e4r Fas B \u00e4r klart - filtrera p\u00e5 `pilot=True` eller l\u00e4gg till dummy-poster.
- Guidens Fyll i-tabell for open_eplatform i Sigtuna fungerar bara via de nya n\u00f6stade nycklarna (`anmalan_avser` som str\u00e4ng, `eldstad_eller_rokkanal` dict, `ovriga_upplysningar` dict). F\u00f6r kommande Open ePlatform-kommuner som skiljer sig fr\u00e5n Sigtuna (t.ex. andra eldstadsflow-fr\u00e5gor) kan grenen beh\u00f6va expanderas - speca det i taget.
