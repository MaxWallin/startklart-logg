# Kort granskning session 380

## COMMITS
259b753 test(session380): tva testfiler till nytt beteende

## FALLNA KOMMANDON
- 2026-11-03T19:42:38Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py tests/test_innervagg_etikett_361.py -q -rs
- 2026-11-03T19:51:17Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert 'Fastighet' in p2
  + ny: assert "section-label'>Fastighet" not in p2, \
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert atgard_pos < fastighet_pos < eldstad_pos, \
  + ny: assert atgard_pos != -1 and eldstad_pos != -1
- Edit tests/test_innervagg_etikett_361.py (HEAD)
  - gammal: assert a_rects, spans
  - gammal: assert not _overlapp(a, b), (a, b, spans)
  + ny: assert not a_rects, (a_rects, spans)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HR — rattning
Status: OK.
## HS — avslut
Status: OK.

## FORSLAG
- Lagg till en PreToolUse-/post-commit-kontroll som kor sviten pa de testfiler som rorts (bara dem) innan push, sa testfel inte visar sig forst nar deploysession 379-typ kors. Nytta: snabbare felsokning. Risk: lagre, bara extra kontrollsteg som kan skippas med flagga om det behovs.
- Overvag att markera testfiler som "tidsbegransad" eller fasta deras namn med en session-tag (t.ex. `test_steg2_...376.py`) sa de blir uppenbart kopplade till en specifik regel; nar regeln andras ar det tydligt att testet ska uppdateras. Risk: namnbyten kan bryta referenser i rapporter.
- Overvag att lata granska.py skilja pa fallna kommandon fran aktuell session och de som ligger i arkiverade loggfiler, sa rapporten slipper redovisa fallna fran tidigare sessioner. Nytta: cleaner rapport. Risk: forandring av granska.py kraver egna tester.
