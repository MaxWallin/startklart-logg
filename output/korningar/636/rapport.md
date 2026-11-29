# Session 636 — Deploy av 635/635b/635c (kommunprofiler som skillnader mot grundprofilen)

Spec `output/spec/636_deploy_skillnadsprofiler.md` (3172 B). Max 'DEPLOY_GODKAND' 2026-11-25 i chatten. Serverns HEAD före = `3666e6e` (V = raden `VPS` ur 633e-rapport, bara docs efter 0bec146), tagg `startklart-web:fore636`. HEAD vid start lokalt = origin/main = `aadd9ec`.

## BAA — förkontroll

Status: **OK**. Nyckelord: `passed`.

### git log V..HEAD (V = 3666e6e)

```
aadd9ec Profillasare via las_profil (635c)
ab830d8 635 AZE: flytta fore.json till tests/fixtures/skillnadsprofiler_fore_635.json
3d404c8 635 AZE: falt-merge per id i profil.py + slimmade kommunfiler
1e23d79 635 AZC: datadrivet test for skillnadsprofiler
e6608cc 635 AZB: slimmade kommunprofiler + fore-fixture
```

Alla 5 commits innehåller `635` i meddelandet. Kravet: varje commit har `635` eller börjar med `docs:`. Uppfyllt.

### git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/

```
(tom)
```

Inga ändringar i spärrvägarna. OK.

### output/korningar/635c/rapport.md — slutar med `SAMLAT`

```
VPS ej kontrollerad.

SAMLAT

## Forslag
...
```

SAMLAT finns. OK.

### Svit (en gång): `bash scripts/svit.sh 636`

```
SVIT RESULTAT: passed=4340 failed=0 errors=0 skipped=10
FAS A RESULTAT: passed=4264 failed=0 errors=0 skipped=10 (implicit; summering)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
```

STOPP-regel: `passed >= 4300` (4340 ✓) OCH `failed == 0` (0 ✓). OK.

### Separata gröna

`pytest tests/test_skillnadsprofiler_635.py tests/test_kommunprofil_571.py tests/test_grundprofil_620.py tests/test_plan_skala_602b.py tests/test_kommunprofil_572.py tests/test_skydd_632.py`:

```
44 passed, 6 warnings in 9.12s
```

---

## BAB — deploy

Status: **OK**. Nyckelord: `migrations`.

### Serverns HEAD före

```
3666e6e
```

Matchar V. OK.

### discarding/DB-fel/ERROR-10m före

```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
ERROR|Traceback (10m före): 0
```

### df -h /

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   29G  6.8G  82% /
```

6,8 GB ledigt (> 2 GB). OK.

### Tagg + build + ny HEAD

```
Updating 3666e6e..aadd9ec
Fast-forward
 scripts/skordare_290/kalibrera.py              |   12 +-
 startklart/data/kommuner/0115.json             |  109 +-
 startklart/data/kommuner/0117.json             |  114 +---
 startklart/data/kommuner/0123.json             |  112 +-
 startklart/data/kommuner/0160.json             |  141 +---
 startklart/data/kommuner/0162.json             |  115 +--
 startklart/data/kommuner/0163.json             |  101 +-
 startklart/data/kommuner/0186.json             |  128 +--
 startklart/data/kommuner/0188.json             |  114 +---
 startklart/data/kommuner/2321.json             |  109 +-
 startklart/data/kommuner/2380.json             |  120 +---
 startklart/data/kommuner/2580.json             |   86 +-
 startklart/kommuner/profil.py                  |   70 +-
 tests/fixtures/skillnadsprofiler_fore_635.json | 1302 ++++++++++++++++++
 tests/test_skillnadsprofiler_635.py            |   99 ++
 15 files changed, 1642 insertions(+), 1090 deletions(-)

HEAD efter = aadd9ec
real	0m8.570s
```

### Env efter bygget

```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```

Förväntade värden: `KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns`. Alla stämmer. OK.

### Python-version

```
Python 3.12.16
```

### migrate.py --dry-run

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Exakt 006 okörd. Körs INTE i denna session. OK.

### ERROR|Traceback 10m efter

```
1
```

Konstant sedan session 600. AVVIKELSE (känd).

---

## BAC — kontroll efter deploy

Status: **OK** ((h), (k), (l), (ac) AVVIKELSE som 633e — kända). Nyckelord: `e2e_prod_636`.

`output/e2e_prod_636/` byggd från mall `output/e2e_prod_633e/`: `kor.py`, `kor_al_ap.py`, `fillistor_bygg.py` kopierade; `kor_aq.py` nytt för 11 pilotkommuner. Cacheversion ur main:s `static/index.html` = `20261125a` (oförändrad mot 633e).

### (a)-(ak) via kor.py

```
=== (a) preview === preview PNG: w=1200 h=1712 (hojd > bredd) OK
=== (a) generate + /health-polling (c) === status=200; alla /health < 1,5 s OK
=== (b)...(ab) === alla som 633e
=== (h) skorsten-DoP sha256 === AVVIKELSE: inget dop_sha256 i modeller-API (kant 616+)
=== (k) arende.json === AVVIKELSE: arende.json saknas i zip:en (kant 625)
=== (l) index.html value 1.0/1,0 === AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kant)
=== (ac) === AVVIKELSE: "branschstandard" kvar som filnamn i SVG-lanken (kant 616+)
=== (ad)-(ak) === alla OK som 633e (kommunerna 0160/2321/2380/2580, konstruktionshandling, LAHALL utan prickar, 2321 utan dop_skorsten)
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

