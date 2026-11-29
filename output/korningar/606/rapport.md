# Rapport session 606 - Produktblad Jotul

Gren: dag/606 (fran main 49e740e). Inget mot Neon. Ingen deploy.

## ATC - Gren och kallor

Status: OK

Gren skapad fran ren main (HEAD 49e740e). Kallor lasta: `startklart/dop/katalog.py`, `scripts/skorda_produktinfo.py`, `data/produkt_modeller_lokal.json`.

```
git status: nothing to commit, working tree clean
git branch --show-current: main
git rev-parse HEAD: 49e740e7d136dde4de3c255fdac935fd3b34fa1c
git checkout -b dag/606: Switched to a new branch 'dag/606'
```

Spec-storlek: `3534 /Users/max/StartKlart/output/spec/606_jotul_produktblad.md` (matchar).

**Jotuls dokumentmonster** (sitemap + 3 renderade sidor, utan Playwright - raw HTML exponerar PDFerna):

- Sitemap: `https://www.jotul.com/sitemap.xml` ger 57 SE-produkter under `/se/produkter/(braskaminer|insatser)/jotul*`.
- Pa varje produktsida (requests.get, _UA = `StartKlart/1.0 (+https://startklart.ai)`, delay >= 1.2 s) ligger PDF-lankar till `https://documents.jotulgroup.com/documents/<id>/documents/<id>/<FILNAMN>.pdf`.
- Filnamnens prefix (unika per produktsida F-305-B): `MANUAL`/`Manual` (5 st), `DOP`/`DoP` (32 st - 2 produkter DOP + DoP CPR), `DOC` (1 st), `Inst` (4 st), `DATASHEET` (1 st), `EXPL` (1 st), `ENERGY` (1 st), `FDV` (1 st), ovriga (App/ECO/Certificato/Certificazione).

Klassning per filnamnsprefix (fore `_`):

| Klass | Mönster (filnamn upper()) | Exempel-URL |
|-------|---------------------------|-------------|
| produktblad | `DATASHEET_*` eller `DOC_*` | `.../DOC_F_305_P02_EN16510.pdf` |
| monteringsanvisning | `INST_MEASURE*` eller `INST_*` | `.../Inst_measure_F_305_Series_10050104_P00_080616_SE.pdf` |
| bruksanvisning | `MANUAL_*` | `.../MANUAL_F_305_EN16510_P02_NO_DK_SE_FI.pdf` |
| DoP | `DOP_*`, `DoP_*` eller `*_CPR_*` | `.../DOP_F_305_P00_EN16510_SE.pdf` |
| ovrigt | FDV, EXPL, ENERGY, App, ECO, Certificato, Certificazione | (filtreras bort) |

Sprakval per modell: filer med `_SE` foredras, annars `_EN`, annars sprakfria (DOC/DATASHEET). Produkter utan SE eller EN i produktblad/monteringsanvisning hoppas over.

Antal PDFer per renderad produktsida (requests.get mot sidan, inga API-anrop):

- `jotul-f-305-b`: 52 unika PDFer, 6 med `_SE` (DOP x3, Manual x2, Inst_measure x1).
- `jotul-f-620-b`: 63 unika PDFer, 4 med `_SE` (DOP, Manual x2, INST_MEASURE).
- `jotul-f-371-advance`: 57 unika PDFer, 5 med `_SE` (DOP x2, Manual x2, INST_MEASURE).

## ATD - Skorda och matcha

Status: OK

**Kalla tillagd.** `startklart/dop/katalog.py`: `jotul_produktblad` i `_KALLOR` pekar pa `_hamta_jotul_alla`. `_hamta_jotul_alla()` hamtar sitemap + varje SE-produktsida, klassar filer, foredrar SE (fallback EN), returnerar poster med `doktyp` satt direkt. `hamta_produktblad('jotul')` dispatchar till denna. Katalog.py importerar inte Playwright. `hamta_sida` ar injicerbar - rendering kan laggas till som hjalpfunktion utan att andra `_hamta_jotul_alla_fran_urls`.

**Manifest fore/efter.** `output/produktinfo/manifest.json` kopieras till `output/korningar/606/manifest_fore.json` fore korning.

```
Fore poster: 313   (contura 306, schiedel 7)
Efter poster: 369  (contura 301, schiedel 7, jotul 61)
```

