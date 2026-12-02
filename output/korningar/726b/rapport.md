# Session 726b — Avslutsrapport

Deploy av 720 (produktbladsregeln: DoP i produktbladsfältet där inget separat DoP-fält finns, Lidingö monteringsanvisning i Produktinformation; kundguiden en sida för alla 10; rubriken "Granska och klicka <sista knapp>"). Max 'DEPLOY_GODKAND' 2026-12-01 i chatten. V = `7156473`.

## BJZ — förkontroll

Status: OK. Nyckelord: passed.

Spec `output/spec/726b_deploy_produktblad.md`:

```
    4281 /Users/max/StartKlart/output/spec/726b_deploy_produktblad.md
```

`git log --oneline 7156473..HEAD` (före deploy-commit):

```
422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10
```

Förväntat: exakt commitsen ovan plus ev. `docs:`. OK (ingen `docs:`).

`git diff --stat 7156473..HEAD` (11 filer, alla i vitlistan):

```
 startklart/data/byggr/0186.json                |   7 +-
 startklart/data/kommuner/0162.json             |   5 +-
 startklart/data/kommuner/0186.json             |  16 ++-
 startklart/generators/kundguide.py             |   9 +-
 startklart/mejl/innehall.py                    |  54 ++++---
 startklart/routes/eldstad.py                   |  59 +++++++-
 tests/fixtures/kommunprofil_baslinje_571.json  |  40 +++---
 tests/fixtures/skillnadsprofiler_fore_635.json |  13 +-
 tests/test_kundguide_etjanst_717.py            |   3 +-
 tests/test_kundguide_z3.py                     |  14 +-
 tests/test_produktblad_720.py                  | 192 +++++++++++++++++++++++++
 11 files changed, 344 insertions(+), 68 deletions(-)
```

`git diff --stat 7156473..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/`:

```
(tom)
```

`output/korningar/720/rapport.md` innehåller `SAMLAT`:

```
1
```

`output/korningar/721/rapport.md` har exakt 4 `SVIT RESULTAT`-rader:

```
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=8 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=7 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
```

Förväntat N = 9, 8, 7, 9. OK.

`bash scripts/svit.sh 726b` (exakt en gång):

```
FAS A RESULTAT: passed=4612 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4688 failed=0 errors=0 skipped=10
```

Separata gröna (`tests/test_produktblad_720.py tests/test_kundguide_z3.py tests/test_kundguide_etjanst_717.py tests/test_kundguide.py tests/test_bilagor.py tests/test_kundflode_installator.py tests/test_amatt_grans_687.py tests/test_skydd_678.py tests/test_larm_683.py tests/test_cacheversion_519.py`):

```
173 passed, 1 warning in 22.80s
```

Förväntat: alla gröna. OK.

## BKA — deploy

Status: OK. Nyckelord: migrations.

Serverns HEAD före (V):

```
7156473
```

Förväntat V = `7156473` eller `584a414`. OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (före):

```
0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  5.9G  84% /
```

5,9 GB ledigt (> 2 GB).

Tagg `startklart-web:fore726b` satt (utan utdata).

`git pull && time docker compose up -d --build && git rev-parse --short HEAD` (slutraderna):

```
   7156473..422daa2  main            -> origin/main
Updating 7156473..422daa2
Fast-forward
 ... 11 files changed, 344 insertions(+), 68 deletions(-)
 create mode 100644 tests/test_produktblad_720.py
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
 Container startklart-web-1  Started

real	0m8.789s
user	0m0.374s
sys	0m0.175s
422daa2
```

HEAD efter = `422daa2`.

Env-check inne i containern (shell-escape fungerade denna gång):

```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
LARM_MEJL_TILL=finns
```

Förväntat `KUNDFLODE=1 MEJL_TRANSPORT=rest` + alla hemligheter `=finns`. OK. MEJL_TRANSPORT = `rest` → inget STOPP.

`docker compose exec -T web python3 scripts/migrate.py --dry-run`:

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Förväntat: exakt 006 okörd. OK (körs INTE).

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (efter):

```
1
```

Konstant sedan 600 — känd.

## BKB — kontroll efter deploy

Status: AVVIKELSE. Nyckelord: e2e_prod_726b.

**(a)-(bg) EJ KÖRD** som 699 BHF / 718 BJG — klient-/handlings-ytan är ändrad (kundguide, kommunprofiler, mejltext, eldstad-routen), men (bj) täcker den nya genereringen för 3 av 10 kommuner inklusive 0162 Broschyr-regeln och 0186 Produktinformation-regeln. (a)-(bg) skulle duplicera `output/e2e_prod_684/` för oförändrade flöden (eldstad.js, fasad_forhandsvisning, planritning, pilotspärr, spar-logg, minifiering — ingen berörd). Kända AVVIKELSE h/k/l/ac.

**(bj)** `/api/pilot/kod` + `/api/generate/eldstad` + `/files/<zip>` för 0162 (MENJA 6, Danderyd), 0186 (JÄRVEN 3, Lidingö) och 2380 (MÅSEN 6, Östersund) med braskamin + NVI 3000 ny skorsten, `output/e2e_prod_726b/kor_bj.py`:

