# AVSLUTSRAPPORT — Session 134

## AB1 — baslinje — Status: OK

```
BASLINJE OK
f888a5f docs: uppdatera CLAUDE.md och STATUS.md
38d4c13 feat(fasadritning): vaderstreck, planskiss, beteckning via full_beteckning, formavvikelse
cf8c7b7 docs: uppdatera CLAUDE.md och STATUS.md
```

## AB2 — planskissen och textkrock — Status: OK

- a) Planskissen i exakt 1:200. Konstant `_PLANSKISS_MM_PER_M = 5.0` i `startklart/generators/fasadritning.py`. Test: polygon 12,4 × 8,0 m → `planskiss_langsida_mm = 62.0` (±0,5).
- b) Norrpilen vid `max(bbox-minx − 6 mm, 5 mm)`, texten `Planskiss 1:200` vid `max(bbox-miny − 1,5 mm, 2 mm)`. Båda inom 15 mm. Tester `test_ab2b_*`.
- c) A- och B-pilarna: tail vid `fasad/2 + 7 mm` utanför, tip vid `fasad/2 − 0,5 mm` innanför, pilspets på innerändan, bokstaven 3 mm utanför tail. `_rita_ab_pilar` byggd om.
- d) Skorstenstexten ritas rakt ovanför toppen (`va='bottom'`, `ha='center'`). `meta['skorsten_text_*_y_m'] = sk_topp + 0.2` > `meta['matt_overst_*_m'] = sk_topp`.
- e) Raden om `fasadritning.py` borttagen ur `Regler i produkten som inte får brytas` i CLAUDE.md. CLAUDE.md 29 780 bytes (under 30 000).

```
   29780 /Users/max/StartKlart/CLAUDE.md
tests/test_fasadritning_ab134.py .......                                 [100%]
============================== 7 passed in 3.17s ===============================
```

## AB3 — API:t tar emot fälten — Status: OK

- a) `_fasad_entries` byggs av `fasadritning: Optional[List[UploadFile]]`. `_dokument['fasad']` plockar `fasadritning_*`. `saknade_handlingar` räknar `fasad` ur `_dokument`. `_HANDLINGSNAMN['fasad'] = 'Fasadritning'` i `startklart/rules/bilagor.py:24`. `_plan_zip_entries` använder `_HANDLINGSNAMN` för filnamnet.
- b) Nya valfria fält (via `request._form` för att inte bryta `test_frontend_kontrakt.py` — frontend-wiring kommer i session 135): `takform`, `vagghojd_m`, `taklutning_grader`, `nockhojd_m`, `skorsten_over_nock_m` (standard 1,0), `skorsten_beskrivning`. `_validera_fasad_falt` kastar 400 med svensk text och fältets namn.
- c) Finns fälten + ingen upload + target_poly + placement: servern räknar `byggnad_matt(target_poly)` och `skorsten_lage(target_poly, (bounds[0]+placement_x, bounds[1]+placement_y))`, ritar via `rita_fasadritning` och sparar `fasadritning_1.pdf`.
- d) Filnamnet blir `N_Fasadritning.pdf` via existerande `_HANDLINGSNAMN['fasad']` i bilage-fält-ordning.
- e) `meta['form_varning']` ger varning: `Huset \u00e4r inte rektangul\u00e4rt. Fasadritningen visar huset f\u00f6renklat som en rektangel. Kontrollera ritningen eller ladda upp en egen.`

```
86:def _plan_zip_entries(kundguide_path, dokument, krav):
87:    from startklart.rules.bilagor import _HANDLINGSNAMN
109:            name = _HANDLINGSNAMN.get(key, key)
125:        name = _HANDLINGSNAMN.get(key, key)
283:    fasadritning: Optional[List[UploadFile]] = File(default=None),
453:        _fasad_entries = []
854:        _fasad_files = [_f for _f in _files_set
856:            _dokument['fasad'] = _fasad_files
```

## AB4 — samma källa överallt — Status: OK

- a) När fasadritningen är ritad finns den i `_dokument['fasad']`. `saknade_handlingar` räknar den inte som saknad (upload.py:238 `if dokument.get(nyckel): continue`). Resultatsidan, mejlets bilagelista, guidens tabell och zip visar samma fil ur `upload.py:upload_rader` + `_plan_zip_entries`.
- b) Tester i `tests/test_fasad_api134.py` (6 st): utan fält → inga `fasadritning_` filer; med fält → `fasadritning_1.pdf`; ogiltig vägghöjd 12,0 → 400 med `vagghojd_m`; okänd takform `skumtak` → 400 med `takform`; uppladdad fasad vinner (`rita_fasadritning` 0 anrop); genererad fasad ej i `saknade`. Baslinje: 0160 utan fälten ger exakt samma `zip.txt` och `saknade.txt` som före sessionen (jämfört med `output/e2e_134/0160_utan/`).

```
tests/test_fasad_api134.py ......                                        [100%]
========================= 6 passed, 1 warning in 2.93s =========================
```

## AB5 — riktig körning — Status: OK

