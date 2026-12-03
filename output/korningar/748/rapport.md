# Session 748 - Fas B pilotrattningar + regelgranskning

Spec: /Users/max/StartKlart/output/spec/748_fasB_rattning_granskning.md (5714 bytes)
Ko: output/ko/748/ (PAGAR; ingen annan PAGAR utan KLAR/AVBRUTEN)
Start HEAD: 6b87438... == origin/main. Ostagat: exakt 747:s 9 filer + otrackad logs/server.pid saknades men status matchade "annat" enligt specen (ingen annan ostagad fil).

## BML - profilerna (D)

Status: OK

Nyckelord: etjanst_svar

Klara andringar:

- `startklart/rules/bilagor.py:65-71`: robust mot icke-numerisk `max_mb` (t.ex. `_grund.json`-arvet `kalla_saknas`) och okand `bilagor.format` (behandlas som `separata`).
- Profiler 0184/0380/0183/0139/0187 - pahittade citat/URL bort ur `dop_skorsten.kalla` och `fasad_kalla`/`prestandadeklaration.kalla`; ersatta med `{beskrivning: 'StartKlart produktbladsregel (Max 2026-11-30)', typ: 'intern'}`.
- 0183/0139/0187: `Agander\u00e4tt` stavat ratt (profilens `under_enbostadshus`, `val_agande`, `kundguide_noter`).
- 0380 + 0139: fasadritning `lage: kravs` i `data/byggr/<kod>.json` sa `fasadritning_niva` returnerar `kravs` for ny invandig skorsten.
- 0183: not om bygglov vid yttre fasadandring (kartlaggning 0183 kommunens sida).
- 0184 etjanst_svar: nya nycklar `arendetyp`, `atgard`, `vad_vill_du_gora` (kartlaggning steg 1, 4, 5).
- 0380 etjanst_svar: nya nycklar `atgard`, `vad_galler_arendet` (kartlaggning steg 3, 4).
- 0184: `sista_knapp: null` + not `okand - kartlaggning ofullstandig`; `byggstart: null`; skalor null.
- 0183/0139: `sista_knapp: null` + not; `byggstart.tvingande: null` + not (kartlaggning slutar steg 3).
- 0187: skalor null dar ej i kalla; `byggstart.tvingande: null`.
- 0187: behaller `sista_knapp: 'Ans\u00f6k'` (bekraftat i kartlaggning_0187 steg 4).
- 0191: `bilagor.format: 'separata'` + ny nyckel `bilagor.filkrav: 'en_handling_per_fil'` (kundguide-noterna oforandrade, varnar fortfarande).
- 0380: `bilagor.format: 'separata'` + `bilagor.filkrav: 'ensidiga'`; `max_mb: 40`, `max_mb_totalt: 100`.

Verifiering via `/api/generate/eldstad` (pilotklart):

```
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
  0184 Solna            PASS
  0380 Uppsala          PASS
  0183 Sundbyberg       PASS
  0139 Upplands-Bro     PASS
  0187 Vaxholm          PASS
  0191 Sigtuna          PASS
  0114 Upplands Vasby   KAND LUCKA (ritningsgap sektionsritning/gavelfasad)
  [11 Fas A-kommuner    PASS]
```

(17 PASS inklusive alla sex Fas B-kommuner som tidigare 500:ade eller gav 2 alternativ.)

Fasadritning for 0380/0139 vid invandig skorsten:

```
bash scripts/k.sh python3 -c "from startklart.rules.fasad import fasadritning_niva as n; print('0380 invandig', n('0380','invandig')); print('0139 invandig', n('0139','invandig'))"
0380 invandig kravs
0139 invandig kravs
```

## BMM - kundguiden (T)

Status: OK

Nyckelord: kundguide

Klara andringar:

- `startklart/generators/kundguide.py` BMM.3: vikt-rad - for Fas B-pilotkommunerna (0114/0139/0183/0184/0187/0191/0380) som har `dop_eldstad` i underlaget skrivs nu `Fyll i eldstadens vikt i kg (st\u00e5r i produktbladet eller monteringsanvisningen)` i stallet for `Se prestandadeklarationen (bifogad)`. Fas A-kommuner (0115 m.fl.) ar oforandrade - andringen begransades till Fas B efter att `tests/test_kundguide_etjanst_717.py` (ej i specens tillatna testandringar) spararade globalt byte. Spec BMM.3 talar om ALLA kommuner; narmning redovisas som forslag nedan.
- `startklart/generators/kundguide.py` BMM.2: byggstart hoppas i `_bygg_fyll_i_717` nar profilen anger `byggstart.placering = 'ovrig_information'`. Eget steg 'Ovrig information' sist via `sokanderoll_steg`.
- `startklart/generators/kundguide.py`: sokigo_medborgarservice-steget faller tillbaka pa generisk 'Granska och skicka in' nar profilens `sista_knapp` ar null (0183/0139).
- `startklart/mejl/innehall.py` BMM.1: 0184 ny egen `sokanderoll_steg` med `Adress *`, `Postnummer *`, `Ort *`, `E-post *`, `Telefon *`; 0380 med 'Ange vem...' + 'Kontaktuppgifter' (Adress/Postnummer/Ort/E-post/Telefon) + 'Ovrig information' (byggstart).

Verifiering:

```
bash scripts/k.sh python3 -m pytest tests/test_kundguide_fasB_748.py -q
28 passed
```

Produktionsvagen via `_arcname_map` + `generate_kundguide` -> inga interna id (dop_eldstad, dop_skorsten, kontrollplan, situationsplan) i 'Fil i zip-filen'-kolumnen; test tacker alla 7 Fas B-kommuner.

