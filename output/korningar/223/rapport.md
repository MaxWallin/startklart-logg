# AVSLUTSRAPPORT — Session 223

Rivningsflödet: bara pilotkommuner, Nej som standard, stavning (ej deployad).

## LF — baslinje

```
$ bash scripts/k.sh git switch main
Already on 'main'

$ bash scripts/k.sh git rev-parse HEAD
df6e321e637892894c4d037b301dede7d5ebfbf0
$ bash scripts/k.sh git rev-parse origin/main
e9f6061f4e8632784f961cac0ca669636e25f0e1

$ bash scripts/k.sh git log --oneline origin/main..HEAD
df6e321 merge: natt/2026-10-20 (session 216) in i main
665c1dc docs: uppdatera CLAUDE.md och STATUS.md
73ff245 feat(session216-KA): regressionsskript fem kommuner mot lokal server

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   e9f6061..df6e321  main -> main

$ bash scripts/k.sh git rev-parse HEAD
df6e321e637892894c4d037b301dede7d5ebfbf0
$ bash scripts/k.sh git rev-parse origin/main
df6e321e637892894c4d037b301dede7d5ebfbf0
```

Rivningsflödets kommunlista byggs i `static/js/kommuner.js:302-303` (karta `rv-kommun: sorted` vs `eld-kommun: pilotSorted`). API för rivning i `startklart/routes/rivning.py:16-179` (hade ingen pilotkontroll). `Särskilda förutsättningar`-rubriken i `static/index.html:153` med tre checkboxar (`rv-lovfri`, `rv-kulturhist`, `riv-inga-sarskilda`) kopplade till `renderBedomning` i `static/js/rivning.js:60-126`.

Nyckelord: BASLINJE. Status: OK.

## LG — bara pilotkommunerna

Kodändring (`static/js/kommuner.js`):

```diff
-  var map = {'rv-kommun': sorted, 'kb-kommun': sorted,
+  var map = {'rv-kommun': pilotSorted, 'kb-kommun': sorted,
              'eld-kommun': pilotSorted, 'sol-kommun': sorted};
```

Kodändring (`startklart/routes/rivning.py`):

```python
from ..config import PILOTKOMMUNER as _PILOTKOMMUNER, PILOTKOMMUNER_TEXT as _PILOT_TEXT
...
    if kommun_kod not in _PILOTKOMMUNER:
        raise HTTPException(422, _PILOT_TEXT)
```

Testkörning:

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_pilot_223.py -v
tests/test_rivning_pilot_223.py::test_pilotkommunerna_har_fem_koder PASSED
tests/test_rivning_pilot_223.py::test_ui_rivning_dropdown_har_bara_pilotkommunerna PASSED
tests/test_rivning_pilot_223.py::test_rivning_api_422_for_ickepilotkommun PASSED
tests/test_rivning_pilot_223.py::test_eldstad_api_422_samma_text_som_rivning PASSED
========================= 4 passed, 1 warning in 1.76s =========================
```

Nyckelord: pilotkommun. Status: OK.

## LH — Nej som standard

Frågorna under `Särskilda förutsättningar` (ordagrant från `static/index.html:153-175`):

1. `Byggnaden uppfördes utan bygglov` — sub: `T.ex. friggebod, gammal komplementbyggnad uppförd före 1959`
2. `Kulturhistoriskt värdefull byggnad` — sub: `K-märkning eller i skyddat område — rivningslov krävs alltid`
3. `Nej, inget särskilt gäller` — sub: `Byggnaden har bygglov och saknar kulturhistoriskt värde`

Kodändring (`static/index.html:170`): `onchange='rivToggleInget(true)'` → `onchange='rivToggleInget(true)' checked`.

Resultat med allt Nej: `rv-lovfri=false`, `rv-kulturhist=false`, `riv-inga-sarskilda=true`, `rv-plan=true` (default). I `renderBedomning()` ger detta `else if (inom)` → `title='Rivningslov krävs'`, `docs=['situationsplan','kontrollplan_rivning','rivningsplan']`. Samma som när användaren tidigare valde Nej själv.

Testkörning:

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_default_223.py -v
tests/test_rivning_default_223.py::test_html_riv_inga_sarskilda_har_checked_som_default PASSED
tests/test_rivning_default_223.py::test_sarskilda_forutsattningar_fragor_ordagrant PASSED
tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej PASSED
========================= 3 passed, 1 warning in 15.56s =========================
```

Nyckelord: förvalt. Status: OK.

## LI — stavning

Tabell (fil, rad, före, efter) för `static/js/rivning.js`:

