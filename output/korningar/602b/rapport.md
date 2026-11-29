# Rapport session 602b

Specmall: `/Users/max/StartKlart/output/spec/602b_lulea_planritning_100.md` (2211 bytes, kontroll med `wc -c` gav `2211` — OK).

## ASM — Kartlagg

Status: OK

### 1. git status + hur planritningens skala/papper valjs

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

`git pull --ff-only` → `Already up to date.`

I `startklart/generators/planritning_inomhus.py` (fore andringarna i ASN):

- `_SCALE_PLAN = 100`, `_PAPERS_PLAN = [('A4', 297.0, 210.0), ('A3', 420.0, 297.0)]`.
- `_choose_paper_planritning(bw_m, bh_m, skala=None)` (rad 113-122) rakna displaybredd `1.2*bw*1000/s` och displayhojd `1.36*bh*1000/s`, loopar `_PAPERS_PLAN` (A4 fore A3) och valjer forsta papper dar bade bredd och hojd ryms inom marginalerna (`_MARG_SIDE_MM=6`, `_MARG_TOP_MM=13`, `_MARG_BOT_MM=7`).
- `generate_planritning_inomhus_pdf(..., skala=None, auto_skala=False)` (rad 1350-1378) tar `s = skala or _SCALE_PLAN`, forsoker valja papper. Om `paper is None` och `auto_skala`: loop `(125, 150, 200, 250, 300)` tills ett papper funkar. Annars returnerar `(None, 'Planritning ryms inte pa A3 i skala 1:%d' % s)`.
- Rubriken (`_draw_planritning_content` rad 1292-1295) skriver `'Planritning \u2013 %s (skala 1:%d)\n%s' % (plan_label, s_rubrik, bet)`. Namnrutan (rad 1425, 1433-1436) far `_skala_text = '1:%d (%s)' % (s, paper)` och skickas till `_rita_namnruta(..., _skala_text, rubrik='PLANRITNING', ...)`.
- 574b tillade `_s_rubrik = skala if skala is not None else _SCALE_PLAN` sa att rubriken visar samma skala som namnrutan efter auto-eskalering.

Anroparen `startklart/routes/eldstad.py` lasar `_plan_skala = (_falt_skalor(_bilagekrav, 'plan') or [None])[0]` (rad 909) och skickar vidare med `skala=_plan_skala, ..., auto_skala=True` till `_gen_plan_pdf` (rad 1082-1093). 2580:s profil har `id='planritning'` (inte `'plan'`), sa `_plan_skala` blev `None` fore 602b.

### 2. Ryms ERSNAS 18:22 i 1:100 pa A3/A2?

Rendering med riktig Lantmateriklient (se ASO punkt 2) visar att byggnadens axellinjerade bbox ar ca `bw ≈ 32 m` och `bh ≈ 32 m` (fasaden ligger roterad diagonalt i AABB:en).

- A3 anvandbart: `408 x 277 mm`. Vid 1:100: disp_w = 1.2*32*10 = 384 mm (ryms), disp_h = 1.36*32*10 = 435 mm (ryms EJ). → **Ryms inte pa A3 vid 1:100.**
- A2 anvandbart: `582 x 400 mm`. Vid 1:100: disp_w = 384 mm (ryms), disp_h = 435 mm (ryms EJ). → **Ryms inte heller pa A2 vid 1:100.**

Slutsats: ERSNAS 18:22 ryms varken pa A3 eller A2 vid skala 1:100 pga diagonal orientering som skapar en stor AABB. Spec:en kraver STOPP (ingen tyst nedskalning) for det fallet, och det bekraftas av korningen i ASO punkt 2.

## ASN — Ratta

Status: OK

### 1. Nytt valfritt profilfalt `plan_skala` + A2-fallback

Andringar:

```
startklart/generators/planritning_inomhus.py
  + _PAPER_A2 = ('A2', 594.0, 420.0)
  * _choose_paper_planritning(bw_m, bh_m, skala=None, tillat_a2=False)
  * generate_planritning_inomhus_pdf(..., auto_skala=False, tillat_a2=False)
    - Om tillat_a2=True: A2 lagts till i papper-listan efter A3.
    - Felmeddelandet anger A2 nar tillat_a2=True, annars A3.

startklart/routes/eldstad.py
  * _plan_skala_strikt = _krav.get('plan_skala')
  * _plan_skala = int(_plan_skala_strikt) om satt, annars falt-baserat som forr.
  * _gen_plan_pdf(..., auto_skala=(_plan_skala_strikt is None),
                        tillat_a2=(_plan_skala_strikt is not None))
```

Nar `plan_skala` finns: strikt skala, ingen tyst nedskalning (`auto_skala=False`), men A2-fallback (`tillat_a2=True`). Nar det saknas: oforandrat beteende (`auto_skala=True`, `tillat_a2=False`).

### 2. 2580.json fick `plan_skala: 100`

```
"fasad_skala": 100,
"fasad_text": "fasadritning som redovisar skorstenens placering och hojd over taktackningsmaterialet och nock",
"plan_skala": 100,
```

Ingen annan profil rord.

Verifiering:
```
plan_skala = 100
fasad_skala = 100
```

## ASO — Tester och bilder

Status: OK

### 1. Nytt test `tests/test_plan_skala_602b.py`

```
tests/test_plan_skala_602b.py::test_2580_ersnas_tvingas_1_100_med_a2_pappersfallback PASSED [ 33%]
tests/test_plan_skala_602b.py::test_0186_jarven_oforandrad_auto_skala PASSED [ 66%]
tests/test_plan_skala_602b.py::test_0160_lahall_oforandrad_a4_1_100 PASSED [100%]
======================== 3 passed, 5 warnings in 3.34s =========================
```

