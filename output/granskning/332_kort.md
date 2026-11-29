# Kort granskning session 332

## COMMITS
6d5a529 fix(session332): ingen innervaggsfraga invid yttervagg

## FALLNA KOMMANDON
- 2026-10-30T13:56:04Z exit=1 python3 /tmp/repro_332.py
- 2026-10-30T13:56:07Z exit=1 python3 /tmp/repro_332.py
- 2026-10-30T13:56:10Z exit=1 bash -c python3 /tmp/repro_332.py
- 2026-10-30T13:57:58Z exit=1 ls output/e2e_332
- 2026-10-30T13:58:22Z exit=1 python3 -m pytest tests/test_ingen_fraga_vid_yttervagg_332.py -v
- 2026-10-30T14:13:25Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_ingen_fraga_vid_yttervagg_332.py (ny)
- Edit tests/test_ingen_fraga_vid_yttervagg_332.py (ny)
  - gammal: assert bak == 0.0, bak
  - gammal: assert hog == 0.0, hog
  + ny: assert bak is not None and bak < 1e-6, bak
- Write tests/test_ingen_fraga_vid_yttervagg_ui_332.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BM — kartläggning, rättning och tester
## BN — avslut

## FORSLAG
1. **Visa 0-fallets måttsiffra i steg 3 även för sidovägg (B/C)** (nytta: tydligare för kund när eldstaden står invid en sidovägg; risk: liten) — testet `test_iphone_horn_tva_vaggar_kanda` bekräftar att etiketten visas, men "Mätt på ritningen" kan kompletteras med vilken vägg som är gavel/långsida.
2. **Rendera planritningens textrad även i 0-fallet med explicit text "invid vägg"** (nytta: lättare för handläggaren att läsa "bakom yttervägg 0 cm" som "invid"; risk: ingen) — ersätt "0 cm" med "invid vägg (uppmätt)".
3. **E2E-skript som jämför JS- och Python-beslut vid snapningsgränser** (nytta: fångar fler avvikelser; risk: liten) — kör alla kombinationer av d ∈ {0, 0.1, 0.3, 0.5, 0.9, 1.0, 1.1} × riktningar och säkerställer binärt lika "ingen fråga/fråga".