| Rad | Före | Efter |
|-----|------|-------|
| 27 | `Soker...` | `S\u00f6ker...` |
| 55 | `Sok fastighet` | `S\u00f6k fastighet` |
| 69 | `Ingen ansokan kravs` | `Ingen ans\u00f6kan kr\u00e4vs` |
| 70 | `Byggnaden uppfordes utan bygglov (t.ex. friggebod) — rivning ar lovfri. Dokumentera garna med foton for eget arkiv.` | `Byggnaden uppf\u00f6rdes utan bygglov (t.ex. friggebod) \u2014 rivning \u00e4r lovfri. Dokumentera g\u00e4rna med foton f\u00f6r eget arkiv.` |
| 75 | `Rivningslov kravs` | `Rivningslov kr\u00e4vs` |
| 76 | `Kulturhistoriskt vardefull byggnad — rivningslov kravs alltid, oavsett planstatus. Kontakta kommunens antikvariska radgivare innan rivning.` | `Kulturhistoriskt v\u00e4rdefull byggnad \u2014 rivningslov kr\u00e4vs alltid, oavsett planstatus. Kontakta kommunens antikvariska r\u00e5dgivare innan rivning.` |
| 78 | `Lamna in rivningslovsansokan till byggnadsnamnden. Ta kontakt med kommunens kulturmiljoenhet. Avgift tas ut. Invanta startbesked.` | `L\u00e4mna in rivningslovsans\u00f6kan till byggnadsn\u00e4mnden. Ta kontakt med kommunens kulturmilj\u00f6enhet. Avgift tas ut. Inv\u00e4nta startbesked.` |
| 81 | `Rivningslov kravs` | `Rivningslov kr\u00e4vs` |
| 82 | `Inom detaljplan kravs rivningslov (ansokan till byggnadsnamnden). Beslutet ar giltigt i 2 ar. Startbesked kravs innan rivning paborjas.` | `Inom detaljplan kr\u00e4vs rivningslov (ans\u00f6kan till byggnadsn\u00e4mnden). Beslutet \u00e4r giltigt i 2 \u00e5r. Startbesked kr\u00e4vs innan rivning p\u00e5b\u00f6rjas.` |
| 84 | `Lamna in rivningslovsansokan med handlingarna till kommunen. Avgift tas normalt ut. Invanta startbesked innan rivning paborjas.` | `L\u00e4mna in rivningslovsans\u00f6kan med handlingarna till kommunen. Avgift tas normalt ut. Inv\u00e4nta startbesked innan rivning p\u00e5b\u00f6rjas.` |
| 87 | `Rivningsanmalan` | `Rivningsanm\u00e4lan` |
| 88 | `Utanfor detaljplan kravs rivningsanmalan om byggnaden ursprungligen kravde bygglov. Handlaggingstid normalt 4 veckor.` | `Utanf\u00f6r detaljplan kr\u00e4vs rivningsanm\u00e4lan om byggnaden ursprungligen kr\u00e4vde bygglov. Handl\u00e4ggningstid normalt 4 veckor.` (ÄVEN `Handläggningstid` fick inskjutet `n` som saknades) |
| 90 | `Lamna in rivningsanmalan med handlingarna till kommunen. Handlaggingstid ca 4 veckor. Normalt ingen avgift. Invanta startbesked.` | `L\u00e4mna in rivningsanm\u00e4lan med handlingarna till kommunen. Handl\u00e4ggningstid ca 4 veckor. Normalt ingen avgift. Inv\u00e4nta startbesked.` |
| 167 | `label: 'Kontrollplan för rivning'` (å/ä/ö inline) | `label: 'Kontrollplan f\u00f6r rivning'` (escape) |
| 180 | `'<div class="di-name">Ingen ansökan krävs</div><div class="di-status">Lovfri rivning — inga handlingar behövs</div>'` (inline) | `'<div class="di-name">Ingen ans\u00f6kan kr\u00e4vs</div><div class="di-status">Lovfri rivning \u2014 inga handlingar beh\u00f6vs</div>'` (escapes) |
| 233 | `'Ladda ner ↓'` (inline) | `'Ladda ner \u2193'` (escape) |

Osäkra — ej ändrade (per spec):

- `startklart/generators/rivningsplan.py:73` `Bly (m\u00e5lning, rr)` — `rr` oklar förkortning (`rör` kan vara menat men inte entydigt).
- `startklart/generators/rivningsplan.py:180` `ursprungligt sk\u00e4l\u00e4ge` — `skälläge` kan vara facktermen för markytans jämnhet.

Cache-buster `v=20261020a` → `v=20261020b` för alla 9 JS i `static/index.html`.

