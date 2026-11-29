# Kort granskning session 575

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-21T07:13:12Z exit=1 pgrep -fl svit.sh

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AOT — forkontroll
Status: **STOPP**. Nyckelord: passed.
## AOU — deploy
## AOV — kontroll efter deploy
## AOW — dokumenten
## AOX — avslut

## FORSLAG
- **Rot till STOPP:** Session 574 (`3d72146`, 2026-11-20) andrade `static/js/eldstad.js` (rod cirkel bort) och `static/index.html` (Innervagg-etikett, alltid PDF) utan att bumpa `?v=20261119a` -> `20261120a` (eller senare). `tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit` fangade det, men 574-koen stangdes med SAMLAT: OK anda. Tva mojliga rattningar: (a) en ny session 575 (eller 574c) som bumpar `?v=` i hela `static/index.html` till `20261120a` plus bevisrad i test — da kan deploy gora om; (b) enbart rattning av 575 omfang: bumpa `?v=` och vara klar. Alternativ (a) rekommenderas eftersom 574:s js-andring annars sitter kvar med samma cache-nyckel for kunder i produktion aven efter deploy.
- **Framtida:** Lagga `test_cacheversion_519` som obligatorisk pre-commit-hook pa alla commits som ror `static/js/` eller `static/css/` — da fangas det i 574 i stallet for i 575.