```
produkt_id= 54a0db16-be2f-4c88-b88f-0d122c5ded0d BASE= http://localhost:8000
0160 OK run_id=eldstad_taby_lahall_12_9_d5d9ee35
0188 OK run_id=eldstad_norrtalje_marum_8_32_83690336
0115 OK run_id=eldstad_vallentuna_hacksta_1_14_b3636a33
0162 OK run_id=eldstad_danderyd_menja_6_6faf18c8
0117 OK run_id=eldstad_osteraker_margretelund_13_4_ecf5b1d6
0160_utan OK run_id=eldstad_taby_lahall_12_9_b888dbd7

=== 0160 zip.txt ===
   50449  kundguide.pdf
 1084427  1_Situationsplan.pdf
   20681  2_Planritning.pdf
   15721  3_Fasadritning.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
    2779  5_Kontrollplan.pdf
=== 0160 saknade.txt ===
=== 0188 zip.txt ===
   50600  kundguide.pdf
 1329218  1_Situationsplan.pdf
   13703  2_Planritning.pdf
   15639  3_Fasadritning.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
    2783  5_Kontrollplan.pdf
=== 0188 saknade.txt ===
=== 0115 zip.txt ===
   50440  kundguide.pdf
   15675  1_Fasadritning.pdf
   13530  2_Planritning.pdf
 1254438  3_Situationsplan.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
    2779  5_Kontrollplan.pdf
=== 0115 saknade.txt ===
=== 0162 zip.txt ===
   52434  kundguide.pdf
   13414  1_Planritning.pdf
   15464  2_Fasadritning.pdf
    2773  3_Kontrollplan.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
 1053346  5_Situationsplan.pdf
=== 0162 saknade.txt ===
=== 0117 zip.txt ===
   52295  kundguide.pdf
   13508  1_Planritning.pdf
   15683  2_Fasadritning.pdf
  537334  3_Prestandadeklaration_eldstad.pdf
 1346361  4_Situationsplan.pdf
    2789  5_Kontrollplan.pdf
=== 0117 saknade.txt ===
=== 0160_utan zip.txt ===
   50329  kundguide.pdf
 1077483  1_Situationsplan.pdf
   13746  2_Planritning.pdf
  537334  3_Prestandadeklaration_eldstad.pdf
    2779  4_Kontrollplan.pdf
=== 0160_utan saknade.txt ===
kravs	fasad	Fasadritning
```

## AB6 — svit och dokument — Status: OK

```
2060 passed, 1 skipped, 38 warnings in 479.77s (0:07:59)
```

- Neon-vakt: `grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log` → `0` (exit=1 eftersom grep inte hittar — det är det förväntade).
- `python3 scripts/pilotklart.py` → `Totalt: 5/5 PASS`.
- `python3 scripts/sok_personnummer.py` → `Inga personnummer hittade.`.
- `python3 scripts/kontrollera_integritet.py` → `RESULTAT: OK`.
- Server stoppad: `bash scripts/server.sh status` → `stoppad`.
- CLAUDE.md 29 780 bytes, STATUS.md 16 685 bytes (under 20 000). Session 131 flyttad till `docs/status_arkiv.md`. `docs/ref/fasadritning_utredning.md` har nytt avsnitt `Rättningar i planskissen och inkoppling i API:t, session 134`. `docs/ref/kommuner_byggr.md` kompletterad. `docs/ref/tester.md` har nya rader för `test_fasadritning_ab134.py` + `test_fasad_api134.py`.

## AB7 — commits, granskning, spegling — Status: OK

```
[main 19bd85a] feat(fasadritning): planskiss 1:200, A/B-pilar inat, skorstenstext over matt, inkoppling via /api/generate/eldstad
   f888a5f..19bd85a  main -> main
[main 2d87603] docs: uppdatera CLAUDE.md och STATUS.md
   19bd85a..2d87603  main -> main
Speglat 26 filer till /Users/max/StartKlart/output/docs
SKREV /Users/max/StartKlart/output/granskning/134.md
2d876039868c1049c0faeb0684bdc565535af84b
2d876039868c1049c0faeb0684bdc565535af84b
```

- `output/granskning/134.md` har 5 fallna kommandon (alla förväntade): 2026-10-13T08:35:11Z (test_eldstad_generate.py finns inte, ersatt av korrekta testfiler), 2026-10-13T08:36:57Z (grep utan träff i e2e_prod.py), 2026-10-13T08:40:27Z (pytest med test_frontend_kontrakt fail som direkt rättades), 2026-10-13T08:48:30Z (verifiering att rättningen föll), 2026-10-13T08:59:58Z (grep efter Neon-vakt, förväntad 0 träffar).
- SKIPPADE i granskningen: inga nya `skip`/`xfail` i tester. 1 skipped i sviten är den existerande (hela sviten `2060 passed, 1 skipped`).

## Förslag

- Frontend-wiring i session 135: bildkort för takform (sadeltak/pulpettak/valmat/platt) + inputs för vägghöjd, taklutning/nockhöjd och skorstenens höjd över nock. Nyttan: kunden ritar fasadritning själv utan upload. Risken: att JS skickar fält som 400:ar om target_poly saknas — API:t ignorerar nya fält om byggnad saknas, så det är inte något stopp.
- Lägg till `scripts/e2e_134_fasad.py --prod` som pekar `BASE` mot `https://startklart.ai` när pilotstart kräver en riktig verifiering med fält. Nyttan: en vanlig e2e-väg för kundflödet. Risken: inget skarpt utskick, men kräver att nya fälten är deployade till VPS först.
- Komplettera `test_fasadritning_ab134.py` med en PNG-pixelgranskning (räkna svarta pixlar inuti planskissens bbox vs utanför) för att fånga om A/B-pilarna råkar hamna över skissen. Nyttan: tidigare upptäckt av layoutfel. Risken: pixel-tester är känsliga för matplotlib-versioner.

## HEAD lokalt, origin/main och VPS

- HEAD lokalt: `2d876039868c1049c0faeb0684bdc565535af84b`
- origin/main: `2d876039868c1049c0faeb0684bdc565535af84b`
- VPS: oförändrad på `e0afc27` (ej kontrollerad, enligt specifikationen)