Testkörning:

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_stavning_223.py -v
tests/test_rivning_stavning_223.py::test_rivningsflodets_js_har_inga_asciifelstavningar PASSED
tests/test_rivning_stavning_223.py::test_rivningsflodets_server_filer_har_inga_asciifelstavningar PASSED
tests/test_rivning_stavning_223.py::test_rivning_html_bitarna_har_svenska_tecken PASSED
========================= 3 passed, 1 warning in 0.05s =========================
```

Skärmbilder (Täby 0160 LAHÄLL 12:9, viewport 1280x900, lokal server):

- `output/e2e_223/rivning_steg1.png`: steg 1 Fastighet. Dropdown `Täby` visar bara pilotkommunerna (ingen Stockholm/Nacka). `Sök fastighet`-knappen med rätt stavning. Trakt `LAHÄLL`, block `12`, enhet `9`.
- `output/e2e_223/rivning_steg2.png`: steg 2 Karta. Byggnader visas (Lantmäteriet-anrop lyckat).
- `output/e2e_223/rivning_steg3.png`: steg 3 Bedömning med default-läge. `SÄRSKILDA FÖRUTSÄTTNINGAR`-rubrik. `Nej, inget särskilt gäller` ✓ förvald. `Inom detaljplan` ✓ (default). Övriga två oklickade.
- `output/e2e_223/rivning_steg3_lovfri.png`: `Byggnaden uppfördes utan bygglov` kryssad.
- `output/e2e_223/rivning_steg3_kulturhist.png`: `Kulturhistoriskt värdefull byggnad` kryssad.
- `output/e2e_223/rivning_steg3_utanfor_plan.png`: `Inom detaljplan` avmarkerad → resultat blir `Rivningsanmälan`.

Nyckelord: stavning. Status: OK.

## LJ — avslut

Hela sviten i sex delar mot standardserver (`bash scripts/k.sh bash scripts/server.sh start`). Pre-import av `playwright.sync_api` (och `startklart.db`+`startklart.storage` i del 5) för att undvika att `test_e2e_prod_194.py` stubbar bort playwright för hela batchen i färsk interpreter.

```
Del 1 [a-d]: 372 passed, 1 warning in 106.77s
Del 2 [e-f]: 3 failed, 329 passed, 1 warning in 596.92s (0:09:56)
Del 3 [g-l]: 1 failed, 574 passed, 1 skipped, 1 warning in 247.95s (0:04:07)
Del 4 [m-r]: 1 failed, 738 passed, 28 warnings in 550.44s (0:09:10)
Del 5 [s]:   1 failed, 270 passed, 1 warning in 325.93s (0:05:25)
Del 6 [t-z]: 92 passed, 1 warning in 47.94s
Totalt:      2375 passed, 1 skipped, 6 failed
```

Omkörning av de 6 enskilda failures:

```
$ bash scripts/k.sh python3 -m pytest \
  tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad \
  tests/test_frontend_m2_m3.py::test_m2_knapp_syns_for_fasadritning \
  tests/test_frontend_m2_m3.py::test_m3_kryssruta_styr_knappen \
  tests/test_frontend_pilot_j4.py::test_pilot_har_ingen_stang_knapp -v
4 passed, 1 warning in 77.57s (0:01:17)

$ bash scripts/k.sh python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
(efter serverrestart) 1 passed in 45.96s

$ bash scripts/k.sh python3 -m pytest tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext -v
1 passed in 38.06s
```

AVVIKELSE: 6 instabila tester (Playwright-flaky, samma mönster som 116/209/211/212/214/216/217/218/219). Alla passerar enskilt → instabilt.

Cache-buster höjd `v=20261020a → v=20261020b` för alla 9 JS i `static/index.html`.

Server stoppad (port 8000 fri):

```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh lsof -i :8000
(ingen utdata; port fri)
```

Commit och push (STATUS.md i SAMMA commit, session 218+219 flyttade till arkiv):

Push `origin/main`.

`scripts/spegla_docs.py` körs sist. `scripts/granska.py --session 223 --bas df6e321` körs sist; rapporten även till `output/korningar/223/rapport.md`.

VPS: ej kontrollerad (inga serverkommandon).

Nyckelord: granska. Status: OK.

## Tester

Nya: `tests/test_rivning_pilot_223.py` (4), `tests/test_rivning_default_223.py` (3), `tests/test_rivning_stavning_223.py` (3). Totalt 10 nya tester.

Kodändring: `static/js/kommuner.js` (rv-kommun→pilotSorted), `static/js/rivning.js` (stavning, 13 rader), `static/index.html` (`checked` på `#riv-inga-sarskilda` + cache-buster → `v=20261020b`), `startklart/routes/rivning.py` (pilot-check + import).

Scripts: nytt `scripts/skarmbilder_rivning_223.py`.

Ingen DB- eller R2-ändring, inga mejl, ingen deploy, inga kommandon mot servern.

## Förslag

1. Lägg till `scripts/kor_svit.py` som pre-importerar `playwright.sync_api` + `startklart.db` + `startklart.storage` innan `pytest.main()` så att 6-dels-splitten blir stabil. Idag stubbar `test_e2e_prod_194.py` bort playwright för hela batchen i färsk interpreter om ingen tidigare test har importerat det.
2. `test_knapp_efter_utskick::test_andrad_kundinfo_aktiverar_knappen` (`wait_until='networkidle'`) behöver fortfarande serverrestart för att gå igenom — flaky i 9+ sessioner; byt till `'load'` + explicit `wait_for_function`.
3. Städa ospårade `scripts/kontroll_rokror_213.py` — rapporterad sedan session 214 utan åtgärd (session 222 upprepade samma förslag).

## HEAD

```
HEAD lokalt (före LJ-commit): df6e321e637892894c4d037b301dede7d5ebfbf0
origin/main (före LJ-commit): df6e321e637892894c4d037b301dede7d5ebfbf0
VPS: ej kontrollerad (inga serverkommandon)
```
