# Kort granskning session 319

## COMMITS
dabeb62 feat(session319): dra eldstaden, Vrid 90, A/B/C-zoner, serverklamp

## FALLNA KOMMANDON
- 2026-10-29T18:38:58Z exit=1 python3 -m pytest tests/test_placering_zoner_319.py -v
- 2026-10-29T18:53:20Z exit=1 python3 -c import time\; time.sleep\(500\)
- 2026-10-29T18:57:48Z exit=1 python3 -c import time\; time.sleep\(500\)
- 2026-10-29T19:13:53Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_placering_zoner_319.py (ny)
- Write tests/test_placering_zoner_ui_319.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AA — baslinje och kartläggning
## AB — backend
## AC — frontend
## AD — bevis
## AE — avslut

## FORSLAG
1. **Avtal om "ingen vagg inom 1 m" i textraden** (nytta: tydligare for handlaggaren; risk: liten) — nu star `vanster ingen vagg inom 1 m`; andra till `vanster ingen vagg inom 1 m — kunden bekraftar` for Nej-svar fran kunden sa handlaggaren ser skillnaden mot "ingen info".
2. **PDF-byte-identisk tung-fall-regress** (nytta: fangar att pilborttagningen inte paverkar byte-storleken i produktion; risk: ingen) — ett nytt test som renderar en PDF for en kand kommun och jamfor sidrubriker via pdftotext.
3. **E2E-skriptets snap vid klick nara horn** (nytta: redundant med JS-snap, undviker 400 fran servern; risk: liten) — e2e_319 anvander `eldSnapTillInre` direkt via JS; samma logik finns nu redan i produktionens click-handler och drag-handler.
