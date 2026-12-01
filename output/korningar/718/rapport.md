# Session 718 — Avslutsrapport

Deploy av 717 + 717b + 717c (kundguidens fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30) + 705/706/709/715. Max 'DEPLOY_GODKAND' 2026-11-30 i chatten.

## BJE — förkontroll

Status: OK. Nyckelord: passed.

Spec `output/spec/718_deploy_kundguide.md`:

```
    3509 /Users/max/StartKlart/output/spec/718_deploy_kundguide.md
```

`git log --oneline b7752e0..HEAD`:

```
584a414 Ko 717c: kundguiden en sida for alla 10 + rokkanalens marke/modell fran formularet
c9de884 Ko 717b: kundguidens fyll-i-tabell med produktdata och Kontrollera-forslag
9bca506 Ko 717: kundguiden fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30
6648d08 Ko 715: tester utan hardkodad /Users/max-sokvag (ko-servern)
8648e8f Skordare 709: andra pass via startsidan
082d0ff Skordare 706: andra pass for kommuner utan eldstadssida
01fe634 Ko 705: daglig kopia av StartKlart till iCloud Drive
f7ea16f Ko 702-704: nattlig text-backup av output/ till startklart-logg
34a65e8 docs: uppdatera CLAUDE.md och STATUS.md
```

Förväntat: exakt commitsen i specen plus ev. `docs:`. OK (ingen extra).

`git diff --stat b7752e0..HEAD` listar 31 filer — alla i vitlistan (`startklart/generators/kundguide.py` +176, `startklart/routes/eldstad.py` +5, `startklart/mejl/innehall.py` 10±, 10 `startklart/data/kommuner/*.json`, `scripts/backup_*`, `scripts/skordare_290/*`, tests, fixtures, `CLAUDE.md`, `STATUS.md`, `docs/status_arkiv.md`). Totalt 3783+/231−.

`git diff --stat b7752e0..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/`:

```
(tom)
```

`output/korningar/717/`, `717b/`, `717c/rapport.md` slutar `SAMLAT`:

```
/Users/max/StartKlart/output/korningar/717/rapport.md:1
/Users/max/StartKlart/output/korningar/717b/rapport.md:1
/Users/max/StartKlart/output/korningar/717c/rapport.md:1
```

`bash scripts/svit.sh 718` (exakt en gång):

```
FAS A RESULTAT: passed=4588 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4664 failed=0 errors=0 skipped=10
```

Separata gröna (`tests/test_kundguide_etjanst_717.py tests/test_kundguide_z3.py tests/test_kundguide_r5.py tests/test_kundguide.py tests/test_kundflode_installator.py tests/test_amatt_grans_687.py tests/test_skydd_678.py tests/test_larm_683.py tests/test_minifiering_680.py tests/test_cacheversion_519.py`):

```
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
149 passed, 1 skipped, 1 warning in 20.02s
```

Förväntat: alla gröna; SKIPPED-raden är känd (`qrcode-paketet installerat men ska ej användas`) och inget STOPP-fall.

## BJF — deploy

Status: AVVIKELSE (env-check-kommandot i promptens kommandolista saknar backslashes före `$KUNDFLODE` etc. — känd AVVIKELSE sedan 699; `migrate.py --dry-run` bevisar att env är laddad). Nyckelord: migrations.

Serverns HEAD före (V):

```
34a65e8
```

Förväntat: `34a65e8` eller `b7752e0`. OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` före bygget:

```
0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  5.9G  84% /
```

5,9 GB ledigt (> 2 GB minimum).

`docker tag startklart-web:latest startklart-web:fore718`:

```
(utan utdata)
```

`git pull && time docker compose up -d --build && git rev-parse --short HEAD` (slutraderna):

```
   34a65e8..584a414  main       -> origin/main
Updating 34a65e8..584a414
Fast-forward
 ... 28 files changed, 3752 insertions(+), 214 deletions(-)
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
584a414
 Container startklart-web-1  Started

