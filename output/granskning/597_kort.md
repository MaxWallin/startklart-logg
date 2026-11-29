# Kort granskning session 597

## COMMITS
31c2aa2 Kontraktstest: 591 bakatkompatibla montorfalt (597)

## FALLNA KOMMANDON
- 2026-11-22T15:01:35Z exit=1 lsof -ti:8000 -sTCP:LISTEN
- 2026-11-22T15:01:48Z exit=127 python -m pytest tests/test_frontend_kontrakt.py tests/test_entreprenor_bara_namn_591.py tests/test_montor_tilluft.py te
- 2026-11-22T15:02:44Z exit=1 lsof -ti:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_frontend_kontrakt.py (HEAD)
  + ny: assert skickade == [], 'JS skickar BAKATKOMPATIBLA falt som inte langre far skickas: %s' % skickade

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ARP — Ratta
Status: OK
## ARQ — Avslut
Status: OK

## FORSLAG
- Ovriga stallen som fortfarande anvander montor_namn/telefon/epost (startklart/routes/attefall.py, startklart/routes/mejl.py, startklart/generators/kundguide.py, startklart/mejl/byggare.py, manga tester och e2e-scripts). Rutten eldstad nollar redan dessa (eldstad.py:862-865), men attefall-rutten tar fortfarande emot och skriver ut dem (attefall.py:204-210). Om 591-beslutet ska galla overallt bor attefall-rutten fa samma behandling — separat spec.
- Tests/test_frontend_eldstad_behavior.py:547-548 har hardkodade `fd.append('montor_namn', ...)` i en JS-sträng i testet. Behover rensas om det ska bevisa 591 i JS-beteendet — separat spec.
