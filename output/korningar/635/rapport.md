# 635 - Plan 290 steg 2: skillnadsprofiler for de 11 + datadrivna tester

## AZA - kartlagg
Status: OK

Fore AZB: fore.json skrevs via nuvarande profil.py for 11 kommuner (1301 rader).

Identiska med _grund (kan strykas):

```
kommun | format | samlad_etikett | filtyper(= grund ["pdf"])
0115   | lika   | lika           | avviker (9 filtyper)
0117   | lika   | lika           | avviker (9 filtyper)
0123   | lika   | lika           | avviker (9 filtyper)
0160   | lika   | lika           | avviker (9 filtyper)
0162   | lika   | lika           | avviker (9 filtyper)
0163   | lika   | lika           | avviker (6 filtyper)
0186   | lika   | lika           | avviker (9 filtyper)
0188   | lika   | lika           | avviker (9 filtyper)
2321   | lika   | lika           | lika (["pdf"])
2380   | lika   | lika           | avviker (9 filtyper)
2580   | lika   | lika           | lika (["pdf"])
```

Nivaer per kommun (filen):

```
0115=3 0117=3 0123=2 0160=3 0162=3 0163=2 0186=2 0188=3 2321=2 2380=2 2580=2
```

Forvantat per spec: 0160/0188/0115/0117/0162=3; 0123/0163/0186/2380/2580/2321=2. Matchar.

Avvikelser per kommun (rubrik, lage, skala, inskicksvag, tillagg): behalls i falt-arrayerna som ar unika per kommun (tilhandel pa falt-niva). Andringsslag: `tillagg` (nya falt vs grund), `borttag` (saknade falt vs grund), `rubrik` (annan etikett), `lage` (annan lage), `skala` (annan skalor-lista), `inskicksvag` (byggr.json/blankett, oforandrat i detta steg).

## AZB - skriv om
Status: OK

profil.py utokades minimalt: `las_profil(kod)` slar nu ihop kommunens avvikelser med `_grund.json` via befintliga `slaihop`/`_deep_merge`. Ny hjalpare `las_rad(kod)` for rak laddning utan merge.

Borttaget fran varje kommunfil (identiskt med grund, aterfas via merge):
- `eldstad.bilagor.format` (= "separata") - alla 11
- `eldstad.bilagor.samlad_etikett` (= null) - alla 11
- `eldstad.bilagor.filtyper` (= ["pdf"]) - 2321 och 2580

Varje avvikelse har kalla: `_meta.kalla`, `eldstad.bilagor.kalla`, `eldstad.dop_skorsten.kalla`, `eldstad.fasad_kalla`. Inga 'saknas'-varden behovde infogas.

Tabell kommun / rader fore / efter / antal avvikelser / niva:

```
| kod  | fore | efter | avvikelser | niva |
|------|------|-------|------------|------|
| 0115 | 111  | 109   | 128        | 3    |
| 0117 | 115  | 113   | 139        | 3    |
| 0123 | 116  | 114   | 128        | 2    |
| 0160 | 144  | 142   | 174        | 3    |
| 0162 | 117  | 115   | 137        | 3    |
| 0163 | 110  | 108   | 124        | 2    |
| 0186 | 130  | 128   | 147        | 2    |
| 0188 | 118  | 116   | 135        | 3    |
| 2321 | 108  | 103   | 119        | 2    |
| 2380 | 129  | 127   | 150        | 2    |
| 2580 | 102  | 97    | 115        | 2    |
```

Sanity-check efter omskrivning: `las_profil` for alla 11 == fore.json.

```
OK 0115
OK 0117
OK 0123
OK 0160
OK 0162
OK 0163
OK 0186
OK 0188
OK 2321
OK 2380
OK 2580
TOTALT OK
```

## AZC - datadrivna tester
Status: OK

Ny fil `tests/test_skillnadsprofiler_635.py` (99 rader): `test_1_merge_ger_samma_som_fore`, `test_2_kommunlista_ur_filerna`, `test_2_nivaer_ur_filerna`, `test_3_varje_avvikelse_har_kalla`. Ingen hardkodad kommunlista utanfor forvantat-kontroll; koder laddas via `os.listdir`.

pytest-slutrad:

```
tests/test_skillnadsprofiler_635.py ....                                 [  3%]
tests/test_grundprofil_620.py ......                                     [  9%]
tests/test_kommunprofil_571.py ....                                      [ 12%]
tests/test_kommunprofil_2321_615.py ....................                 [ 31%]
tests/test_kommunprofil_2380_595.py ......s........s                     [ 45%]
tests/test_kommunprofil_2580_596.py .................                    [ 61%]
tests/test_kundguide_j2.py ...................................           [ 93%]
tests/test_skydd_632.py .......                                          [100%]
================== 107 passed, 2 skipped, 1 warning in 15.20s ==================
```

Hela sviten kordes inte. test_kommunprofil_571 (baslinjen) gron utan andring.

Playwright-slutrad: EJ KÖRD (ingick ej i det kravda testurvalet).

## AZD - avslut
Status: OK

Commits (en for AZB, en for testerna):

```
e6608cc 635 AZB: slimmade kommunprofiler + fore-fixture
1e23d79 635 AZC: datadrivet test for skillnadsprofiler
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   3666e6e..1e23d79  main -> main
```

HEAD main: `1e23d79627cef21e17ae866735f5b215a6f0e5f6`
origin/main: `1e23d79627cef21e17ae866735f5b215a6f0e5f6`
git branch --show-current: `main`
VPS: ej kontrollerad

## Forslag

- Nasta steg i plan 290 (steg 3?): slimma yttrligare genom att identifiera gemensamma falt-mallar (t.ex. "situationsplan + skalor=[400,500,1000]") i grund och lata kommunens falt-array bara innehalla overrides via id-matchning (krver arraymerge i profil.py — stort ingrepp, berakna nyttan fore).
- Utoka `test_3_varje_avvikelse_har_kalla` till att inventera varje scalar-deviation separat (t.ex. koppla 'kundguide_noter' till en explicit kalla istallet for att _meta.kalla racker).
- Fore-fixturen `output/korningar/635/fore.json` ar nu en baslinje som speglar sammanslagen profil — vid framtida grund-andringar bor den regenereras och sparas tillsammans med rapport, eller flyttas in under `tests/fixtures/` om spec tillater.

SAMLAT