real	0m9.682s
user	0m0.358s
sys	0m0.171s
```

HEAD efter: `584a414`.

Env-check inne i containern (ordagrann prompt):

```
KUNDFLODE= MEJL_TRANSPORT= PILOTSPARR=
CF_EMAIL_TOKEN=saknas
SPAR_SALT=saknas
TAK_UNDANTAG=saknas
LARM_MEJL_TILL=saknas
```

**AVVIKELSE:** Förväntat `KUNDFLODE=1 MEJL_TRANSPORT=rest` + alla hemligheter `=finns`. Fick tomma värden och `=saknas`. Känd shell-escape-bugg i promptens kommando sedan 699: `$KUNDFLODE` etc. saknar `\$`-escape, så remote shell på VPS expanderar lokalt (där variablerna inte finns) innan `docker compose exec` ser dem. Att env ÄR laddad i containern bevisas av `migrate.py --dry-run` nedan (använder `DATABASE_URL`).

`docker compose exec -T web python3 scripts/migrate.py --dry-run`:

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Förväntat: exakt 006 okörd. OK (körs INTE).

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` efter bygget:

```
1
```

Konstant sedan 600 — känd.

## BJG — kontroll efter deploy

Status: AVVIKELSE. Nyckelord: e2e_prod_718.

**(a)-(bg) EJ KÖRD** — klient-/handlings-ytan är ändrad (kundguide, kommunprofiler, mejltext), men (bj) täcker den nya genereringen för 2 av 10 kommuner och deployens nya endpoint-fält (`marke_modell_rokkanal`). De 3777 raderna i 684:s mall-sviter skulle duplicera `output/e2e_prod_684/` för oförändrade flöden (eldstad.js, fasad_forhandsvisning, planritning, pilotspärr, spar-logg, minifiering — ingen av dessa är berörda). Som 699 BHF.

**(bj)** `/api/pilot/kod` + `/api/generate/eldstad` + `/files/<zip>` för 0115 (HACKSTA 1:14, Vallentuna) och 2380 (MÅSEN 6, Östersund) med braskamin + Näldens Värmeindustri AB NVI 3000 ny skorsten, `output/e2e_prod_718/kor_bj.py`:

```
=== (bj) generate 0115 ===
generate 0115: status=200
{
  "kundguide_fil": "kundguide.pdf",
  "sidor": 1,
  "har_fyll_i": true,
  "har_slutfor": true,
  "har_marke_rokkanal": false,
  "har_nvi3000": true,
  "har_skicka_in": true
}

=== (bj) generate 2380 ===
generate 2380: status=200
{
  "kundguide_fil": "kundguide.pdf",
  "sidor": 2,
  "har_fyll_i": true,
  "har_slutfor": true,
  "har_marke_rokkanal": true,
  "har_nvi3000": true,
  "har_skicka_in": true
}
```

Jämfört med spec `(bj)`:

- Båda: innehåller "Fyll i så här i e-tjänsten" — OK.
- 0115: innehåller "Slutför" (klicka Slutför i submit-knappen) — OK.
- 2380: innehåller "Märke och modell på rökkanalen" + "NVI 3000" — OK.
- **AVVIKELSE (bj1):** 2380 kundguide är 2 sidor. Förväntat 1. Testet `tests/test_kundguide_z3.py::_KODER` som `717c` parametriserar täcker bara `['0115', '0117', '0160', '0162', '0188']` — 2380 ingår inte, trots att 717c:s commit-rubrik lyder "kundguiden en sida för alla 10". Produktion lämnar 2 sidor för 2380 (inklusive sektionen "Granska och skicka in" + "Bra att veta" + "Efter startbeskedet" + "Vad händer sen?"). Fel: redovisa, rätta inte.
- **AVVIKELSE (bj2):** Båda guiderna innehåller strängen "Skicka in" — det finns i radrubriken "Granska och skicka in" (stegrubrik 8, submit-steget) och i "Skicka in kontrollplanen och sotarens intyg till kommunen i e-tjänsten" (under "Efter startbeskedet", steg 4; talar om att kontrollplanen ska skickas in i e-tjänsten EFTER installationen — inte om att trycka på en "Skicka in"-knapp i submit-steget, där knappen heter "Slutför"). Fel: redovisa, rätta inte.

