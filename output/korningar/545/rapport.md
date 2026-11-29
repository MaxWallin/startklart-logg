# Avslutsrapport session 545 — Deploy av 544 (skorstenshojd: avrundningsmarginal)

Spec: `output/spec/545_deploy_skorsten.md` (5052 B). DEPLOY_GODKAND.

## AGP — forkontroll (OK)

`output/ko/544/KLAR` finns. Beslutslogg har rad `2026-11-15 18:10 — Claude: 544 granskad, godkänd`.

```
$ bash scripts/k.sh git -C /Users/max/StartKlart log --oneline 6a8d0c0..HEAD
605b354 docs: uppdatera CLAUDE.md och STATUS.md
3b92aa1 544: skorstenshojd — 0,005 m avrundningsmarginal i NVI-jamforelsen
```

Diff mot migrations/requirements/docker-compose/Dockerfile/.dockerignore/data/regler/scripts/hooks: tomt.

Sviten (`bash scripts/svit.sh 545`):
```
FAS A RESULTAT: passed=3839 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=64 failed=2 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=66 failed=2 errors=0 skipped=0
SVIT RESULTAT: passed=3905 failed=3 errors=0 skipped=9
```

Jamfort med gransen: passed=3905 ≥ 3803 (+102). errors=0. skipped=9 ≤ 10.

3 fallna testfiler omkorda en gang per regeln:
```
tests/test_etiketter_overlapp_362.py (Fas A, undantag): 4 passed in 51.28s
tests/test_skorsten_nock_475.py (Fas B KUNDFLODE=1):   3 passed
tests/test_mejl_kund_542.py (Fas B KUNDFLODE=1+mock):  9 passed in 61.53s
```

Obligatoriska KUNDFLODE-1-filer (519/529/528b/531/532/533/537/538/522 + 8 fran 539 + 370 + 541 + 541_playwright + 542 + 544):
```
============ 224 passed, 4 skipped, 6 warnings in 628.21s (0:10:28) ============
```

AVVIKELSE: `test_mejl_kund_542::test_k_riktigt_generate_lokal_server` foll i Fas B1 fast MEJL_TRANSPORT satts — testet kraver explicit `MEJL_TRANSPORT=mock` (kand fran 543 AGH).

Nyckelord: passed.

## AGQ — deploy (OK)

Serverns HEAD fore: `6a8d0c0`.

```
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
0
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
0
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
0
$ ssh root@89.167.47.25 'df -h /'
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  9.6G  74% /
```

Mejlkontroll fore bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Volym output i compose:
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE kvar: bara `volumes:`-radrubrik, ingen bestandig output-mapp (kand rest fran 536c AFX).

Tagg satt: `startklart-web:fore545`.

Deploy:
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
Updating 6a8d0c0..605b354
Fast-forward
...
605b354

real	0m8.453s
```

Mejlkontroll efter bygget: oforandrat (KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN=finns).

```
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
Python 3.12.16
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
data/regler: _sparrar + 7 regel-JSON
docs/regler: kallor + 5 markdown/foto
static/img:  skorstenshojd_branschstandard.svg, takform
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
Inga okorda migrationer.
$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
0
```

`/health` = 200 (https://startklart.ai) direkt efter deploy.

Nyckelord: migrations.

## AGR — kontroll efter deploy (OK)

e2e-skript `output/e2e_prod_545/kor.py` (requests, inget mejl, ingen webblasare). Full logg i `output/e2e_prod_545/log.txt`.

**(a-c)** preview cc=3,66 m, PNG 2480x3506 (hojd>bredd), varmup+generate 200 (5,48 s), 9 `/health`-svar 0,236-0,565 s (alla < 1,5 s), zip 6 filer, fasadritning 2 A3 (420,00x297,00 mm), F-01/F-02, `Lahäll 12:9`+`Täby kommun`, cc PDF=preview diff 0,0000, `Planskiss 1:200`, `Skorstenen under nock`.

**(b)** Kontrollplan: ingen `Vedspisar`/`Åkersberga`, `Källa:`-rad finns.

**(d)** Leaflet 1.9.4: `/static/vendor/leaflet/1.9.4/leaflet.js` i HTML, inget `unpkg`; sha256 av leaflet.css + leaflet.js + 5 bilder matchar `SHA256SUMS` i repot.

**(e)** `?v=20261115a` i HTML == main index.html. `t.ex. BRYGGAN` finns, ingen `STOCKHOLM`. `id='eld-kund-btn'`+`Skicka handlingarna till kunden`+`id='eld-zip-link'`. eldstad.js har `innervagg_avstand_m` + `V\u00e4nster och h\u00f6ger r\u00e4knas`.

AVVIKELSE (kand fran 536c/543): `Justera skorsten`/`Justera tak` sitter i `static/index.html` som section-labels, inte i `eldstad.js` — spec-raden avviker fran koden. Forvantat eldstad.js-forekomst, fick index.html-forekomst.

**(f)** NVI 3000 `yttermatt_bredd_m=0.224`.

**(g)** generate NVI 3000 (`5d2268ef`) + innervagg hoger 0,60 m: planritning + fasadritning innehall OK.
```
planritning: PLANRITNING, A-01, Täby kommun, 0,60 m, sett framifrån  (ingen Stockholm)
fasadritning: Skorsten 0,22 m, Täby kommun
```
Bilder (120 dpi) lasta av Claude:
- `2_Planritning_sida1.png`: A3 1:100, Lahall 12:9-polygon, flamsymbol i SO-hornet med etiketter `0,0 m` (yttervagg) och `0,60 m` (innervagg), rad `Innervägg 0,60 m söder om eldstaden (höger sett framifrån).`, namnruta A-01 Täby kommun.
- `3_Fasadritning_g_sida1.png`: FASAD MOT ÖSTER (A), Långsida 1:50, Skorsten-etikett `0,22 m`, nock +4,92, takfot +2,70, Skorstenens topp 4,38 m, Skorstenen under nock 0,54 m, ANMARKNINGAR: NVI 3000 fall 2 + Not 1 + Allmänt, nyckelplan + A-pil.

**(h)** DoP skorsten sha256:
```
DoP skorsten sha256 (zip) = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
DoP skorsten sha256 (DB)  = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
```

**(i)** `/api/mejl/kund/skicka` med `'a b@x'`:
```
status=400 body={"detail":"Ogiltiga tecken i e-postadress"}
```

**(j)** Skarmbildens fall (syntetisk 10x8,70 rektangel, sadeltak 27°, vagg 2,70, placement 5,0/3,58 → cc=0,77 m, NVI 3000, befintlig 1,0 m uppmatt):
```
(j1) 1,0 m:  preview meta.uppfyllt=True  nvi_fall=1  over_tak=1.0  (cc=0.77)
     lokal rita_fasadritning: uppfyllt=True marginal=-0.005; PDF utan 'Uppfyller inte kravet'
