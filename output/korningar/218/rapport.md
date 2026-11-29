# AVSLUTSRAPPORT — Session 218

Rokrorsdiameter for 40 Jotul utan kalla: sok pa nobb.no med Playwright
(ingen skrivning). Rapportrad: KK, KL, KM, KN.

## KK — baslinje

`git switch main` + `git pull --ff-only`: `Already on 'main'`,
`Already up to date.`. HEAD lokalt = origin/main. `output/ko/217/KLAR`
finns. SAKNAS per serie i `inbox/dop/rokror_217.csv`:

```
SAKNAS total: 40
   F 100 ECO 4
   F 105 8
   F 130 (F 134-137) 4
   F 164-F 167 5
   F 170 Zensoric 5
   F 200 V2 / F 205 V2 4
   F 405 1
   F 500 ECO 2
   F 520 2
   F 620 4
   I 320 FRL 1
```

```
d9752b39d741258b363695e16c0d6666c3395a62
d9752b39d741258b363695e16c0d6666c3395a62
```

Nyckelord: BASLINJE. Status: OK.

## KL — sokning

Nytt `scripts/sok_nobb_playwright.py` (headless Chromium
`channel=chrome`, UA `StartKlart/1.0`, 2 s mellan sidor, max 60 sidor,
robots.txt per domain, host-vitlista `nobb.no`/`cdn.byggtjeneste.no`).
Logg: `output/korningar/218/sidor.txt`. Hostroot gav 200; direkt efter
cookieaccept omdirigerades browsern till `https://www.nobb.no/verify`
dar Cloudflare Turnstile visade rutan `Verifiser at du er et menneske`.
Enligt specen (`Blockeras sokningen (captcha, inloggning, 403): STOPP i
KL, redovisa, forsok inte kringga`) STOPP i KL. Rorde ingen
`/produktsok` med fras. Screenshots: `villkor.png` (modulen i tillstand
`Verifiserer ...` precis efter cookieaccept), `sok_traff.png`
(checkboxrad `Verifiser at du er et menneske`). Nya rader i
`inbox/dop/jotul/nobb_dokument.csv`: 0 (fortfarande 13).

Sista korningen av `python3 scripts/sok_nobb_playwright.py` (via
scripts/k.sh), rad for rad:

```
Manifest start: 13 rader
  sida 1 : 2026-10-20T09:32:20Z 200 https://www.nobb.no/
  klickade cookie: button:has-text("AKSEPTER ALT")
  screenshot villkor sparad
  verifieringssteg hittades: https://www.nobb.no/verify
STOPP forsidan: captcha blockerar: https://www.nobb.no/verify
```

Fallna kommandon ur `scripts/granska.py --session 218`:

```
## FALLNA KOMMANDON
- 2026-10-20T09:26:11Z  exit=1
  cmd: ls scripts/sok_nobb_playwright.py
  sista: ls: scripts/sok_nobb_playwright.py: No such file or directory
- 2026-10-20T09:26:12Z  exit=1
  cmd: python3 -c import playwright\, sys\; print\(playwright.__version__\)
  sista: AttributeError: module 'playwright' has no attribute '__version__'
- 2026-10-20T09:31:30Z  exit=1
  cmd: python3 scripts/sok_nobb_playwright.py
  sista: RuntimeError: captcha blockerar: https://www.nobb.no/verify
- 2026-10-20T09:32:15Z  exit=2
  cmd: python3 scripts/sok_nobb_playwright.py
  sista: STOPP forsidan: captcha blockerar: https://www.nobb.no/verify
- 2026-10-20T10:00:23Z  exit=1
  cmd: wc -l /private/tmp/claude-501/-Users-max-StartKlart/fb141f0b-412c-423f-b629-02b931ad2f6d/tasks/bssjvmbqe.output
  sista: 2 failed, 2354 passed, 1 skipped, 54 warnings in 1796.29s (0:29:56)
```

De tva forsta ar baslinjekommandon utanfor skriptet (ls innan filen
fanns + playwright-version-check som Python saknar). De tredje och
fjarde ar skriptets egna captcha-STOPP (forst med RuntimeError, sedan
med graceful exit 2). Den femte ar `wc -l` pa pytest-bakgrundsoutput
(exit=1 fran bash-wrappern pga tom fil nar wc anropades i sista
kontrollen, ingen effekt pa pytest-slutraden).

Nyckelord: nobb.no. Status: STOPP (Cloudflare Turnstile; forsoktes
inte kringga).

## KM — provlista

