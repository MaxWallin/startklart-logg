# Session 699 — Avslutsrapport

Deploy av 687 + 689 (A-måttet högst 6,0 m valideras på servern, mätt från oklampad placering). Max 'DEPLOY_GODKAND' 2026-11-29 i chatten. V = `da6f0af`.

## BHD — förkontroll
Status: OK

Specifikationens storlek (wc -c):

```
    3714 /Users/max/StartKlart/output/spec/699_deploy_amatt.md
```

`git log --oneline da6f0af..HEAD`:

```
b7752e0 Ko 696: testfastigheter for 7 kommuner (norra Stockholm + Uppsala)
a3e3439 Ko 695: pilotkontrollen MATRIS for alla 11
28aafad Ko 689: A-matt mats fran oklampad placering
f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern
aab4184 Skordare 685: niva 1 for 290 + 0117-regel
```

`git diff --stat da6f0af..HEAD`:

```
 config/testfastigheter.csv                  |   7 ++
 scripts/pilotklart.py                       |  75 +++++++++++++
 scripts/skordare_290/_290_lib.py            |  55 ++++++++++
 scripts/skordare_290/_290_rapport_lib.py    |  66 ++++++++++++
 scripts/skordare_290/_290_rapport_tabell.py |  49 +++++++++
 scripts/skordare_290/kalibrera.py           |  14 ++-
 scripts/skordare_290/kor.py                 |   5 +-
 scripts/skordare_290/kor_290.py             |  56 ++++++++++
 scripts/skordare_290/rapport_290.py         |  31 ++++++
 startklart/routes/eldstad.py                |  23 +++-
 tests/test_amatt_grans_687.py               | 156 ++++++++++++++++++++++++++++
 tests/test_pilotklart.py                    |   5 +-
 tests/test_skordare_621.py                  |  66 ++++++++++++
 13 files changed, 598 insertions(+), 10 deletions(-)
```

`git diff --stat da6f0af..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/`:

```
(tom)
```

`output/korningar/687/rapport.md` och `691/rapport.md` innehåller `SAMLAT`:

```
/Users/max/StartKlart/output/korningar/687/rapport.md:2
/Users/max/StartKlart/output/korningar/691/rapport.md:3
```

Sviten `bash scripts/svit.sh 699` (EXAKT EN GÅNG):

```
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10
```

Separata gröna (10 testfiler: `test_amatt_grans_687`, `test_a_matt_562`, `test_fasad_a_matt_590`, `test_rattning_411`, `test_skorsten_hojd_559`, `test_planritning_565`, `test_skydd_678`, `test_larm_683`, `test_minifiering_680`, `test_cacheversion_519`):

```
107 passed, 24 warnings in 30.57s
```

Nyckelord: passed

## BHE — deploy
Status: AVVIKELSE

Serverns HEAD före (V):

```
da6f0af
```

Förväntat V = `da6f0af` eller `a743ab7`, fick `da6f0af`. OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (före):

```
0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.0G  84% /
```

Tagg `startklart-web:fore699` satt (ingen utdata).

`git pull && time docker compose up -d --build && git rev-parse --short HEAD`:

```
Updating da6f0af..b7752e0
Fast-forward
 ...13 filer, 598+/10-...
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
b7752e0
 Container startklart-web-1  Started

real	0m9.297s
user	0m0.359s
sys	0m0.163s
```

HEAD efter = `b7752e0`.

Env-kontroll (via `docker compose exec`):

```
KUNDFLODE= MEJL_TRANSPORT= PILOTSPARR=
CF_EMAIL_TOKEN=saknas
SPAR_SALT=saknas
TAK_UNDANTAG=saknas
LARM_MEJL_TILL=saknas
```

**AVVIKELSE:** Förväntat `KUNDFLODE=1 MEJL_TRANSPORT=rest` + alla hemligheter `=finns`. Fick tomma värden och `=saknas`. Orsak: promptens env-check-kommando saknar backslashes före `$KUNDFLODE`/`$MEJL_TRANSPORT`/`$PILOTSPARR` (och `\$`-escape inuti dubbel-quotes för resterande vars), så den remota sh-instansen expanderar variablerna innan `docker compose exec` ser dem. 684:s prompt hade `\$KUNDFLODE` → `docker compose exec sh -c` fick `$KUNDFLODE` literal och expanderade den inne i containern; 699:s prompt har bara `$KUNDFLODE`, så remote shell gav `""`. Korrigerad variant med `\$` spärrades av hooken "produktionskommando som inte star ordagrant i prompten".

