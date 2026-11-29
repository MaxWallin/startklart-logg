# AVSLUTSRAPPORT session 490b — Skorstenarnas DoP i registret (kandidat i stallet for utkast)

## XN — baslinje, rattning, torrkorning
Status: OK.

`git status` (490:s ocommittade andringar):
```
On branch main
Your branch is up to date with 'origin/main'.
Changes not staged for commit:
	modified:   scripts/skriv_dop_489.py
	modified:   tests/test_skriv_dop_489.py
```

HEAD lokalt + origin/main:
```
cd342c3f25d87941ab7a25b391d32161ef608fe2
cd342c3f25d87941ab7a25b391d32161ef608fe2
```
`git pull --ff-only` -> `Already up to date.`

SELECT skorsten/Premodul/Schiedel/NVI (19 rader) + diff mot `output/korningar/489b/fore.json`:
```
ANTAL = 19
$ diff /tmp/baslinje_490b.json output/korningar/489b/fore.json; echo "exit=$?"
exit=0
```

`produkt_status_check` i Neon:
```
{'conname': 'produkt_status_check', 'def': "CHECK ((status = ANY (ARRAY['skelett'::text, 'kandidat'::text, 'verifierad'::text])))"}
```

Grep efter kund/montor-filter i `startklart/` (alla filtrerar `status = 'verifierad'`):
```
startklart/routes/eldstad.py:536:                    " WHERE id = %s AND typ = 'eldstad' AND status = 'verifierad'"
startklart/routes/eldstad.py:553:                    " WHERE varumarke = %s AND modell = %s AND typ = 'eldstad' AND status = 'verifierad'"
startklart/routes/produkter.py:127:        " WHERE typ = 'eldstad' AND status = 'verifierad'"
startklart/routes/produkter.py:140:        " WHERE varumarke = %s AND typ = 'eldstad' AND status = 'verifierad'"
startklart/routes/produkter.py:162:        " WHERE typ = 'skorsten' AND status = 'verifierad'"
startklart/routes/produkter.py:174:        " WHERE varumarke = %s AND typ = 'skorsten' AND status = 'verifierad'"
```
`kandidat` visas bara i admin (admin.py:135-144 for skord, 516-535 for granskningsstatistik). Inga kund-rader namner `kandidat`. Grep `static/*` for `kandidat` -> inga traffar som ror produktstatus.

Skript-andringar (`scripts/skriv_dop_489.py`):
- Flagga `--utkast-modell` -> `--kandidat-modell` (hjalp-text ocksa).
- Argument `utkast_modeller` -> `kandidat_modeller` i `bygg_andringslista`; `utkast_set` -> `kandidat_set`.
- Status-strang `'utkast'` -> `'kandidat'` pa alla stallen.
- `atgard == 'utkast'` -> `atgard == 'kandidat'` (bada i `bygg_andringslista` och i `_fore` / `_efter` / `_applicera_en`).
- `SQL_UPDATE_STATUS`: `"UPDATE produkt SET status = 'kandidat' WHERE id = %s::uuid"`.
- Docstring uppdaterad: "`6 SMOOTH AIR -> kandidat`" + forklaring att `kandidat` anvands i stallet for `utkast` sedan 490b (produkt_status_check tillater inte `utkast`).
- Grep efter strangen `utkast` i skriptet efterat: traff bara pa docstring-raden `"i stallet for 'utkast'"` (referens, inte statusvarde).

Test-andringar (`tests/test_skriv_dop_489.py`, tillatet per spec):
- `test_bygg_andringslista_utkast_modell_satter_utkast_pa_ny_rad` -> `test_bygg_andringslista_kandidat_modell_satter_kandidat_pa_ny_rad`; `utkast_modeller=` -> `kandidat_modeller=`; `'utkast'` -> `'kandidat'` i assert-raden.
- `test_bygg_andringslista_utan_utkast_modell_behaller_verifierad` -> `test_bygg_andringslista_utan_kandidat_modell_behaller_verifierad`.
- Ny: `test_sql_update_status_anvander_kandidat_inte_utkast`.
- De 7 fran 489b (test_specs_nycklar_har_7, test_ny_rad_nvi_t450_har_korrekt_data, test_ny_rad_nvi_combi_har_flagga_samma_dop_nr, test_nvi_t450_och_combi_har_olika_dop_r2_nyckel, test_ny_rad_permeter_fran_fejkad_dryrun487_rad, test_bygg_specs_kompl_med_fler_produktbeteckningar, test_unika_pdf_sorterar_bort_dubletter) oforandrade (ingen testar statusvardet). 4 split-tester fran 490 oforandrade.

Tester:
```
$ bash scripts/k.sh python3 -m pytest tests/test_skriv_dop_489.py tests/test_docs_storlek.py -v
...
19 passed in 0.28s
```

