# Kort granskning session 379

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-03T19:04:18Z exit=2 python3 scripts/baslinje.py --deploy-fran 27c7322 --kand-diff static/index.html static/js/eldstad.js static/js/wizard.js
- 2026-11-03T19:25:16Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py tests/test_innervagg_etikett_361.py -q -rs

## SVITEN
- 2026-11-03T19:23:44Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HM — forkontroll
STOPP: SVIT STOPP. Sviten gav 4 failed, 3086 passed, 9 skipped. De fallna testerna avser gammalt beteende som sessionerna 376/377 avsiktligt tog bort. Specen kraver att varje fallet test korts en gang till med lokal server; faller det igen -> STOPP, bara HQ. Testerna foll igen -> STOPP, inget mer mot servern.
## HN — deploy
EJ KÖRD. SVIT STOPP i HM gor att inget kommando kors mot servern. Nyckelord 'migrations' noteras: inga migrations tillkom i 376-378 enligt diff --stat, men deployen koordinerades inte eftersom sviten stoppade.
## HO — kontroll efter deploy
EJ KÖRD. Ingen deploy skedde, inga requests mot produktion for e2e_prod_379. Katalogen output/e2e_prod_379/ skapades inte.
## HP — dokumenten
EJ KÖRD. Specen sager STOPP vid SVIT STOPP -> bara HQ. STATUS.md och CLAUDE.md ar oforandrade; ingen COMMITS-rad skrivs.
## HQ — avslut
Status: OK (HQ:s skript korde utan fel).

## FORSLAG
- Testerna tests/test_frontend_sektioner.py (test_sektioner_fastighet_i_eldp2, test_sektionsordning_atgard_fore_fastighet_fore_eldstad) och tests/test_innervagg_etikett_361.py (test_pdf_a_och_rumsnamn_ingen_overlapp, 2 parametrar) testar gammalt beteende som sessionerna 376/377 tog bort. En framtida session bor uppdatera eller ta bort dessa innan ny deploy av 376-378 forsoks.
- Overvag att lagga sviten lokalt som en obligatorisk kontroll i post-session-koden (output/ko-bevakaren) sa att en session som ger SVIT STOPP flaggar tydligt att nasta deploysession maste ratta testerna forst.