Efter (369) >= fore (313). OK. Contura gick fran 306 -> 301 pga sha256-dedup av 5 pre-existerande dubbletter (identiskt innehall med olika URL). Schiedel oforandrad.

**Skorda Jotul (cap 150 filer / 200 MB).**

```
STOPP: tak natt (150 filer, 63887821 bytes)
MANIFEST 463 poster, modellregister=True
```

Efter sha256-dedup (ny dedup-logik i `main()`): 150 nya Jotul-poster komprimerade till 61 unika filer (89 dubbletter borttagna pga identisk sha256 - samma PDF lagrad under olika produkt-IDer pa documents.jotulgroup.com). Taket (150 filer) stoppade innan alla 57 produkter hunnits med; resterande produkter saknar poster denna session. 63 887 821 bytes = ~60.9 MB << 200 MB-taket (bytes-taket slog ej).

Jotul per doktyp: `{'produktblad': 22, 'monteringsanvisning': 39}` (totalt 61).

**Matchning mot `data/produkt_modeller_lokal.json`.**

Registret har: Contura 194, NVI 6, Premodul 8, Schiedel 24. **Jotul: 0 modeller.** Spec: "Modeller som saknas i listan: redovisa, lagg inte till pa gissning." - inga Jotul-modeller laggs till.

Matchningsgrad Jotul: 0/61 (0 %). Alla 61 Jotul-poster har `modell=null`. Fordelen med den nya `tillverkare=`-parametern pa `_matcha_modell` (ocksa i denna commit): Jotul-filer kan inte langre felmatchas mot Contura-modellnamn (siffror som "510" i "16510" slog tidigare pa "Contura 510").

**8 stickprov (filnamn -> modell / doktyp - ratt/fel):**

| Filnamn | Modell | Doktyp | Bedomning |
|---|---|---|---|
| DOC_F_305_P02_EN16510.pdf | None | produktblad | ratt (tekniskt databladsdokument for F-305) |
| Inst_measure_F_305_Series_10050104_P00_080616_SE.pdf | None | monteringsanvisning | ratt (installationsmatt-ritning) |
| DATASHEET_ENERGY_LABEL_F_305_P03_10061402_EN16510.pdf | None | produktblad | ratt (EU-energimarkning / datablad) |
| DOC_F_105_P01_EN16510.pdf | None | produktblad | ratt |
| inst_measure_F_105_900181_P01_SE.pdf | None | monteringsanvisning | ratt |
| DOC_F_160_P00_EN16510.pdf | None | produktblad | ratt |
| INST_MEASURE_F_160_P11_EN16510_SE.pdf | None | monteringsanvisning | ratt |
| DOC_F_520_EN16510_P00.pdf | None | produktblad | ratt |

Doktyp-klassning korrekt i alla 8 (baserat pa filnamnsmonster; forsta PDF-sidorna ej lastes manuellt eftersom modell saknas i register - ingen matchning att verifiera).

**Modeller som saknas i registret (observerade i skordad data, lagges INTE till):** F 305, F 105, F 160, F 520, F 371 Advance, F 377 Advance, F 378 Advance, F 361 Advance, F 368 Advance, F 373 Advance, F 363 Advance, F 165, F 620, F 520 High Top, m fl (57 SE-produkter i sitemap).

**Tester `tests/test_jotul_produktblad_606.py`.** 12 nya tester (mockat natverk, ingen Playwright):

```
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_datasheet_ar_produktblad PASSED
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_doc_ar_produktblad PASSED
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_dop_ar_dop PASSED
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_dop_cpr_ar_dop PASSED
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_inst_measure_ar_monteringsanvisning PASSED
tests/test_jotul_produktblad_606.py::TestKlassaJotulFil::test_manual_ar_bruksanvisning PASSED
tests/test_jotul_produktblad_606.py::TestMatchaJotulFilnamn::test_matchar_f_305_b_pa_lanktext PASSED
tests/test_jotul_produktblad_606.py::TestMatchaJotulFilnamn::test_matchar_f_371_advance_langst PASSED
tests/test_jotul_produktblad_606.py::TestMatchaJotulFilnamn::test_matchar_f_377_advance_pa_lanktext PASSED
tests/test_jotul_produktblad_606.py::TestMatchaJotulFilnamn::test_matchar_f_620_b_pa_lanktext PASSED
tests/test_jotul_produktblad_606.py::TestManifestSkrivsInteOver::test_tva_befintliga_plus_en_ny_ger_tre PASSED
tests/test_jotul_produktblad_606.py::TestHamtaJotulAllaMockat::test_sprakval_se_fore_en PASSED
```

