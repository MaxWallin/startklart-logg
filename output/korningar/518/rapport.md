# Rapport session 518 — NVI 3000-namn som DoP (data-deploy mot Neon)

## ACL — baslinje, skript, torrkorning — OK

`git switch main`, `git pull --ff-only`, HEAD = origin/main:

```
c51d8c95a288f90fa3af515494d533cb047902a9
c51d8c95a288f90fa3af515494d533cb047902a9
```

SELECT alla skorstenar till `output/korningar/518/fore.json` (27 rader; de 2 NVI 3000-id:na har modell enligt specen):

```
rader = 27
08888f65-9106-45ce-a9be-7da03f2c4a77 | Bastu 3000 | kandidat
5ee195b4-ff8e-4253-8856-a5e3e6ecac60 | NVI 2000 T450 | kandidat
539c9621-f2f1-4fa0-87b1-55e6e6ac654c | NVI 2000 T450 Combi | kandidat
43cf4789-c9f2-4315-a86d-3eb4c77916a4 | NVI 2000 T600 | kandidat
5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI 3000 T450 | verifierad
d9236cd2-7653-43ee-a8f5-d73ff740532b | NVI 3000 T450 Combi | verifierad
```

`grep -rn 'NVI 3000 T450' startklart/ static/ data/`: 0 traffar (tom utdata).

Nytt skript `scripts/nvi_namn_518.py` skapat (`--dry-run` standard, `--apply --bekrafta 2`, `--aterstall <fore.json> --bekrafta 2`), WHERE `id = %s::uuid AND modell = %s` for respektive id. Ny `tests/test_nvi_namn_518.py` med 15 testfall (fejkade rader).

Strangbyte Combi forst, sedan utan Combi, i tillatna tester och skript:

```
 scripts/e2e_512b_nvi_dop.py                 |  4 ++--
 scripts/nvi_diameter_490e.py                |  6 +++---
 scripts/satt_kandidat_490c.py               |  8 ++++----
 scripts/skriv_dop_489.py                    |  4 ++--
 tests/test_nvi_diameter_490e.py             |  6 +++---
 tests/test_satt_kandidat_490c.py            |  6 +++---
 tests/test_skorstenar_ofiltrerade_500.py    | 24 ++++++++++++------------
 tests/test_skorstenslista_ofiltrerad_512.py | 18 +++++++++---------
 tests/test_skriv_dop_489.py                 | 10 +++++-----
 9 files changed, 43 insertions(+), 43 deletions(-)
```

Tester utan server:

```
tests/test_nvi_namn_518.py ...............                               [ 24%]
tests/test_satt_kandidat_490c.py ................                        [ 50%]
tests/test_nvi_diameter_490e.py ...........                              [ 68%]
tests/test_skriv_dop_489.py ..............                               [ 91%]
tests/test_docs_storlek.py .....                                         [100%]

============================== 61 passed in 0.70s ==============================
```

Server-tester (lokal `KUNDFLODE=1`) fore ACM, forvantad miss pa Neon-namnen:

```
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_api_nvi_har_bade_t450_och_combi
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_contura_i8_150mm
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_lista_iphone_contura_i8_150mm
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_jotul_f105_125mm
FAILED tests/test_skorstenslista_ofiltrerad_512.py::test_a_api_identisk_oavsett_eldstadens_rokror
FAILED tests/test_skorstenslista_ofiltrerad_512.py::test_c_inga_kandidater_i_listan
FAILED tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_contura_i8_kundflode
FAILED tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_jotul_f105_kundflode
FAILED tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_contura_i8_montor
=================== 9 failed, 12 passed in 175.43s (0:02:55) ===================
```

Dry-run:

```
=== URVAL (NVI 3000-namn -> DoP-rubrik) (2 rader) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | FORE: 'NVI 3000 T450' | EFTER: 'NVI 3000'
  d9236cd2-7653-43ee-a8f5-d73ff740532b | FORE: 'NVI 3000 T450 Combi' | EFTER: 'NVI 3000 Combi'
SUMMA = 2
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 2)
```

Commit + push (BASLINJE):

```
[main 7ebb169] 518: NVI 3000-namn (skript + tester) ...
   c51d8c9..7ebb169  main -> main
```

Nyckelord: **BASLINJE**.

## ACM — skrivning och kontroll — OK

ACM-kommandot (ordagrant, en gang):

```
$ python3 scripts/nvi_namn_518.py --apply --bekrafta 2
=== URVAL (NVI 3000-namn -> DoP-rubrik) (2 rader) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | FORE: 'NVI 3000 T450' | EFTER: 'NVI 3000'
  d9236cd2-7653-43ee-a8f5-d73ff740532b | FORE: 'NVI 3000 T450 Combi' | EFTER: 'NVI 3000 Combi'
SUMMA = 2
skrivna=2
```