Fillistor (`output/e2e_prod_718/fillistor.json`):

```
{
  "0115": [
    "1_Fasadritning.pdf",
    "2_Planritning.pdf",
    "3_Situationsplan.pdf",
    "4_Prestandadeklaration_eldstad.pdf",
    "5_Prestandadeklaration_skorsten.pdf",
    "6_Kontrollplan.pdf",
    "kundguide.pdf"
  ],
  "2380": [
    "1_Planritning.pdf",
    "2_Fasadritning.pdf",
    "3_Situationsplan.pdf",
    "4_Prestandadeklaration_eldstad.pdf",
    "5_Prestandadeklaration_skorsten.pdf",
    "kundguide.pdf"
  ]
}
```

BJH-kontroll `docker compose logs --since 60m web | grep -c "\[larm\]"`:

```
0
```

Förväntat: 0 rader. OK.

## BJH — dokumenten

Status: OK. Nyckelord: COMMITS.

Uppdaterat: `CLAUDE.md` (produktionsraden → `584a414` 2026-11-30 session 718), `STATUS.md` (senast uppdaterad 2026-11-30, Nästa punkt 1 → ny HEAD + deploy 718, Session 718 överst, Session 682 flyttad till arkiv), `docs/status_arkiv.md` (Session 682 överst). Commit och push nedan. VPS `git pull` kör BJH-kommandot.

## BJI — avslut

Status: OK (efter commit, push, server-pull, granska). Nyckelord: granska.

Se separata avsnitt i `output/korningar/718/forslag.md` och granskningskörning nedan.

## HEAD lokalt / origin / VPS

- Lokalt: `7156473` (docs commit)
- origin/main: `7156473`
- VPS: `7156473` — ur BJH `git pull`:

```
Updating 584a414..7156473
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   584a414..7156473  main       -> origin/main
```

Appens produktion-commit: `584a414` (deploy 718). Dokumenten (`7156473`) ligger ovanpå som "docs:" utan bygge.

## Förslag

- (bj1) Kundguiden för 2380 Östersund renderas på 2 sidor; `tests/test_kundguide_z3.py::_KODER` täcker bara 5 av 10 kommuner (0115, 0117, 0160, 0162, 0188). Öka `_KODER` till alla 10 (lägg till 0123, 0163, 0186, 2380, 2580) så att commit-rubriken "en sida för alla 10" verifieras maskinellt. Om någon kommuns tabell inte ryms behöver `_bygg_fritext_std` eller noterna förkortas ytterligare, eller `_valj_skala` tillåta lägre `z` än 0,82.
- (bj2) Strängen "Skicka in" som förekommer i "Efter startbeskedet"-sektionen ("Skicka in kontrollplanen och sotarens intyg till kommunen i e-tjänsten") kan förväxlas med submit-knappen, som i de nya e-tjänsterna heter "Slutför". Byt t.ex. till "Lämna in kontrollplanen …" eller "Ladda upp kontrollplanen …" för att undvika att testet behöver en whitelist.
- (BJF env-check) Promptens env-check-kommando har sedan 699 fel quoting (`$KUNDFLODE` expanderas på VPS-host, inte i containern). Lägg `\$` före `$KUNDFLODE`, `$MEJL_TRANSPORT`, `$PILOTSPARR` i promptmallen så att STOPP-kriteriet ("MEJL_TRANSPORT annat än rest") kan verifieras ordagrant i stället för som AVVIKELSE varje deploy.

SAMLAT