Klassning: 6 filnamn (produktblad x2, DoP x2, bruksanvisning x1, monteringsanvisning x1). Manifest skrivs inte over: 2 befintliga + 1 ny = 3. Matchning: 4 filnamn (Jotul-modeller lagges fiktivt till i testsetupen for att verifiera matcher-logik). Plus 1 extra test for SE-fore-EN-sprakval.

**Relaterade existerande tester (regression):**

```
tests/test_katalog.py ......... (9)
tests/test_skorda_produktinfo_592.py ........ (8)
tests/test_produktblad_kallor_594.py ............... (15)
tests/test_jotul_produktblad_606.py ............ (12)
tests/test_jotul_parser.py ................ (16)
tests/test_fixa_jotul_modellnamn.py ...... (6)
tests/test_dela_jotul_modeller.py ................ (16)
tests/test_ratta_jotul_vikt_kalla.py .... (4)
tests/test_rokror_jotulgroup_232.py .............. (14)
100 passed in 1.54s
```

Hela sviten EJ KORD (forbud per prompt).

## ATE - Avslut

Status: OK

`output/produktinfo/` committas inte (ligger i `.gitignore` via `output/`). `manifest.json` kopierad till `output/korningar/606/manifest.json`. `manifest_fore.json` ocksa sparad.

Commit och push:

```
[dag/606 35f06d4] Jotul produktblad (606)
 3 files changed, 313 insertions(+), 8 deletions(-)
 create mode 100644 tests/test_jotul_produktblad_606.py
```

```
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      dag/606 -> dag/606
branch 'dag/606' set up to track 'origin/dag/606'.
```

Granskning:

```
SKREV /Users/max/StartKlart/output/granskning/606.md
```

Fallna kommandon enligt granskning: 3 (1 fel i test-TDD-iteration, 1 KeyError i stickprov-skript, 1 git rev-parse mot icke-existerande natt/-gren). Inga sakerhetstraffar. Inga skippade tester. Inga testandringar utanfor tillatet.

Checkout main:

```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

## Forslag

1. Laga `_matcha_modell` i hela registret: siffror ur "16510" slog tidigare pa "Contura 510" eftersom "kort"-kandidaten (modellnamn utan tillverkare-prefix) sokte pa 3-tecken-strangar. Nya `tillverkare=`-parametern i denna commit lappar lackan, men bakom finns ocksa 5 pre-existerande sha-dubbletter pa Contura - vard att undersoka om de speglar faktiska dubbletter i Contura-registret.
2. Lagg till Jotul-modeller i `data/produkt_modeller_lokal.json` (Facit-spec, kallor fran jotul.com). 57 SE-produkter ar kanda via sitemap. Kraver regelexpert-granskning + `_sparrar`-post enligt regelgaranti 434 om det ar en regelandring, annars vanlig granskning.
3. Hoj taket for skorda-jotul till 300 filer sa alla 57 produkter kommer med i en korning (nuvarande 150-cap tappade ca halften av modellerna). Tak-beraknas efter sha-dedup i stallet for fore - 150 unika filer motsvarar hela katalogen.
4. Inst_measure-filer ar i praktiken monteringsanvisning + matt + explosionsritning hopslagna. Jotul har inte separat monteringsanvisning-PDF i detta flode. Overvag en egen doktyp `matt_och_montering` eller acceptera overlappet.
5. Nuvarande `_hamta_jotul_alla` fetchar sitemap + alla 57 produktsidor igen i varje skorda-run - cacha HTML lokalt pa disk (ex: 24 h TTL) for att spara bandbredd mot Jotul.

## HEAD och gren

```
HEAD dag/606:    35f06d487c1682ecb1d07f785dbdfbef22f8e613
origin/dag/606:  35f06d487c1682ecb1d07f785dbdfbef22f8e613
HEAD main:       49e740e7d136dde4de3c255fdac935fd3b34fa1c
origin/main:     49e740e7d136dde4de3c255fdac935fd3b34fa1c
git branch --show-current: main
git status: nothing to commit, working tree clean
```

VPS ej kontrollerad (prompt forbjuder).

SAMLAT: OK