SELECT efter (`output/korningar/518/efter.json`) + diff mot `fore.json`:

```
T450 modell efter: NVI 3000
Combi modell efter: NVI 3000 Combi
diff for ovriga rader: 0
rader efter: 27
```

`scripts/kontrollera_integritet.py`:

```
Produkter i DB: 297
Dokument i DB: 296
FEL: 4 produkter utan dokument: ['NVI 2000 T450', 'NVI 2000 T450 Combi', 'NVI 2000 T600', 'Bastu 3000']
OK : 296 dokumentrader - alla har R2-objekt
OK : 212 R2-objekt - alla har dokumentrad
OK : 296 dokument - sha256 stammer
OK : 280 verifierade produkter - alla obligatoriska falt finns
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 297 produktrader klarar validate_produktdata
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
     NVI NVI 3000 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     ...
RESULTAT: 3 FEL
```

Inga nya FEL — alla tre fanns fore namnbytet (dop_nummer-parser kanner inte igen `DOPSE-T450-CPR-265403`-formatet; detta rapporterades redan i 490f/512c).

Tester igen (KUNDFLODE=1):

```
tests/test_satt_kandidat_490c.py ................                        [ 25%]
tests/test_nvi_diameter_490e.py ...........                              [ 43%]
tests/test_skriv_dop_489.py ..............                               [ 66%]
tests/test_skorstenar_ofiltrerade_500.py ...............                 [ 90%]
tests/test_skorstenslista_ofiltrerad_512.py ......                       [100%]

======================== 62 passed in 143.54s (0:02:23) ========================
```

Produktion med `output/e2e_prod_518/kor.py` (pilotkod ur `lokal_hemligt/pilotkod_e2e.txt`, visas aldrig):

```
login ok

=== (f) skorstenslistan via produktionen ===
NVI-modeller: ['NVI 3000', 'NVI 3000 Combi']
(f) OK: NVI 3000 + NVI 3000 Combi med has_dop=true
NVI 3000 id=5d2268ef-2d06-467a-b86d-269decc8b6a1

=== (g) generate med sk_produkt_id = NVI 3000-id ===
generate status=200 tid=4.30s
zip medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
skorsten-DoP fil=5_Prestandadeklaration_skorsten.pdf sha256=106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6 bytes=114247
(g1) OK: sha256 borjar pa 106d6639
(g2) OK: NVI 3000 syns i handlingen (ingen T450 kvar)

=== ALLT OK ===
```

Nyckelord: **NVI 3000 Combi**.

## ACN — avslut — OK

`docs/ref/rokror_dop_tackning.md` ny rad tillagd:

```
Andrat 2026-11-13 (session 518): NVI 3000 T450 -> NVI 3000, NVI 3000 T450 Combi -> NVI 3000 Combi (DoP-rubrikerna), Max 2026-11-13
```

STATUS.md: ny sektion `## Session 518 (2026-11-13) — NVI 3000-namn som DoP` overst, 'Senast uppdaterad: 2026-11-13 (session 518)', session 514 flyttad till `docs/status_arkiv.md` oversta plats. test_docs_storlek:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.12s ===============================
```

STATUS.md storlek: 19528 B (<20000).

Commit + push:

```
[main 5273a9c] docs: uppdatera CLAUDE.md och STATUS.md
   7ebb169..5273a9c  main -> main
```

`spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`granska.py --session 518 --bas c51d8c95a288f90fa3af515494d533cb047902a9`:

```
SKREV /Users/max/StartKlart/output/granskning/518.md
```

Nyckelord: **granska**.

## Forslag

- **Dop_nummer-parserns format**. `scripts/kontrollera_integritet.py` rapporterar fortfarande att `DOPSE-T450-CPR-265403` (NVI 3000 + Combi) och `009-DOP-2018-06-04` (Permeter 25 Bet.1-7) inte matchar parserns regex. Felen ar sedan 490b och inte nya; kan ryckas i en liten session nar nagon annan datarattning anda gors (sprids over 2+7 rader).
- **ScriptsHygien**. `tests/__pycache__` innehaller gamla .pyc efter namnbytet, syns i grep. Rensning via `find tests scripts -name __pycache__ -exec rm -rf {} +` nasta gang kon vaknar.

## HEAD

```
HEAD lokalt : 5273a9c8fa15666ffd2e89dfbb49d47316e908b3
origin/main : 5273a9c8fa15666ffd2e89dfbb49d47316e908b3
VPS         : ej kontrollerad (ingen koddeploy)
```
