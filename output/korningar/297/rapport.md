# AVSLUTSRAPPORT Session 297

## WU — baslinje

Krav: `output/ko/296/KLAR` finns, `git switch main` + `git pull --ff-only`, HEAD = origin/main, baslinje OK, grep 282, SELECT av fyra F 100-id.

```
$ ls output/ko/296/KLAR
-rw-r--r--  1 max  staff  149 Oct 27 14:34 output/ko/296/KLAR
```

```
$ git switch main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```

```
$ git log -1 --format='%H %s' && git log -1 origin/main --format='%H'
2f51d5bbdff63f576b970e46f48a32fed6a87705 feat(session296): 11 Jotul 150 mm enligt tillverkarens mejlsvar
2f51d5bbdff63f576b970e46f48a32fed6a87705
```

```
$ python3 scripts/baslinje.py --head 2f51d5bbdff63f576b970e46f48a32fed6a87705
BASLINJE OK
```

Grep: 282 exponerar `rokror_endast_ytterdiameter` i `startklart/routes/produkter.py:69`. `eldRokrorForifyll` i `static/js/eldstad.js:2178` valjer text — gren via `endastYtter` + `kalla`.

SELECT de fyra F 100-id (rokror_diameter_mm, kalla):
```
b1c1c214-5a70-4783-921c-56a0c255bfc5 Jotul F 100 ECO 2 LL    EN 16510-2-1:2022 150 manuell
74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f Jotul F 100 ECO 2 LL SE EN 16510-2-1:2022 150 manuell
ab255dd2-c278-46da-9526-b7d6a7c95724 Jotul F 100 ECO.2 LL    EN 13240:2003     150 manuell
78ca984a-aa1a-4d72-b90b-ad599b38984c Jotul F 100 ECO.2 LL SE EN 13240:2003     150 manuell
```

Alla fyra har 150 mm lokalt (296 ar speglat), ingen testprodukt behovdes.

```
BASLINJE
```

Status: OK.

## WV — alternativet i steg 2

Krav 1-3: datafil + routes-falt `rokror_alternativ_mm` + eldstad.js text + Justera + bilder.

Datafil `startklart/data/rokror_alternativ.json` (4 produkt-id → 125). `startklart/routes/produkter.py` laser filen vid import och exponerar faltet `rokror_alternativ_mm` i `_bygg_eldstad_post` (null for andra). `static/js/eldstad.js`: `eldRokrorForifyll` tar nytt argument `alternativMm` och visar texten `Rokrorsdiameter {mm} mm ({alt} mm gar ocksa enligt tillverkaren)` nar den finns. `eldKundflodeApplyRegister` tar nytt argument `harAlternativ` och visar `eld-rokror-wrap` aven nar registret har varde, om alternativ finns.

API-kontroll (curl mot lokal server):
```
F 100 ECO 2 LL    b1c1c214-5a70-4783-921c-56a0c255bfc5 150 125
F 100 ECO 2 LL SE 74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f 150 125
F 100 ECO.2 LL    ab255dd2-c278-46da-9526-b7d6a7c95724 150 125
F 100 ECO.2 LL SE 78ca984a-aa1a-4d72-b90b-ad599b38984c 150 125
```

Bilder (Chrome via Playwright, lokal server, `startEldstad()` → `eldWizStep(2)` → Jotul F 100 ECO.2 LL):
```
f100_rokror_dator.png 189292 bytes
f100_rokror_iphone.png 174930 bytes
```

Beskrivning (lasta med Read):
- `f100_rokror_dator.png` (1280x900): steg 2 synlig. Varumarke `Jotul` aktivt, modell `F 100 ECO.2 LL` vald. Specs ur registret (effekt 4,8 kW, verkningsgrad 80 %, rokgastemp 320 °C, vikt 69 kg, DoP-nummer). Raden `Rokrorsdiameter 150 mm (125 mm gar ocksa enligt tillverkaren)` syns med `Justera`-lanken till hoger. Konstruktion, rokkanal och entreprenor-falt visas som vanligt.
- `f100_rokror_iphone.png` (390x844): samma rad syns pa smal viewport, Jotul vald i varumarkesraden, F 100 ECO.2 LL i modell-select, forifylld text med `Justera`-lanken synlig under rubriken `Rokrorsdiameter`.

Nyckelord: rokror_alternativ_mm.

Status: OK.

## WW — tester och avslut

