# Kort granskning session 218

## COMMITS
2d27475 data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)

## FALLNA KOMMANDON
- 2026-10-20T09:26:11Z exit=1 ls scripts/sok_nobb_playwright.py
- 2026-10-20T09:26:12Z exit=1 python3 -c import playwright\, sys\; print\(playwright.__version__\)
- 2026-10-20T09:31:30Z exit=1 python3 scripts/sok_nobb_playwright.py
- 2026-10-20T09:32:15Z exit=2 python3 scripts/sok_nobb_playwright.py
- 2026-10-20T10:00:23Z exit=1 wc -l /private/tmp/claude-501/-Users-max-StartKlart/fb141f0b-412c-423f-b629-02b931ad2f6d/tasks/bssjvmbqe.output
- 2026-10-20T10:08:13Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T10:00:23Z  1 skipped (hel svit)
- 2026-10-20T10:04:49Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_sok_nobb_218.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KK — baslinje
## KL — sokning
## KM — provlista
## KN — avslut
AVVIKELSE: `tests/test_frontend_m2_m3.py::test_m3_kryssruta_styr_knappen`

## FORSLAG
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
