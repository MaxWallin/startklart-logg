# AVSLUTSRAPPORT — Session 434 (Regelgaranti: spärrar 1-4)

Spec `output/spec/434_regelgaranti_sparrar.md` (5593 B). Dagsession på main, ingen deploy. Alla spärrar byggda, befintliga sneddragningstester oförändrade (assert-rader orörda) — fixtur sätter `skorsten_genomforing` till `facit`. Lokal server användes under hela PS.

## PP — baslinje och berörda tester

Status: OK. BASLINJE OK.

```
$ git switch main
Already on 'main'
$ git pull --ff-only
Already up to date.
$ git rev-parse HEAD
0b66249dbe05020b9a4c9215f56fa904d702613f
$ git rev-parse origin/main
0b66249dbe05020b9a4c9215f56fa904d702613f
$ ls output/ko/430/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

Grep i `tests/` efter `genomforing|a_punkt|sneddras|A-punkt|avstand_cc_nock`:

```
tests/test_genomforing_410.py       (Tillåten)
tests/test_steg4_rader_414.py       (Tillåten)
tests/test_rattning_411.py          (Tillåten)
tests/test_rattning_425.py          (UTANFÖR Tillåtna — men asserterar att A-punkt INTE syns vid befintlig; förutsätter alltså ingen sneddragning, så det är kompatibelt med utkast-läget)
tests/test_fasad_takbelaggning_326.py (Tillåten)
tests/test_befintlig_skorsten_424.py (Tillåten)
```

Ingen fil utanför Tillåtna-raden förutsätter sneddragning.

## PQ — spärr 1 (regelmönster) och spärr 2 (regelregister)

Status: OK. Nyckelord: regelregister.

**Spärr 1**: `tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster` scannar `startklart/` + `static/` (ej `tests/`) efter mönster PBL/PBF/BBR/BFS/EKS/NVI/SFS/"Lag 20"/"kap."/" kap "/§/"EN 1xxx"/GDPR/"plan- och bygg" och jämför mot frusen lista `data/regler/_sparrar/kanda_forekomster.json` (89 träffar, byggd via `scripts/bygg_kanda_forekomster.py`).

**Spärr 2**: `startklart/regelregister.py` validerar att varje `data/regler/<id>.json` har `kalla.{dokument,citat,utgivare}` (dokument måste ligga under `docs/regler/`), `version`, `ikraft`, `senast_kontrollerad`, `kontrollerad_av`, `status ∈ {facit,utkast}`.

Kontrollerad_av per regel:
- `kontrollplan_eldstad` = `Åkersberga Vedspisar (kontrollplan), 2026-11-05`
- `skorstenshojd_nvi3000` = `NVI 3000-dokumentet via Åkersberga Vedspisar, 2026-11-05`
- `skorsten_genomforing` = `ingen (utkast)`

```
$ python3 -m pytest tests/test_regelgaranti_434.py tests/test_regelregister.py -q
25 passed in 0.67s
```

## PR — spärr 3 (utkast) och spärr 4 (hook)

Status: OK. Nyckelord: utkast.

**Spärr 3**: `startklart/rules/skorsten_genomforing.py:genomforing()` returnerar `px=x, py=y, a_punkt_m=0.0, orsak=None, text=None` när `regelregister.las(_REGEL_ID)['status'] != 'facit'`. cc-mått och NVI-beräkning oförändrade (ligger i `startklart/rules/nvi3000.py`). `test_regelgaranti_434::test_sparr3_ingen_utkast_i_kundhandling_utan_undantag` kontrollerar att ingen regel med `status='utkast'` används i kundhandling utan post i `data/regler/_sparrar/undantag.json` (tom lista nu).

**Spärr 4**: `scripts/hooks/sparra_kommando.py` spärrar `Edit`/`Write`/`MultiEdit` mot `data/regler/` och `docs/regler/` samt Bash `tee|cp|mv|rm|sed -i|>` dit, utom när en riktig prompt har `Regeländring godkänd: <id>` (båda `godkand` ASCII-form och `godkänd` med å).

```
$ python3 -m pytest tests/test_hook_regler_434.py -q
12 passed in 1.04s
```

CLAUDE.md fick en rad om regelgarantin, `docs/ref/ko.md` fick en rad under `## Spärr i hooken`.

## PS — tester och fixturer

Status: OK. Nyckelord: facit.

Tillåtna testfiler fick `autouse` monkeypatch-fixtur som sätter `skorsten_genomforing` till `status='facit'` (inga assert-rader ändrade; ingen fil tagen bort; inget skippat). Ny `tests/test_sparr3_utkast_434.py` (5 tester) provar att sneddragning saknas när `utkast` och sker när `facit`.

Full körning med lokal server (`bash scripts/k.sh bash scripts/server.sh start` utan KUNDFLODE/MEJL_AKTIV):

```
$ python3 -m pytest tests/test_sparr3_utkast_434.py tests/test_genomforing_410.py \
    tests/test_rattning_411.py tests/test_steg4_rader_414.py \
    tests/test_fasad_takbelaggning_326.py tests/test_befintlig_skorsten_424.py \
    tests/test_regelgaranti_434.py tests/test_regelregister.py \
    tests/test_dockerbild_422.py tests/test_hook_sakerhet_413.py \
    tests/test_frontend_kontrakt.py tests/test_docs_storlek.py \
    tests/test_hook_regler_434.py -q
206 passed, 6 warnings in 176.97s (0:02:56)
```