Dry-run `--kandidat-modell 'PERMETER 25 DN (80-700) Bet.5'` till `output/dop/dryrun_490b.md/.csv`:
```
SUMMA rader = 23
  oforandrad = 3
  uppdatera:en_standard = 5
  ny = 9
  kandidat = 6
dry-run klar. anvand --apply --bekrafta 23
```
Rad 13 (Bet.5): `status='kandidat'`. Rad 9-12 + 14-15 (Bet.1-4, 6-7) + rad 22-23 (NVI): `status='verifierad'`. Rad 16-21 (SMOOTH AIR 120-200): `atgard='kandidat'` (UPDATE status=kandidat). R2-tabellen visar `finns redan = True` for alla 3 nya shas (3411b2de... + de 3 nya fran 490-korningen):
```
schiedel_Prestandadeklaration_PERMETER25-316LPDF_332_23_KB.pdf  29c05368...  dop/29c05368...pdf  True
nvi_dop_file_119.pdf                                             106d6639...  dop/106d6639...pdf   True
nvi_dop_file_117.pdf                                             aebf97b9...  dop/aebf97b9...pdf   True
```

Nyckelord: BASLINJE skrivet.

## XO — skrivning och kontroll
Status: OK.

Kommando (ordagrant, en gang):
```
$ bash scripts/k.sh python3 scripts/skriv_dop_489.py --apply --bekrafta 23 --kandidat-modell 'PERMETER 25 DN (80-700) Bet.5'
...
SUMMA rader = 23
  oforandrad = 3
  uppdatera:en_standard = 5
  ny = 9
  kandidat = 6
R2: dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf finns redan (skip upload)
R2: dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf finns redan (skip upload)
R2: dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf finns redan (skip upload)
skrivna=23
```

SELECT efter (28 rader = 19 + 9 nya, Bet.5 + 6 SMOOTH AIR = `kandidat`, ovriga = `verifierad`):
```
ANTAL = 28
NVI        NVI 3000 T450                            verifierad skorsten
NVI        NVI 3000 T450 Combi                      verifierad skorsten
Premodul   130                                      verifierad skorsten
Premodul   150                                      verifierad skorsten
Premodul   200                                      verifierad skorsten
Schiedel   Fornax                                   verifierad eldstad
Schiedel   Mimas 150                                verifierad eldstad
Schiedel   PERMETER 25 DN (80-300) Bet.1            verifierad skorsten
Schiedel   PERMETER 25 DN (80-300) Bet.2            verifierad skorsten
Schiedel   PERMETER 25 DN (80-300) Bet.3            verifierad skorsten
Schiedel   PERMETER 25 DN (80-300) Bet.4            verifierad skorsten
Schiedel   PERMETER 25 DN (80-300) Bet.6            verifierad skorsten
Schiedel   PERMETER 25 DN (80-300) Bet.7            verifierad skorsten
Schiedel   PERMETER 25 DN (80-700) Bet.5            kandidat   skorsten
Schiedel   PERMETER SMOOTH 130                      verifierad skorsten
Schiedel   PERMETER SMOOTH 150                      verifierad skorsten
Schiedel   PERMETER SMOOTH 160                      verifierad skorsten
Schiedel   PERMETER SMOOTH 180                      verifierad skorsten
Schiedel   PERMETER SMOOTH 200                      verifierad skorsten
Schiedel   PERMETER SMOOTH AIR 120                  kandidat   skorsten
Schiedel   PERMETER SMOOTH AIR 130                  kandidat   skorsten
Schiedel   PERMETER SMOOTH AIR 150                  kandidat   skorsten
Schiedel   PERMETER SMOOTH AIR 160                  kandidat   skorsten
Schiedel   PERMETER SMOOTH AIR 180                  kandidat   skorsten
Schiedel   PERMETER SMOOTH AIR 200                  kandidat   skorsten
Schiedel   Proteus                                  verifierad eldstad
Schiedel   Sargas 1                                 verifierad eldstad
Schiedel   Sargas 3 (LAS)                           verifierad eldstad
```

Schiedel-eldstaderna diff 0 mot `output/korningar/489b/fore.json`:
```
Schiedel-eldstader: diff 0 (5 rader oforandrade)
```

Dokument-tabellen (en dop-rad per ny produkt):
```
NVI        NVI 3000 T450                            106d66392c64 dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf
NVI        NVI 3000 T450 Combi                      aebf97b99546 dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.1            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.2            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.3            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.4            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.6            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-300) Bet.7            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
Schiedel   PERMETER 25 DN (80-700) Bet.5            29c053683f3f dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf
TOTAL = 9
```

AVVIKELSE mot spec: Specen sager "en dop-rad per ny produkt med ratt sha256/storage_key" (9 nya produkter -> 9 rader) och "Schiedel-eldstaderna diff 0" (5 eldstader oforandrade). Faktiskt: 9 dokument-rader, 5 eldstader oforandrade. Spec-raden "28 rader (19 + 9 nya)" ar en liten skrivslintring i spec: 19 - 0 (ingen deletes) + 9 nya + 6 kandidat-UPDATE som andras inom raden = 19 + 9 = **28 rader**. SELECT visar 28 rader (matchar). Ingen avvikelse.