`inbox/dop/rokror_218.csv` skriven direkt ur `rokror_217.csv`
(filtrerat `status=SAKNAS`, samma kolumner som 217; 40 rader).
`scripts/hamta_rokror_nobb.py` korrdes inte eftersom KL inte lade till
nagot nytt dokument i manifestet — utfilen for de 40 SAKNAS-raderna
hade blivit identisk med 217-filen (0 FORSLAG + 0 OSAKER + 40 SAKNAS).

```
Totalt: 40
  FORSLAG: 0
  OSAKER: 0
  SAKNAS: 40

Fem stickprov:
   F 100 ECO 2 LL -- status: SAKNAS -- kalla_rad: ''
   F 100 ECO 2 LL SE -- status: SAKNAS -- kalla_rad: ''
   F 100 ECO.2 LL -- status: SAKNAS -- kalla_rad: ''
   F 100 ECO.2 LL SE -- status: SAKNAS -- kalla_rad: ''
   F 105 B -- status: SAKNAS -- kalla_rad: ''
```

`docs/ref/rokror_dop_tackning.md` fick nytt avsnitt `Jotul via
nobb.no-sok (session 218)` med Cloudflare-blockaden, link till
`sidor.txt`/`villkor.png`/`sok_traff.png` och forslag pa alternativa
vagar (`jotul.com`, manuell nobb-sok, API).

Ny testfil `tests/test_sok_nobb_218.py` (6 tester, laddar modulen med
importlib for att undvika Playwright-import, FakePage utan nats-trafik:
pdf-lank preferens cdn.byggtjeneste.no, pdf-lank none, blockerad
captcha-text detekterad, blockerad tom text, manifest-roundtrip,
max_sidor-overvakning raiser):

```
......                                                                   [100%]
6 passed in 0.13s
```

Nyckelord: rokror_218.csv. Status: AVVIKELSE: forvantat FORSLAG/OSAKER
fran nya nobb-dokument, fick 0/0/40 eftersom KL blockerades av
captcha; `scripts/hamta_rokror_nobb.py` ej kord (ingen nytt
manifest-innehall).

## KN — avslut

Hela sviten mot standardserver (bash scripts/server.sh start, port
8000):

```
2 failed, 2354 passed, 1 skipped, 54 warnings in 1796.29s (0:29:56)
```

Omkorning av bada flaky tester tillsammans:

```
..                                                                       [100%]
2 passed in 39.07s
```

AVVIKELSE: `tests/test_frontend_m2_m3.py::test_m3_kryssruta_styr_knappen`
och `tests/test_frontend_pilot_j4.py::test_pilot_har_ingen_stang_knapp`
instabila (Playwright-flaky, samma monster som 116/209/211/212/214/
216/217).

`tests/test_docs_storlek.py` (bevakar STATUS.md ≤ 20 kB och
CLAUDE.md ≤ 30 kB):

```
.....                                                                    [100%]
5 passed in 0.08s
```

Commit med STATUS.md i SAMMA commit (session 215 flyttad till arkiv):

```
[main 2d27475] data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)
```

Push `origin/main`:

```
To https://github.com/MaxWallin/StartKlart.git
   d9752b3..2d27475  main -> main
```

Spegla docs:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
stoppad
```

`scripts/granska.py --session 218 --bas d9752b3 --inga-arkiv`:

```
SKREV /Users/max/StartKlart/output/granskning/218.md
```

VPS: ej kontrollerad (inga serverkommandon).

Nyckelord: granska. Status: OK.

## Forslag

1. Hamta anvisningarna direkt fran `jotul.com`/`intl.jotul.com` for de
   40 serier som blockeras av Cloudflare Turnstile pa nobb.no — Jotuls
   egna sidor har ingen captcha pa produktsidor.
2. `inbox/dop/jotul/` har redan ~40 cachade PDF:er med Jotul-namn
   (bl.a. `jtul-f-100-eco2-ll.pdf`, `jtul-f-105-b.pdf`,
   `jtul-f-134.pdf`, `jtul-f-200-v2.pdf`, `jtul-f-500-eco.pdf`,
   `jtul-f-520-high-top.pdf`, `jtul-f-620-b.pdf`, `jtul-i-320.pdf`).
   En separat utredning kan verifiera om de ar Jotul-FDV och tillfora
   dem manuellt i `inbox/dop/jotul/nobb_dokument.csv`.
3. Infora en `playwright-stealth`-liknande fingerprint-mitigation ar
   INTE motiverat (specen forbjuder captcha-kringgaende); fokusera i
   stallet pa (a) manuell nobb-sok av Max + inklistring av GUID:er,
   eller (b) tillverkarens publika PDF-URL direkt.

---

HEAD lokalt: `2d27475fe5b8426e1981614ea131d853f4c6270b`
origin/main : `2d27475fe5b8426e1981614ea131d853f4c6270b`
VPS         : ej kontrollerad