0 failed, 0 skipped.

## PT — bilder och avslut

Status: OK. Nyckelord: granska.

`scripts/bilder_434.py` genererade i `output/e2e_434/`:

```
$ ls output/e2e_434/
fasadritning_gavel_nock.pdf        (14 937 B)
fasadritning_gavel_nock_150dpi.png (76 390 B)
steg4_nock_dator.png               (93 124 B)
```

`fasadritning_gavel_nock_150dpi.png` visar fasad långsida + gavel (A3 1:100). Eldstad på nocklinjen (6,2, 4,35). Skorstenen ritas rakt upp från nockens topp — ingen sneddragning, ingen A-punkt-linje. Textblock Skorsten: `Krav enligt NVI 3000 (fall 1): minst 1,0 m över taktäckningen, minst 0,4 m över nock`. Måtten `Vägg 2,75 m`, `Nock 4,92 m`, `Skorstenens topp 5,92 m`, `Skorsten över nock 1,00 m`, `Skorsten över takbeläggning 1,00 m` syns. `meta['a_punkt_m']=0.0, meta['genomforing_orsak']=None` (exakt Spärr 3-beteendet).

`steg4_nock_dator.png` är en Playwright-körning (1440×900, mockad `unpkg.com`) med fastigheten Täby Lahäll 12:9 och eldstad `invandig`, `skorsten_y=4.35` (nocklinjen). Förhandsvisningen visar fasadritningens thumbnail och den gröna statusraden `Skorstenen står där du placerade eldstaden` — ingen A-punkt-text någonstans på sidan.

Commit + push:

```
$ git commit -m "434: regelgarantin — spärrar 1-4 (pattern, schema, utkast, hook)"
 22 files changed, 1504 insertions(+), 24 deletions(-)
$ git push origin main
   0b66249..8920bb2  main -> main
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ python3 scripts/granska.py --session 434 --bas 0b66249dbe05020b9a4c9215f56fa904d702613f
SKREV /Users/max/StartKlart/output/granskning/434.md
$ bash scripts/server.sh status
stoppad
```

Fallna kommandon (ur `output/granskning/434.md`):

- 2026-11-06T20:15:18Z  `ls data/regler/_undantag.json` — filen fanns inte vid det tillfället (skapades senare)
- 2026-11-06T20:38:09Z  `python3 -m pytest tests/test_regelgaranti_434.py tests/test_regelregister.py -q` — 8 failed för att _kanda_forekomster.json och _undantag.json låg i `data/regler/` direkt (de togs upp av `test_regelregister.py::_alla_filer`). Rättat genom att flytta till `data/regler/_sparrar/` (subkatalog filtreras bort av `.endswith('.json')`)
- 2026-11-06T20:38:55Z  `git mv data/regler/_kanda_forekomster.json data/regler/_sparrar/kanda_forekomster.json` — filen var aldrig tracked. Rättat med vanlig `mv`
- 2026-11-06T20:43:55Z  `timeout 240 python3 ...` — `timeout` finns inte på macOS; körde om utan prefix
- 2026-11-06T20:47:15Z  `python3 -m pytest tests/test_sparr3_utkast_434.py -q` — `_bygg_fasad_dict` har annan signatur än förväntat; testet skrevs om att bara läsa `meta`
- 2026-11-06T20:49:56Z  `ls scripts/e2e_410.py scripts/e2e_424.py` — filerna finns inte (orientering)
- 2026-11-06T20:50:07Z  `grep -rn get_pixmap\|png scripts/e2e_410*.py ...` — glob tom pga filerna saknas
- 2026-11-06T20:55:02Z  `pytest tests/test_docs_storlek.py` — CLAUDE.md blev 30 208 B efter tillägget, maxgräns 30 000 B. Rättat genom att komprimera regelgaranti-raden till 29 984 B

## HEAD lokalt och origin/main

```
$ git rev-parse HEAD
8920bb277006572a1aa13b4dc4611a27fdb6df86
$ git rev-parse origin/main
8920bb277006572a1aa13b4dc4611a27fdb6df86
```

VPS: ej kontrollerad.

## Förslag

1. `test_regelregister.py`'s `_alla_filer()` använder `os.listdir()` direkt — ersätt med `regelregister.alla()` så att underscore-filer filtreras på ett ställe. Nytta: nya support-filer i `data/regler/` kan ligga där utan att bryta scheman-testerna. Risk: liten, men ändrar tests utanför Tillåtna-raden så kräver Max godkännande.
2. `_sparr_regel_bash` i hooken skulle kunna återanvända `_alla_sub_kommandon` i stället för egen tokenisering, för att följa samma mönster som credential/processdödande-spärren. Nytta: en källa; fångar också `bash -c '...'`-inbäddad regel-skrivning. Risk: fler falska positiv initialt — testerna i `test_hook_regler_434.py` behöver utökas.
3. Lägg till `test_regelregister.py` som del av en `regelsparrar`-mark, så att gränsen för `_sparrar/` (subkataloger bortfiltreras) blir dokumenterad i testfiler, inte bara i memorering. Nytta: framtida chatt med nya support-filer undviker det 8-tester-fall jag träffade i början.