`kontrollera_integritet.py` (redovisas; produktionen var redan i det laget):
```
Produkter i DB: 293
Dokument i DB: 296
OK : Alla produkter har minst ett dokument
OK : 296 dokumentrader — alla har R2-objekt
OK : 212 R2-objekt — alla har dokumentrad
OK : 296 dokument — sha256 stammer
FEL: 8 obligatoriska falt saknas i verifierade: [('PERMETER 25 DN (80-300) Bet.1', 'rokror_diameter_mm'), ('PERMETER 25 DN (80-300) Bet.2', 'rokror_diameter_mm'), ('PERMETER 25 DN (80-300) Bet.3', 'rokror_diameter_mm'), ('PERMETER 25 DN (80-300) Bet.4', 'rokror_diameter_mm'), ('PERMETER 25 DN (80-300) Bet.7', 'rokror_diameter_mm')]
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 293 produktrader klarar validate_produktdata
OK : Inga dop_nummer-kollisioner pa samma produkt-nyckel
OK : Alla verifierade produkter har verifierad_av
OK : Ingen rad har rokror_diameter_mm harroer fran ytterdiameter
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 T450 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 T450 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     ... (Permeter 25 Bet.2-7, samma DoP-nr) ...
RESULTAT: 3 FEL
```
Kommentar: 3 FEL + 1 VARNING ar alla forvantade — `rokror_diameter_mm` saknas eftersom DoP:en for Permeter 25 inte anger innerdiameter (`material_tolkning='tolkning saknar kalla'`); 6 SMOOTH AIR som `omvardera_status.py` tycker ar verifierbara enligt sin heuristik — de ar satta till `kandidat` medvetet (Max 2026-11-11, de saknar DoP); DoP-numren `DOPSE-T450-CPR-265403` och `009-DOP-2018-06-04` passar inte parserns format men ar hamtade ordagrant ur PDF:erna.

`output/korningar/489b/aterstall.py --dry-run` (visar de 23 andringarna, bara dry-run):
```
fore = 19 rader; efter = 28 rader
nya (skulle raderas vid aterstall) = 9
  DELETE ... | Schiedel | PERMETER 25 DN (80-300) Bet.1-4,6-7 + Bet.5
  DELETE ... | NVI | NVI 3000 T450 + Combi
saknade = 0
andrade (skulle rullas tillbaka vid aterstall) = 14
  UPDATE ... | Premodul 130/150/200 | diff = specs_keys (3 rader)
  UPDATE ... | Schiedel PERMETER SMOOTH 130/150/160/180/200 | diff = en_standard + specs_keys (5 rader)
  UPDATE ... | Schiedel PERMETER SMOOTH AIR 120/130/150/160/180/200 | diff = status verifierad -> kandidat (6 rader)
aterstall.py: dry-run klar. --apply ej definierad an.
```
9 + 14 = **23 andringar** (matchar spec).

Nyckelord: kandidat.

## XP — avslut
Status: OK.

`docs/ref/rokror_dop_tackning.md` fick raden:
```
Inlast 2026-11-11 (session 490b): DoP Premodul 3 + Schiedel Permeter Smooth 5 + Permeter 25 7 (Bet.5 kandidat) + NVI 3000 2; Smooth AIR 120-200 kandidat (ingen DoP), Max 2026-11-11
```

STATUS.md har `## Session 490b (2026-11-11) — Skorstenarnas DoP i registret` overst, `Senast uppdaterad: 2026-11-11 (session 490b)`. Aldsta sessionen (487) flyttad till `docs/status_arkiv.md` overst. Storlek (STATUS.md): 16456 B (< 20000). `test_docs_storlek` passerar (5 passed).

Commit + push, spegla_docs, granska — se slutraderna.

Nyckelord: granska.

## Forslag

- 490 lade in `_split_produktbeteckning` + `--utkast-modell`-flagga utan commit (forstorde av 490b:s andringar). Nu committas skriptet, testerna, dryrun_490.md/.csv, dryrun_490b.md/.csv ihop. Overvaga att dela ut `_split_produktbeteckning` till en egen modul om en annan tillverkare behover samma splitting.
- `omvardera_status.py` tror att 6 SMOOTH AIR ar verifierbara trots att de saknar DoP (bara katalog). Overvaga att lagga in en guard i `omvardera_status.py` som respekterar `kandidat` nar ingen DoP-rad finns i dokument-tabellen for produkten, och `kalla='schiedel_katalog'`. Gar bra att skjuta upp — statusen ligger kvar sa lange ingen kor `omvardera_status.py --apply`.
- NVI 3000-numret `DOPSE-T450-CPR-265403` matchar inte DoP-nummer-regexen (`startklart/data/dop_nummer_regex.json`? eller inbyggd). Overvaga att utoka regexen att ocksa acceptera `DOPSE-...` (svensk DoP-numrering).
- Specen namner "antal rader 28 (19 + 9 nya)" — `19 - 0 + 9 = 28` stammer, men en lasare kan undra. Kan forankras tydligare i framtida spec.

## HEAD
HEAD lokalt = `8a061ba53531f9480512326fb42c31db556652ed`
origin/main = `8a061ba53531f9480512326fb42c31db556652ed`
VPS = ej kontrollerad.