(j2) 0,95 m: preview meta.uppfyllt=False over_tak=0.95
```
544-fixen verifierad i produktion.

Nyckelord: e2e_prod_545.

## AGS — dokumenten (OK)

STATUS.md: ny `## Session 545` overst (19864 B, under 20000). Session 542 flyttad till `docs/status_arkiv.md`. `Senast uppdaterad: 2026-11-15 (session 545)`.

CLAUDE.md: `Produktion kor commit 605b354 sedan 2026-11-15 (session 545)`.

`scripts/spegla_docs.py`: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.

Commit + push:
```
[main 2c43388] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 76 insertions(+), 49 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   605b354..2c43388  main -> main
```

VPS git pull (AGS-kommandot):
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating 605b354..2c43388
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 77 ++++++++++++++++++++--------------------------------
 docs/status_arkiv.md | 46 +++++++++++++++++++++++++++++++
 3 files changed, 76 insertions(+), 49 deletions(-)
```

Nyckelord: COMMITS.

## AGT — avslut (OK)

Granskningsrapport skriven: `output/granskning/545.md`.

Fallna kommandon enligt granskningen (alla forvantade):
- `pytest ... test_skorsten_bredd_529.py ...` (exit 4, `no tests ran` — tom match vid tidig exploration).
- `python3 -m pytest tests/test_docs_storlek.py -v` (exit 1, `1 failed, 4 passed`) fore storlekskrympning; efter krympning: 5 passed.
- `ls -la` (fel flagga-ordning pa Mac).
- `git add output/docs/` (ignorerad path — spegla-filer).
- `cat .../produktionskommando.py` (fel sokvag, finns i `scripts/`).
- `python3 output/e2e_prod_545/kor.py` (fallet 1: (j) med Lahall-polygon gav cc=3,66 i stallet for 0,77; fix: syntetisk 10x8,70 rektangel med cc=0,77. Andra korningen OK).

Inga produktionskommando-forsok utanfor prompten.

Nyckelord: granska.

## Forslag

- Utoka `scripts/svit.sh` fas B med `MEJL_TRANSPORT=mock` sa `test_mejl_kund_542.py::test_k_riktigt_generate_lokal_server` blir gront i sviten utan separat omkorning (kand fran 543 AGH).
- Ratta spec-raden i AGR (e) i framtida deploy-specar: `Justera skorsten/tak` sitter i `static/index.html` som section-labels, inte i `eldstad.js`.
- Lagg till bestandig volym for `output/kund_lankar/` + korningsmapparna i `docker-compose.yml` (kand rest fran 536c AFX).
- Regeltolkning oppen (fran 544 AGO): harmonisera matpunkt for `_takbelaggning_hojd` (ritningen anvander skorsten-bredd 0,25 m, NVI-kravet anvander fotavtryck 0,50 m). Alt A eller Alt B i 544 Forslag — Max avgor.

## HEAD

- Lokalt: `2c43388`
- origin/main: `2c43388`
- VPS: `2c43388` (utdata fran AGS `ssh ... git pull` ovan: `Updating 605b354..2c43388` → VPS nu pa 2c43388)
