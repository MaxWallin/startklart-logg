# Session 684 - Avslutsrapport

Deploy av 683 (larm vid onormal anvandning per pilotkod) + `LARM_MEJL_TILL` i `/opt/startklart-secrets/mejl.env`. Max 'DEPLOY_GODKAND' 2026-11-28 i chatten. V = fd177e3.

## BFS - forkontroll
Status: OK

Specifikationens storlek (wc -c):

```
    4123 /Users/max/StartKlart/output/spec/684_deploy_larm.md
```

`git log --oneline fd177e3..HEAD`:

```
a743ab7 Ko 683: larm vid onormal anvandning per pilotkod
```

`git diff --stat fd177e3..HEAD` (alla filer i vitlistan):

```
 startklart/config/__init__.py |   4 ++
 startklart/skydd/larm.py      | 132 ++++++++++++++++++++++++++++++++++++++
 startklart/skydd/tak.py       |   4 ++
 tests/test_larm_683.py        | 145 ++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 285 insertions(+)
```

`git diff --stat fd177e3..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/`:

```
(tom)
```

`output/korningar/683/rapport.md` slutar `SAMLAT` (sista radavsnittet ar `## Forslag` fore - `SAMLAT` innan):

```
SAMLAT
```

Sviten `bash scripts/svit.sh 684` (EXAKT EN GANG):

```
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4572 failed=0 errors=0 skipped=10
```

(Fas A 4496/0 enligt summan.)

Separata grona (8 testfiler):

```
tests/test_minifiering_680.py .......                                    [ 95%]
tests/test_cacheversion_519.py ..                                        [100%]
======================== 42 passed, 1 warning in 8.10s =========================
```

Nyckelord: passed

## BFT - deploy
Status: OK

Serverns HEAD fore (V):

```
fd177e3
```

`docker compose logs web | grep -c "discarding closed connection"`:

```
0
```

`docker compose logs web | grep -c "DB-fel pa forsta forsok"`:

```
0
```

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (fore):

```
0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  5.8G  84% /
```

Anvandning (las-bar, FORE bygget, sparad i `output/e2e_prod_684/anvandning.txt`):

```
     31 2026-11-28 <hash> eldstad 0160
      5 2026-11-28 <hash> eldstad 2321
      4 2026-11-28 <hash> mejl_kund
      3 2026-11-28 <hash> eldstad 2580
      2 2026-11-28 <hash> eldstad 0115
      2 2026-11-28 <hash> eldstad 0117
      2 2026-11-28 <hash> eldstad 0123
      2 2026-11-28 <hash> eldstad 0162
      2 2026-11-28 <hash> eldstad 0163
      2 2026-11-28 <hash> eldstad 0180
      2 2026-11-28 <hash> eldstad 0186
      2 2026-11-28 <hash> eldstad 0188
      1 2026-11-28 <hash> eldstad 2380
```

Kopia av `/opt/startklart-secrets/mejl.env`:

```
kopia=ok
```

`LARM_MEJL_TILL`-raden tillagd (saknades fore, `grep -c "^LARM_MEJL_TILL="`):

```
1
```

Tagg `startklart-web:fore684` satt (ingen utdata).

`git pull && time docker compose up -d --build && git rev-parse --short HEAD`:

```
From https://github.com/MaxWallin/StartKlart
   fd177e3..a743ab7  main       -> origin/main
Updating fd177e3..a743ab7
Fast-forward
 startklart/config/__init__.py |   4 ++
 startklart/skydd/larm.py      | 132 ++++++++++++++++++++++++++++++++++++++
 startklart/skydd/tak.py       |   4 ++
 tests/test_larm_683.py        | 145 ++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 285 insertions(+)
 ...
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
a743ab7
 Container startklart-web-1  Started

real	0m9.368s
user	0m0.379s
sys	0m0.190s
```

Env efter bygget (via `docker compose exec`):

```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
LARM_MEJL_TILL=finns
```

Forvantat MEJL_TRANSPORT=rest, fick rest. Alla hemligheter: finns.

`python3 --version`:

```
Python 3.12.16
```

`migrate.py --dry-run` (korrs INTE):

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Forvantat exakt 006 okord, fick 006. OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (efter):

```
1
```

Nyckelord: migrations

## BFU - kontroll efter deploy
Status: OK

`output/e2e_prod_684/kor*.py` (requests, cacheversion `20261128a`, mall `output/e2e_prod_682/`).

(a)-(bd) kordes med samma resultat som 682 BFM (identiska forvantade utfall, AVVIKELSE h/k/l/ac enligt kanda, AVVIKELSE-min for minifierad eldstad.js).

(be) nytt:

```
(be) OK: status=200 radbrytningar=1 bytes=127423 kallbytes=184162 kvot=0.69
(be) OK: innehaller 'eldUpdateRokkanal', 'startEldstad', 'eldFetchKommunkrav'
```

(bf) nytt:

```
(bf) admin_dop.js OK: status=200 radbrytningar=1 bytes=34457
(bf) api.js OK: status=200 radbrytningar=1 bytes=25
(bf) attefall.js OK: status=200 radbrytningar=1 bytes=5641
(bf) byggval.js OK: status=200 radbrytningar=1 bytes=3088
(bf) eldstad.js OK: status=200 radbrytningar=1 bytes=127423
(bf) kommuner.js OK: status=200 radbrytningar=1 bytes=9752
(bf) map.js OK: status=200 radbrytningar=1 bytes=10360
(bf) pilot.js OK: status=200 radbrytningar=1 bytes=1812
(bf) pilotkoder.js OK: status=200 radbrytningar=1 bytes=3060
(bf) rivning.js OK: status=200 radbrytningar=1 bytes=17454
(bf) solceller.js OK: status=200 radbrytningar=1 bytes=13035
(bf) ui.js OK: status=200 radbrytningar=1 bytes=10784
(bf) wizard.js OK: status=200 radbrytningar=1 bytes=5526
(bf) OK: serverad / innehaller v=20261128a och saknar v=20261127k
```

(bg) nytt - larm/mottagare-kontroll (e2e-koden ar i `TAK_UNDANTAG`, larmar aldrig):

```
0
0
```

Forvantat 0 larm, 0 mottagare-saknas. OK.

Spar-logg efter genereringarna:

```
44
[spar] typ=eldstad kommun=0160 ip=<hash> kod=<hash>
[spar] typ=eldstad kommun=0160 ip=<hash> kod=<hash>
[spar] typ=eldstad kommun=0160 ip=<hash> kod=<hash>
[spar] typ=mejl_kund kommun= ip=<hash> kod=<hash>
[spar] typ=eldstad kommun=0160 ip=<hash> kod=<hash>
```

Fillistor sparade i `output/e2e_prod_684/fillistor.json`.
(at) anvandning: `output/e2e_prod_684/anvandning.txt` (sparad FORE bygget).

Nyckelord: e2e_prod_684

## BFV - dokumenten
Status: OK

CLAUDE.md: Produktion-raden uppdaterad till commit `a743ab7` (session 684), `LARM_MEJL_TILL` tillagd i listan over variabler i `/opt/startklart-secrets/mejl.env`.

STATUS.md: Senast uppdaterad = session 684. Nasta 1 uppdaterad med 684-deploy. Kanda rester: ny rad `LARM_MEJL_TILL` finns i /opt/startklart-secrets/mejl.env sedan 684 (namn, inte varde). Session 684 added, Session 672 flyttad till docs/status_arkiv.md.

Storlek (wc -c):

```
   19980 /Users/max/StartKlart/STATUS.md
```

Docs-commit och push:

```
[main da6f0af] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 33 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   a743ab7..da6f0af  main -> main
```

Serverns `git pull` (BFV-kommandot):

```
Updating a743ab7..da6f0af
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 33 +++++++++++++++++----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 33 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   a743ab7..da6f0af  main       -> origin/main
```

Nyckelord: COMMITS

## BFW - avslut
Status: OK

`scripts/granska.py --session 684 --bas fd177e3`:

```
SKREV /Users/max/StartKlart/output/granskning/684.md
```

`scripts/granska_kort.py --session 684 --head-fore fd177e3 --head-efter a743ab7`:

```
SKREV /Users/max/StartKlart/output/granskning/684_kort.md
```

`scripts/gallra_lokalt.py`:

```
Antal: 0
```

`scripts/spegla_docs.py`:

```
Speglat 43 filer till /Users/max/StartKlart/output/docs
```

Nyckelord: granska

## HEAD lokalt / origin / VPS
- HEAD lokalt: `da6f0af`
- origin/main: `da6f0af`
- VPS: `da6f0af` (fran BFV `git pull` radens `Updating a743ab7..da6f0af`)

## Forslag
- Larmet (683) ar nu skarpt i produktion men otestat: forsta riktiga pilotkod som overstiger 6 kommuner/dygn eller 20 genereringar/dygn ska utlosa mejl till `LARM_MEJL_TILL`. Oppna gront-blickar pa `[larm] typ=` i loggen 1-2 ganger om dagen under pilotveckan.
- `docker compose logs` visar fortfarande varningen `the attribute 'version' is obsolete`. Ingen funktionell paverkan; kan tas bort vid nasta andring av `docker-compose.yml` (men inget krav i 684).
- ERROR-rakningen efter deploy var 1 (konstant sedan 600 enligt tidigare rapporter) - ingen aktion.

SAMLAT