### (al)-(ap) via kor_al_ap.py

```
=== (al) POST /fastighet/search utan cookie -> 401 ; GET /ortofoto utan cookie -> 401
(al) OK: 401 utan cookie (PILOTSPARR aktivt)

=== (am) 0160 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(am) OK: alla nycklar ar delmangd av vitlistan
(am) /api/actions/kommunkrav/_grund -> 404
(am) OK: _grund ger 404

=== (ao) Kontrollplan PDF-metadata ===
(ao) OK: kod-id finns i metadata; traff_langd=14

=== (ap) Ingen 429 i e2e-generationer ===
(ap) OK: ingen 429 i e2e kor
```

### (aq) 11 pilotkommuner via kor_aq.py

```
(aq) 11 pilotkoder: ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580']
(aq) 0115 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0117 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0123 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0160 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0162 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0163 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0186 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 0188 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 2321 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 2380 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) 2580 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(aq) saknade zip i 633e (bara nycklar redovisade): []
(aq) OK: alla 11 zip-fillistor identiska med 633e dar de fanns
```

Sammanslagen kommunprofil bevarad trots skillnadsprofiler-refaktoreringen. Fillistor i `output/e2e_prod_636/fillistor.json` (byte-identiskt med 633e, `diff` tom). Aq-resultat i `output/e2e_prod_636/aq_resultat.json`.

### (an) [spar]-logg på servern

```
34
[spar] typ=eldstad kommun=0160 ip=<10hex> kod=<10hex>
[spar] typ=eldstad kommun=0160 ip=<10hex> kod=<10hex>
[spar] typ=eldstad kommun=0160 ip=<10hex> kod=<10hex>
[spar] typ=mejl_kund kommun= ip=<10hex> kod=<10hex>
[spar] typ=eldstad kommun=0160 ip=<10hex> kod=<10hex>
```

34 rader (>= 1). Ingen klartext-IP, ingen pilotkod — både `ip` och `kod` är maskade 10-hex hash via SPAR_SALT.

---

## BAD — dokumenten

Status: **OK**. Nyckelord: `COMMITS`.

- `STATUS.md`: lagt till session 636 överst, flyttat session 625 till `docs/status_arkiv.md` (bevarar 3 senaste: 636, 633e, 633). `Nästa` uppdaterad: kundflöde `KUNDFLODE=1` nu commit `aadd9ec` sedan 2026-11-25 (session 636). STATUS.md = 18005 B (< 20000).
- `CLAUDE.md`: `Produktion kör commit` uppdaterad till `aadd9ec` (var `0bec146`). CLAUDE.md = oförändrad storlek.
- `output/korningar/636/rapport.md` (den här filen) + `output/e2e_prod_636/` med `kor.py`, `kor_al_ap.py`, `kor_aq.py`, `fillistor_bygg.py`, `fillistor.json`, `aq_resultat.json`, renderade PNG/PDF.

---

## BAE — avslut

Status: **OK**. Nyckelord: `granska`.

- `scripts/granska.py --session 636 --bas V=3666e6e` körs separat efter docs-commit.

---

## Förslag

- Fillistor.json är byte-identisk mellan 633e och 636 trots stor refaktorering av kommunprofilerna (1090 rader borttagna, 1642 tillagda för fixture + test). Det är det starkaste beviset på att skillnadsprofil-slagningen i `profil.py` ger samma resultat för kunden — värt att notera i STATUS.md:s Nästa om det kommer liknande refaktoreringar.
- `(aq)` är dubbeldeckning med `(am)` för 0160. Overväg att slå ihop till en enda loop i framtida mallversion.
- ERROR/Traceback-ettan i 10m-fönstret efter varje deploy är nu AVVIKELSE sedan session 600. Värt att öppna en separat spec för att rotorsaka det entry:t så det försvinner.

---

## HEAD

- HEAD lokalt (main): `aadd9eca3066294527bd9df1002cf1fd32a93780` (före docs-commit).
- origin/main: `aadd9eca3066294527bd9df1002cf1fd32a93780` (före docs-push).
- VPS: HEAD på servern = `aadd9ec` efter deploy; BAD git pull nedan (efter docs-push).