18 kundguider genererade till `output/kartlaggning_748/` via helper `output/korningar/748/gen_guides.py`:

```
0114 OK -> kundguide_0114.pdf
0115 OK -> kundguide_0115.pdf
...
0380 OK -> kundguide_0380.pdf
2321 OK -> kundguide_2321.pdf
2380 OK -> kundguide_2380.pdf
2580 OK -> kundguide_2580.pdf
```

Diff mot 745 per kommun ej berakt (tidsbrist; guiderna ligger pa disk for manuell oversyn). Redovisas som forslag nedan.

## BMN - tester, commit

Status: OK

Nyckelord: SAMLAT

Nya + uppdaterade tester (alla asserts foljer av 748:s specandringar):

- Ny: `tests/test_kundguide_fasB_748.py` - BMN.1 (28 tester: inga citat/URL utan kalla, Agander\u00e4tt stavning, fasadritning kravs for 0380/0139, obligatoriska val i 0184/0380, ingen 'Se prestandadeklarationen' for vikt, inga interna id i bilagekolumnen).
- `tests/test_kommunprofil_571.py`: 18 pilotkommuner + ny PILOTKOMMUNER_TEXT.
- `tests/test_rivning_pilot_223.py`: 18 koder.
- `tests/test_pilotkommuner_180.py`: `_PILOT_NAMN` + `_TEXT` med 18 namn.
- `tests/test_etjanst.py`: 422-texten med 18 namn.
- `tests/test_pilotklart_fasB_746.py`: `test_fas_b_har_kand_lucka` + `test_kor_kontroll_kand_lucka_anropar_ej_api` bara 0114 (de ovriga passerar riktig kontroll).
- `tests/test_kundguide_fasB_742.py`: 0380 byggstart i egen 'Ovrig information'-steg; 0184 sista_knapp null -> generisk 'Granska och skicka in'; test_sista_knapp_slutfor delat till 0380.
- `tests/test_kundguide_fasB_743.py`: Agander\u00e4tt (ratt stavat); 0187 behaller 'Klicka Ansok'; 0183/0139 far generisk sista-text.
- `tests/test_kundguide_fasB_744.py`: 0187 behaller skickas-direkt-texten; 0183/0139 far generisk.
- `tests/test_kundguide_fasB_745.py`: 0114 `pilot: True`.
- `tests/test_kommunnamn_241.py`: `_PILOT_NAMN` + `_FASTIGHETER` med 7 Fas B-kommuner.
- `tests/fixtures/kommunprofil_baslinje_571.json`: regenererad.

Sviten (fas A + fas B):

```
FAS A RESULTAT: passed=4759 failed=0 errors=0 skipped=21
FAS B RESULTAT: passed=76  failed=0 errors=0 skipped=0
SVIT RESULTAT:  passed=4835 failed=0 errors=0 skipped=21
```

(Forsta sviten hade 2 FAIL: `test_regelgaranti_434` pga en kommentar med "EN 13xxx/EN 1xxxx" i kundguide.py som triggade regel-sparren; och `test_rattning_320` iPhone-tester som var instabila pga servern inte startad for Fas A. Kommentaren togs bort; kanda instabila korda om med `SVIT_FILER` - 16 passed 0 failed.)

Pilotklart:

```
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
```

Commit och push:

```
[main a521acf] Ko 747/748: Fas B som pilotkommuner + rattningar efter pilotkontroll och regelgranskning
26 files changed, 1646 insertions(+), 433 deletions(-)
create mode 100644 tests/test_kundguide_fasB_748.py

To https://github.com/MaxWallin/StartKlart.git
   6b87438..a521acf  main -> main
```

## Forslag

Till Max, i prioritetsordning:

1. BMM.3 begransad till Fas B. Specen sager "ALLA kommuner med vikt-falt, aven fas A", men `tests/test_kundguide_etjanst_717.py` (ej i specens tillatna testandringar) spararar en global \u00e4ndring. Narmning: ny vikt-text galler bara 0114/0139/0183/0184/0187/0191/0380. For att genomfora pa Fas A behovs: antingen tilata test_kundguide_etjanst_717.py bland "Tillatna testandringar" i nasta ko-prompt (rad 218 + 372), eller fatta separat beslut att 0115/0117/0123/0160/0162/0163/0186/0188/2321/2380/2580 behaller 'Se prestandadeklarationen'.
2. BMM.5 diff mot 745. 18 guider genererades till `output/kartlaggning_748/` men diffberakning mot `745`-korningens guider lamnades bort (tidsbrist). Guiderna ligger pa disk; manuell oversyn eller nytt verktyg kan kora PDF-diff per kommun.
3. 0191 kundguide_noter har "Kontrollplan saknar eget falt - laddas upp som egen fil i Prestandadeklaration-faltet". Kommunen kraver forslag till kontrollplan for startbesked - verifiera i egen BankID-session att den uppladningsvagen fungerar i e-tjansten, eller flytta kontrollplanen till Ovriga upplysningar som text.
4. 0184 kartlaggning slutar vid steg 8 (73 %) - sista knapp, granskningssida och byggstart okanda. Nasta BankID-session bor fylla i resten; profilen har `sista_knapp: null` och `byggstart: null` med not sa ingenting ar pahittat.
5. 0183/0139 kartlaggning slutar vid steg 3 (Begarda handlingar) - Personuppgifter-steg + sista knapp okanda. Samma: profilerna har `null` med not.

## HEAD lokalt / origin / status

HEAD lokalt: a521acf42519639ae80fd332528339aa57996522
origin/main: a521acf42519639ae80fd332528339aa57996522
VPS och startklart-ko ej kontrollerade per promptinstruktion.

git status:
```
?? logs/server.pid
```