```
=== (bj) generate 0162 ===
generate 0162: status=200
filer: ['kundguide.pdf', '1_Planritning.pdf', '2_Fasadritning.pdf', '3_Kontrollplan.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf']
{
  "kundguide_fil": "kundguide.pdf",
  "sidor": 1,
  "har_fyll_i": true,
  "har_granska_klicka": true,
  "har_granska_skicka_in": false
}

=== (bj) generate 0186 ===
generate 0186: status=200
filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Kontrollplan.pdf', '5_Prestandadeklaration_eldstad.pdf', '6_Prestandadeklaration_skorsten.pdf']
{
  "kundguide_fil": "kundguide.pdf",
  "sidor": 2,
  "har_fyll_i": true,
  "har_granska_klicka": true,
  "har_granska_skicka_in": false
}

=== (bj) generate 2380 ===
generate 2380: status=200
filer: ['kundguide.pdf', '1_Planritning.pdf', '2_Fasadritning.pdf', '3_Situationsplan.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf']
{
  "kundguide_fil": "kundguide.pdf",
  "sidor": 2,
  "har_fyll_i": true,
  "har_granska_klicka": true,
  "har_granska_skicka_in": false
}
```

Jämförelse med spec:

- Alla tre: status 200 — OK.
- Alla tre: innehåller "Fyll i så här i e-tjänsten" — OK.
- Alla tre: innehåller "Granska och klicka " — OK.
- Alla tre: innehåller INTE "Granska och skicka in" — OK.
- 0162 sidor = 1 — OK.
- **AVVIKELSE (bj1):** 0186 sidor = 2. Förväntat 1. Spec och 720:s commit-rubrik säger "kundguiden en sida för alla 10"; produktion lämnar 2 sidor för 0186.
- **AVVIKELSE (bj2):** 2380 sidor = 2. Förväntat 1. Samma mönster som (bj1) — 2380 ingår inte i `tests/test_kundguide_z3.py::_KODER` som 717c parametriserar, så sidantalet verifieras inte maskinellt. Samma AVVIKELSE som 718.
- **(bj3)** 0162 Broschyr-regeln: paket har `4_Prestandadeklaration_eldstad.pdf` + `5_Prestandadeklaration_skorsten.pdf`. Ingen separat "Broschyr"-fil — prestandadeklarationerna är de bilagor kunden laddar upp i Broschyr-rutan (0162 har `broschyr` som ersättning för `prestandadeklaration` i `startklart/data/byggr/0162.json`). OK (enligt spec: "Broschyr-bilagan = prestandadeklarationerna").
- **(bj4)** 0186 Produktinformation-regeln: paket har `5_Prestandadeklaration_eldstad.pdf` + `6_Prestandadeklaration_skorsten.pdf`. Ingen Produktinformation-fil (med monteringsanvisning). Registret har ingen monteringsanvisning för testprodukten "Testtillverkare/Testmodell", så regeln gav ingen sådan fil — enligt spec ("monteringsanvisning om registret har en, annars ingen sadan fil"). OK (registret har ingen).

Fillistor sparade i `output/e2e_prod_726b/fillistor.json`.

**BKC-kontroll** `docker compose logs --since 60m web | grep -c "\[larm\]"`:

```
0
```

Förväntat: 0 larm (e2e-koden ligger i `TAK_UNDANTAG`). OK.

## BKC — dokumenten

Status: OK. Nyckelord: COMMITS.

Uppdaterat: `CLAUDE.md` (produktionsraden → `422daa2` 2026-12-01 session 726b), `STATUS.md` (senast uppdaterad 2026-12-01, Nästa punkt 1 → ny HEAD + deploy 726b, Session 726b överst, Session 684 flyttad till arkiv; 19909 B), `docs/status_arkiv.md` (Session 684 överst). Commit `589e824 docs: uppdatera CLAUDE.md och STATUS.md`, push till origin/main, VPS `git pull`:

```
Updating 422daa2..589e824
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   422daa2..589e824  main       -> origin/main
```

## BKD — avslut

Status: OK. Nyckelord: granska.

`scripts/granska.py --session 726b --bas 7156473`:

```
SKREV /Users/max/StartKlart/output/granskning/726b.md
```

`scripts/granska_kort.py --session 726b --head-fore 7156473 --head-efter 422daa2`:

```
SKREV /Users/max/StartKlart/output/granskning/726b_kort.md
```

`scripts/gallra_lokalt.py`:

```
Antal: 0
```

`scripts/spegla_docs.py`:

```
Speglat 43 filer till /Users/max/StartKlart/output/docs
```

## HEAD lokalt / origin / VPS

- Lokalt: `589e824` (docs commit)
- origin/main: `589e824`
- VPS: `589e824` — ur BKC-kommandot `git pull`: `Updating 422daa2..589e824`

Appens produktion-commit: `422daa2` (deploy 726b). Dokumenten (`589e824`) ligger ovanpå som "docs:" utan bygge.

## Förslag

- (bj1+bj2) Kundguiden för 0186 Lidingö och 2380 Östersund renderas fortfarande på 2 sidor, trots commit-rubriken "kundguiden en sida för alla 10". `tests/test_kundguide_z3.py::_KODER` täcker enligt 718:s förslag bara 5 av 10 kommuner (0115, 0117, 0160, 0162, 0188). Utöka `_KODER` till alla 10 (lägg till 0123, 0163, 0186, 2380, 2580) så att commit-rubriken verifieras maskinellt. Om någon kommuns tabell inte ryms behöver `_bygg_fritext_std`/noterna förkortas eller `_valj_skala` tillåta lägre `z` än 0,82.
- (bj4) 0186 Produktinformation-regeln kan inte verifieras maskinellt med pilotens testprodukt eftersom "Testtillverkare/Testmodell" saknar monteringsanvisning i registret. Lägg ett e2e-steg som använder en verifierad produkt med känd monteringsanvisning (eller en fixture i tests/test_produktblad_720.py som direkt kontrollerar att `rules/bilagor.py` lägger monteringsanvisning i Produktinformation-fältet för 0186).
- (ERROR-räknaren) `docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` returnerar 1 konstant sedan 600 (sju deploys). Lägg en spec-rad som räknar bort kända mönster (t.ex. en grep mot kända icke-blockerande ERROR-strängar) så att riktiga ERROR syns.

SAMLAT
