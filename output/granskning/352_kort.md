# Kort granskning session 352

## COMMITS
f3f72ef docs(session352): kartlaggning tio justeringar

## FALLNA KOMMANDON
- 2026-11-01T08:05:05Z exit=2 grep -ln Visa hela huset\\\|zooma ut\\\|Zooma ut tests/
- 2026-11-01T08:10:16Z exit=2 grep -ln placering_zoner\\\|_tre_avstand_m startklart/ tests/
- 2026-11-01T08:19:39Z exit=1 lsof -nP -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DV — kartläggning
## DW — avslut

## FORSLAG
1. Lägg till en Playwright-fixture (`conftest.py`) som delar en Chrome-browser mellan tester — i dag startar varje testfil sin egen `pw.chromium.launch(channel='chrome', headless=True)` (session 116 i STATUS.md), vilket ökar svitens tid. Nytta: snabbare suite, risk: måste hantera tillstånd mellan tester.
2. Innan Session D (punkt 8): kör `scripts/granska.py` separat på vilka testfilsrader som nämner `data-zja`/`data-zbja`/`data-mat`/`eldZonerSvar.bak` så listan "Tillatna testandringar" för D är exakt — undvika glömda tester.
3. Vid Session A, slå ihop punkt 2 och punkt 3-flytten i samma commit (båda rör steg 1): minskar risken för att ordningstester (`test_frontend_sektioner.py:192 test_sektionsordning_atgard_fore_fastighet_fore_eldstad`) förändras i två steg.