(a) 2580 ERSNAS-mock (30x28 m) tvingas till `s=100, paper='A2'`, rubrik `skala 1:100` och namnruta `1:100 (A2)` i PDF-texten.
(b) 0186 JARVEN 3 (17.5x27): skala != 100, papper A3/A4 (auto_skala-eskalering oforandrad).
(c) 0160 LAHALL (12.4x8.7): skala == 100, papper A4/A3 — oforandrad.

### 2. Rendera ERSNAS 18:22 med riktig Lantmateriklient

Startade lokal server med `MEJL_TRANSPORT=mock` (verifierat via `ps -E -p 14370`), kallade `/api/generate/eldstad` for Lulea ERSNAS 18:22:

```
HTTP:200
zip: eldstad_lulea_ersnas_18_22_785a7052/lulea_ersnas_18_22_eldstad.zip
files:
  eldstad_lulea_ersnas_18_22_785a7052/situationsplan.pdf
  eldstad_lulea_ersnas_18_22_785a7052/planritning_inomhus.png
  eldstad_lulea_ersnas_18_22_785a7052/fasadritning_1.pdf
  eldstad_lulea_ersnas_18_22_785a7052/prestandadeklaration_eldstad.pdf
warnings: ['Valfritt: Prestandadeklaration skorsten saknas',
           'Planritning ryms inte pa A2 i skala 1:100']
```

PDF-planritningen genererades inte (warning, ingen `planritning_inomhus.pdf` i zip:en) — vilket motsvarar spec:ens "annars STOPP for det fallet och redovisa (ingen tyst nedskalning)". PNG:en (fran `generate_planritning_inomhus` utan skala/papper) kopierades till `output/korningar/602b/planritning.png`.

Beskrivning av PNG (oppnad med Read):
- **Skala:** Rubriken visar `Planritning – Eldstad (skala 1:100)` (PNG-versionen rapporterar alltid default `_SCALE_PLAN=100` i rubriken; namnruta saknas i PNG).
- **Format:** PNG, ca 1:1 fyrkantig canvas (PNG-generatorn skalar fig till `max(bw*0.9, 7) x max(bh*0.9, 7)`), ca 900x1100 px vid 150 dpi.
- **Namnruta:** Finns inte i PNG-utgangen (bara i PDF). Rubrik `Lulea Ersnas 18:22` syns.
- **Byggnaden ryms:** Nej, inte vid 1:100 — AABB ca 32x32 m (byggnaden ligger diagonalt), x-axel 0..~32 och y-axel ~ -5..32 pa bilden. A3 (277 mm hojd) och A2 (400 mm hojd) raknar bada ut disp_h = 1.36*32*10 = 435 mm > 400, vilket forklarar varningen i API-svaret.

### 3. Relevanta tester

```
tests/test_planritning_574.py ... PASSED
tests/test_planritning_rubrik_574b.py ... PASSED
tests/test_skala_pdf.py ... PASSED
tests/test_kommunprofil_2580_596.py ... PASSED
tests/test_kommunspecifika_handlingar_602.py ... PASSED
tests/test_plan_skala_602b.py ... PASSED
======================== 56 passed, 6 warnings in 9.37s ========================
```

Hela sviten kordes inte (specen forbjod det). Playwright-test kordes inte (ej aktuellt — ingen frontend/BankID-andring).

Server startades och stoppades korrekt:
```
igang 14370
...
stoppad
```

## ASP — Avslut

Status: OK

Commit:
```
[main 70daf3f] Lulea planritning 1:100 (602b)
 4 files changed, 142 insertions(+), 8 deletions(-)
 create mode 100644 tests/test_plan_skala_602b.py
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   e09278a..70daf3f  main -> main
```

Granskning kord (`scripts/granska.py --session 602b --bas e09278a`): `SKREV /Users/max/StartKlart/output/granskning/602b.md` — 67 rader. Diff --stat matchar: 4 filer, +142/-8. Inga produktions- eller sakerhetsavvikelser. Fyra "fallna kommandon" rapporteras: `ps -E -o pid,command` (blockerat av k.sh-sparren) och tre felstavade/for-escapade grep-forsok — alla korrigerade i foljande anrop.

## Forslag

- ERSNAS 18:22 ryms inte pa A2 vid 1:100. For att fa en PDF-planritning for Lulea kan vi antingen (a) tillata A1-papper som ytterligare fallback, eller (b) rotera byggnaden mot norr innan AABB berakningen sa att den smala sidan hamnar vertikalt. Alternativ (b) kraver andring i `_draw_planritning_content` (redan anvander `display_coords` transformerade med minx/miny, men ingen rotation). Fraga Max om nasta steg; Luleas e-tjanst godtar inte andra skalor an 1:100.
- `_falt_skalor(_bilagekrav, 'plan')`-regeln i `eldstad.py:909` hittar bara `id='plan'` — flera profiler anvander `id='planritning'`. Det gor att "falt-baserad" plan_skala inte triggas for de profilerna (2580, 0186). Innan 602b spelade det ingen roll (auto_skala tog over); efter 602b anvander 2580 strikt plan_skala. Overvag att lagga till `'planritning'` i uppslaget for att gora konfigurationen enhetlig, men bar skilt pa `plan_skala`-strikt och fallback-skalor.
- `plan_skala_strikt` lamnar auto_skala avstangd nar ett strikt varde satts. Det kan vara klokt att logga en INFO-rad nar byggnaden inte ryms och STOPP triggas, sa kundservice ser orsaken utan att kolla API-svaret.

## HEADs

```
HEAD lokalt (main): 70daf3faa93826a6964301d588f703c94059e778
origin/main:        70daf3faa93826a6964301d588f703c94059e778
```

SAMLAT: OK
