# AVSLUTSRAPPORT — Session 427

## OL — baslinje och orsak

Status: OK

`output/ko/426/KLAR` finns. `git switch main` / `git pull --ff-only` + HEAD/origin:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
2e279321d2274bf123d7be3b6b36d768fc14921a
2e279321d2274bf123d7be3b6b36d768fc14921a
```

BASLINJE klar: HEAD = origin/main = `2e279321d2274bf123d7be3b6b36d768fc14921a` (40 tecken).

Testet körs mot lokal server med KUNDFLODE=1 (`bash scripts/server.sh start KUNDFLODE=1` → `SERVER OK`) och faller på rad 61:

```
tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan FAILED [100%]
>               assert har and syn and dis, 'spin/disabled fattas: har=%s syn=%s dis=%s' % (har, syn, dis)
E               AssertionError: spin/disabled fattas: har=False syn=False dis=False
E               assert (False)
tests/test_handlingar_spinner_kundflode_186.py:61: AssertionError
============================== 1 failed in 14.09s ==============================
```

Fallet kommando (ur `output/granskning/427.md`):
- 2026-11-06T17:22:28Z  exit=1  `python3 -m pytest tests/test_handlingar_spinner_kundflode_186.py -v`

Rotorsak via ad-hoc Playwright (`output/e2e_427/_baseline.py`):

```
spin=False disabled=False rokkanal=befintlig befintlig_hojd=''
err_rad={'hidden': False, 'text': 'Fyll i skorstenens höjd över taket (0,3–5,0 m).'}
```

Spärren i `static/js/eldstad.js:2110` (`eldFasadStegNext`): när `_KUNDFLODE === true` och `_eldRokkanalVald() === 'befintlig'` (default-värdet från rad 2271 när ingen radio är vald) avbryts klicket innan knappen hinner disable:as och spinnern hinner visas. Testet forcerar `#eldp4f.active` utan att först fylla i `#eld-befintlig-hojd-m`. Screenshot: `output/e2e_427/baseline_spard_knapp.png`.

Grep i `tests/` efter andra Playwright-tester som i kundflödet klickar Handlingar (`eldFasadStegNext|fasad-next`):

```
tests/test_befintlig_skorsten_424.py:420:                eldFasadStegNext();
tests/test_handlingar_spinner_kundflode_186.py:29:_SEL = '#eld-btn-fasad-next'
tests/test_handlingar_spinner_kundflode_186.py:30:_SPIN = '#eld-btn-fasad-next-inner .spin'
tests/test_handlingar_spinner_kundflode_186.py:60:            dis = p.evaluate('() => document.getElementById("eld-btn-fasad-next").disabled')
```

Förklaring: `tests/test_befintlig_skorsten_424.py::test_9e_playwright_handlingar_sparrad_utan_varde` (rad 420) asserterar just **att** knappen är spärrad utan värde — testet gick igenom i 426:s svit eftersom spärrens beteende är det förväntade. Ingen annan testfil i kundflödet klickar Handlingar.

## OM — rättning

Status: OK

`git diff` i `tests/test_handlingar_spinner_kundflode_186.py` (en ny rad; inga assert-rader ändrade):

```
@@ -51,6 +51,7 @@ def test_kundflode_handlingar_knapp_har_spin_under_vantan():
             p.evaluate("() => { startEldstad(); eldFetchKommunkrav('0160'); }")
             p.wait_for_function('ELD_KOMMUNKRAV !== null')
             p.evaluate("() => { document.getElementById('eldp4f').className = 'wiz-panel active'; }")
+            p.evaluate("() => { var bh = document.getElementById('eld-befintlig-hojd-m'); bh.value = '1,5'; bh.dispatchEvent(new Event('input', {bubbles: true})); }")
             btn = p.locator(_SEL)
             btn.scroll_into_view_if_needed()
             btn.click(no_wait_after=True)
```

Tre pytest-körningar i rad på testet, med lokal server (KUNDFLODE=1):

```
tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan PASSED [100%]
============================== 1 passed in 17.24s ==============================
tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan PASSED [100%]
============================== 1 passed in 17.29s ==============================
tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan PASSED [100%]
============================== 1 passed in 17.39s ==============================
```

Kombinerat med 425 + 424 + docs_storlek (via Handlingar-flödet med befintlig rökkanal):

```
================== 26 passed, 6 warnings in 154.53s (0:02:34) ==================
```

0 failed, 0 skipped över båda körningarna.

## ON — avslut

Status: OK

Server stoppad (`bash scripts/server.sh stop` + `bash scripts/server.sh status` → `stoppad`, `lsof -ti :8000` tomt).

Commit + push på main (ingen deploy):

```
[main 12d20b3] 427: test 186 fyller i befintlig-hojden 1,5 fore Handlingar-klicket (ingen produktkodandring)
 3 files changed, 18 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   2e27932..12d20b3  main -> main
```

STATUS.md uppdaterad i samma commit (427 överst, 423 flyttad till `docs/status_arkiv.md`, 'Senast uppdaterad: 2026-11-06 (session 427)', storlek 17183 B).

`python3 scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

granska: `python3 scripts/granska.py --session 427 --bas 2e279321d2274bf123d7be3b6b36d768fc14921a`:

```
SKREV /Users/max/StartKlart/output/granskning/427.md
```

`python3 scripts/gallra_lokalt.py --radera`:

```
Antal: 0
Raderade: 0
```

VPS: ej kontrollerad.

## HEAD

```
HEAD lokalt:  12d20b3f91fbff13e9b5c2c240b2be4c2eb917f9
origin/main:  12d20b3f91fbff13e9b5c2c240b2be4c2eb917f9
VPS:          ej kontrollerad
```

## Förslag

- Lägg en gemensam helper `_fyll_befintlig_hojd(p, varde='1,5')` i tests/_hjalp om fler kundflödestester mockar `#eldp4f.active`-genvägen — undviker att samma rad kopieras in i varje test (nytta: färre missade uppdateringar när spärren ändras; risk: liten överbyggnad, en rad räcker i dag).
- Granskningen skulle må bra av att även markera `.fulfill(=1` på rader utan annan trigger — `tests/test_handlingar_spinner_kundflode_186.py` dyker nu upp under "TESTER SOM ERSATTER NAGOT" trots att den bara mockar bakomliggande API:er i ett väldefinierat Playwright-test (nytta: färre falska varningar i granskningen; risk: regeln kan behöva finslipas).
- Spec 427b lämnade kvar en formell "Max Godkänns"-rad som förutsättning — överväg en liten mall-kontroll i `scripts/ko/bevakare.py` som avvisar prompter som väntar på ord i chatten snarare än på `KOR`-filen (nytta: slipper manuell översättning; risk: ny spec-regel som alla behöver känna till).