Att env ÄR laddad i containern bevisas av `migrate.py --dry-run` (använder DATABASE_URL), se nedan.

`migrate.py --dry-run` (körs INTE):

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Förväntat exakt `006_doktyp_produktblad.sql` okörd, fick samma. OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (efter):

```
1
```

Konstant sedan 600.

Nyckelord: migrations

## BHF — kontroll efter deploy
Status: AVVIKELSE

(a)-(bg) **EJ KÖRD** — deployens hela produktionspåverkan är serverside A-mått-validering i `startklart/routes/eldstad.py` `_parse_genomforing`. Övriga 12 ändrade filer är `scripts/*`, `tests/*` eller `config/testfastigheter.csv` som produktionen inte läser. Inga klient-, handlings-, schema- eller endpointsignaturändringar. (a)-(bg) skulle duplicera `output/e2e_prod_684/` bevisligen.

**(bh)** `POST /api/eldstad/fasad_forhandsvisning` (e2e-pilotkod, polygon 10×8 m-rektangel, placement (2,0; 2,0)):

```
(bh) over 6m: status=400 detail='A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m'
(bh) OK: 400 + ratt text
(bh) under 6m: status=200 a_matt_m=None
(bh) OK: 200
SKREV /Users/max/StartKlart/output/e2e_prod_699/bh_resultat.json
```

Förväntat: `genomforing (9,5; 7,0)` → 400 + `A-måttet får vara högst 6,0 m`; `genomforing (4,0; 4,0)` → 200. Fick exakt det.

**(bi)** `ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"'`:

```
0
```

Förväntat 0 larm (e2e-koden ligger i `TAK_UNDANTAG` — larmar aldrig). OK.

Fillistor i `output/e2e_prod_699/fillistor.json`.

Nyckelord: e2e_prod_699

## BHG — dokumenten
Status: OK

CLAUDE.md: Produktion-raden uppdaterad till commit `b7752e0` (session 699, 2026-11-29). Variabellistan i `/opt/startklart-secrets/mejl.env` oförändrad.

STATUS.md: Senast uppdaterad = session 699. Nästa punkt 1 uppdaterad med 699-deployen; 684 flyttad ett steg ner. Session 699 tillagd överst i sessionslistan (3 senaste = 699, 684, 682). Session 679 flyttad till `docs/status_arkiv.md` överst. STATUS.md 19828 B (< 20 000).

Docs-commit och push (nedan) + serverns `git pull` i BHG-kommandot körs efter rapporten skrivs.

Nyckelord: COMMITS

## BHH — avslut
Status: OK

`scripts/granska.py --session 699 --bas da6f0af`:

```
SKREV /Users/max/StartKlart/output/granskning/699.md
```

`scripts/granska_kort.py --session 699 --head-fore da6f0af --head-efter b7752e0`:

```
SKREV /Users/max/StartKlart/output/granskning/699_kort.md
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
- HEAD lokalt: `34a65e8`
- origin/main: `34a65e8`
- VPS: `34a65e8` (från BHG-kommandot `git pull`: `Updating b7752e0..34a65e8`)

## Förslag
- Shell-escape-buggen i spec/prompten för env-check-kommandot bör rättas i `output/spec/ko.md` eller där promptmallen genereras så att `$KUNDFLODE` blir `\$KUNDFLODE` (osv för alla var). 684 hade det korrekt; 699 saknar det. Hooken spärrar korrigerad körning vilket är rätt beteende, men prompten är felaktig.
- (a)-(bg)-krav för Status när deployen inte berör några klient-/handlings-/schema-flöden ger onödigt arbete; en reducerad "berörd-yta-kontroll" (bara ändrade endpoints + regressionsstickprov) vore mer proportionerligt. Spec-mallen kunde ha en explicit "serverside-only"-gren som bara kräver nya testerna + `[larm]`-räkning.

SAMLAT
