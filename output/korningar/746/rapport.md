# Avslutsrapport session 746

Pilotkontrollen (scripts/pilotklart.py MATRIS) utvidgad till Fas B. Testverktyg, ingen deploy, ingen produktionskontakt, inga mejl.

## BMF - MATRIS (Status: OK)

Nyckelord: MATRIS. Fas B-kommunerna (0184, 0380, 0183, 0139, 0187, 0191, 0114) laggs i `scripts/pilotklart.py::MATRIS` med detaljkrav HAMTADE ur `startklart/data/kommuner/<kod>.json` och `output/spec/kartlaggning_<kod>_2026-12-01.md`. Varje entry har:

- `namn`, `url`, `plattform` (sokigo_byggr | sokigo_medborgarservice | open_eplatform)
- `etjanst_falt_med_id` (antal matchar profilens etjanst_svar: falt + byggnadstyp + fasadfraga + fritext_falt)
- `fasad_rokkanal_typer`, `fasad_paverkas_invandig` (Nej dar fasadfraga finns, None annars)
- `bilagor_format='separata'`, `bilagor_n_falt`, `bilagor_falt_rubriker`, `bilagor_kravs_ids`
- `sista_knapp` (Slutfor | Ansok | Ga till signering | null)
- `byggstart` (dict med etikett/tvingande/format eller null)
- `eldstadsfalt` (True for 0184/0380/0114; False for 0183/0139/0187/0191)
- `kand_lucka` med motivering

```
0184 Solna             bilagor_n_falt=8  plattform=sokigo_byggr           sista_knapp=Slutfor  eldstadsfalt=True
0380 Uppsala           bilagor_n_falt=7  plattform=sokigo_byggr           sista_knapp=Slutfor  eldstadsfalt=True  byggstart=tvingande
0183 Sundbyberg        bilagor_n_falt=8  plattform=sokigo_medborgarservice sista_knapp=Ansok   eldstadsfalt=False
0139 Upplands-Bro      bilagor_n_falt=10 plattform=sokigo_medborgarservice sista_knapp=Ansok   eldstadsfalt=False
0187 Vaxholm           bilagor_n_falt=9  plattform=sokigo_medborgarservice sista_knapp=Ansok   eldstadsfalt=False
0191 Sigtuna           bilagor_n_falt=5  plattform=open_eplatform          sista_knapp=Ga till signering  eldstadsfalt=False
0114 Upplands Vasby    bilagor_n_falt=7  plattform=sokigo_byggr           sista_knapp=Slutfor  eldstadsfalt=True  kand_lucka=ritningsgap
```

0114 markerad kand_lucka pga ritning (sektionsritning + gavelfasad genereras ej). Ovriga sex markerade kand_lucka pga pilot=False -> API 422. `profil_kommuner()` behaller alla 18 profiler.

## BMG - korning (Status: OK)

Nyckelord: PASS. `python3 scripts/pilotklart.py --ut output/korningar/746/pilotklart` kord lokalt, mock-LM, inget mot produktion. Totalt 11/18 PASS, 0 FAIL, 7 KAND LUCKA.

```
  checkmark 0160 (Taby) LAHALL 12:9 [PASS]
  checkmark 0188 (Norrtalje) MARUM 8:32 [PASS]
  checkmark 0162 (Danderyd) MENJA 6 [PASS]
  checkmark 0117 (Osteraker) MARGRETELUND 13:4 [PASS]
  checkmark 0115 (Vallentuna) HACKSTA 1:14 [PASS]
  checkmark 0163 (Sollentuna) EREMITEN 20 [PASS]
  checkmark 0123 (Jarfalla) VIKSJO 5:43 [PASS]
  checkmark 0186 (Lidingo) JARVEN 3 [PASS]
  checkmark 2380 (Ostersund) MASEN 6 [PASS]
  checkmark 2580 (Lulea) ERSNAS 18:22 [PASS]
  checkmark 2321 (Are) LIEN 3:18 [PASS]
  ~ 0191 (Sigtuna) SJUDARGARDEN 1:102 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 744)
  ~ 0139 (Upplands-Bro) FINNSTA 1:232 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 743)
  ~ 0184 (Solna) PRASTKRAGEN 2 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 742)
  ~ 0183 (Sundbyberg) LOVSANGAREN 6 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 743)
  ~ 0114 (Upplands Vasby) GRIMSTA 26:6 [KAND LUCKA]
      sektionsritning och gavelfasad genereras ej av StartKlart (ritningsgap, kartlaggning_0114 2026-12-01); ej i pilot (session 745)
  ~ 0187 (Vaxholm) SKARPO 1:86 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 743)
  ~ 0380 (Uppsala) STORVRETA 56:2 [KAND LUCKA]
      ej i pilot (pilot=False); profil + bilagor kartlagda 2026-12-01 (session 742)

Totalt: 11/18 PASS, 0 FAIL, 7 KAND LUCKA
```

Rapport och PDF skrivna till `output/korningar/746/pilotklart/rapport.txt` och `kontroll.pdf`.

## BMH - tester, commit (Status: OK)

Nyckelord: SAMLAT.

### Riktat test_pilotklart*

```
.............................................                            [100%]
45 passed, 1 warning in 9.69s
```

### Svit 746 (forsta korning)

```
SVIT RESULTAT: passed=4807 failed=2 errors=0 skipped=21
```

De tva FAIL ar kanda instabila Playwright-tester (test_ag2_kundflode_pilotruta_pa_alla_fyra_steg + test_iphone_oinzoomat_mitt_ingen_overlap), inte relaterade till 746.

### Svit 746 (omkorning med SVIT_FILER for kanda instabila)

```
SVIT RESULTAT: passed=10 failed=0 errors=0 skipped=0
```

Bada tester passerade pa omkorning.

### Commit

```
[main 6b87438] Ko 746: pilotkontrollen omfattar Fas B
 3 files changed, 358 insertions(+), 6 deletions(-)
 create mode 100644 tests/test_pilotklart_fasB_746.py
To https://github.com/MaxWallin/StartKlart.git
   35d528c..6b87438  main -> main
```

Ingen deploy.

## Forslag

- Nar bolaget bildas och OMBUDSMODELL=startklart aktiveras, satt `pilot=True` i de sex Fas B-profilerna (0184, 0380, 0183, 0139, 0187, 0191). Pilotkontrollen kommer da att gora riktiga /api/generate/eldstad-anrop; `kand_lucka` kan tas bort for dessa sex. MATRIS-entryn har exakta vardena fran kartlaggningen redan pa plats.
- 0114 forblir kand_lucka tills sektionsritning och gavelfasad genereras (ritmotor-utvidgning, stor andring).
- Overvag en separat spec som gor pilotkommun-switchen (pilot flip + regressionstillegg); da kommer MATRIS-korningen direkt validera profilerna mot API-svaret.

## HEAD / origin / git status

```
HEAD lokalt:  6b8743824531e9b8b0424e1027ecdf8a5915db7d
origin/main:  6b8743824531e9b8b0424e1027ecdf8a5915db7d
git status:   Branch main up to date with origin/main. Untracked: logs/server.pid.
```

VPS och startklart-ko ej kontrollerade (specen tillater inte).