Nytt `tests/test_rokror_alternativ_297.py` (7 tester): API ger 125 for de fyra F 100-id och null for Jotul F 305 B + alla Contura; UI dator visar texten exakt; UI iPhone 390x844 visar texten; annan modell (Contura 510 Style) saknar 125 mm-tillagget; Justera andrar vardet fran 150 till 125.

```
$ python3 -m pytest tests/test_rokror_alternativ_297.py -v
tests/test_rokror_alternativ_297.py::test_api_jotul_f100_har_alternativ_125 PASSED [ 14%]
tests/test_rokror_alternativ_297.py::test_api_jotul_annan_har_inget_alternativ PASSED [ 28%]
tests/test_rokror_alternativ_297.py::test_api_contura_har_inget_alternativ PASSED [ 42%]
tests/test_rokror_alternativ_297.py::test_ui_dator_visar_125_mm_tillagget_for_f100 PASSED [ 57%]
tests/test_rokror_alternativ_297.py::test_ui_iphone_visar_125_mm_tillagget_for_f100 PASSED [ 71%]
tests/test_rokror_alternativ_297.py::test_ui_annan_modell_har_inte_125_mm_tillagget PASSED [ 85%]
tests/test_rokror_alternativ_297.py::test_ui_justera_andrar_vardet_for_f100 PASSED [100%]
======================== 7 passed, 1 warning in 54.48s =========================
```

Hela sviten mot nystartad lokal server (default-miljo, nohup + disown, sleep 500 x 4):
```
2762 passed, 5 skipped, 57 warnings in 2333.78s (0:38:53)
```
0 fel.

Fallna kommandon under sessionen (ur `output/granskning/297.md`):
- 2026-10-27T13:35:26Z  exit=2  `python3 scripts/baslinje.py 2f51d5bb` — fel flagga, kordes om med `--head 2f51...`.
- 2026-10-27T13:38:00Z  exit=1  `python3 output/korningar/297/skarmbilder.py` — iterering tills Playwright-flodet fungerade (pilot-kodruta/forifylld dold tills `eldWizStep(2)` kordes efter varumarkesval).
- 2026-10-27T13:39:23Z  exit=1  `python3 output/korningar/297/skarmbilder.py` — samma.
- 2026-10-27T13:40:32Z  exit=1  `python3 output/korningar/297/skarmbilder.py` — samma.
- 2026-10-27T13:42:45Z  exit=1  `python3 output/korningar/297/skarmbilder.py` — samma.
- 2026-10-27T13:44:30Z  exit=1  `python3 output/korningar/297/skarmbilder.py` — samma (sista fallet; nasta korning gav 2 PNG-filer).

STATUS.md: session 297 overst, `Senast uppdaterad: 2026-10-27 (session 297)`; session 293 flyttad till `docs/status_arkiv.md` overst. STATUS.md 16288 bytes.

```
$ python3 -m pytest tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
============================== 5 passed in 0.12s ===============================
```

Commit + push:
```
$ git commit -m "feat(session297): Jotul F 100 ECO.2 forifyll 150 mm med 125 mm alternativ-text"
[main 331d4fe] feat(session297): Jotul F 100 ECO.2 forifyll 150 mm med 125 mm alternativ-text
 6 files changed, 265 insertions(+), 18 deletions(-)

$ git push origin main
   2f51d5b..331d4fe  main -> main
```

```
$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:
```
$ bash scripts/server.sh stop
```

```
$ lsof -i :8000 || echo 'port 8000 fri'
port 8000 fri
```

Granska:
```
$ python3 scripts/granska.py --session 297 --bas 2f51d5b
SKREV /Users/max/StartKlart/output/granskning/297.md
```

Nyckelord: granska.

Status: OK.

## Förslag

- `scripts/baslinje.py` tar `--head <sha>`, men det ar latt att skriva bara `python3 scripts/baslinje.py <sha>` som faller med exit 2. En positional + alias till `--head` skulle undvika ett falla kommando per session (nytta hog, risk minimal).
- Datafilen `startklart/data/rokror_alternativ.json` lagger uppgifter om alternativa rokrorsdiametrar i repot. Nar den vaxer till > ~10 modeller bor den flyttas in i produktspecsen (`specs.rokror_alternativ_mm`) och exponeras samma vag — tills vidare duger JSON-filen.
- Playwright-skarmbildsskripten i `output/korningar/<NNN>/skarmbilder.py` duplicerar `_ny_ctx`, `_goto`, `_logga_in` och viewport-paren. En gemensam `scripts/skarmbild_hjalp.py` skulle korta nya skript och minska risken for sma skillnader mellan sessioner.

---

HEAD lokalt: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
origin/main: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
VPS: ej kontrollerad.
