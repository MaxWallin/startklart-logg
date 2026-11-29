# Kort granskning session 439b

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-08T09:23:47Z exit=1 python3 -m pytest tests/test_rivning_ui_439.py tests/test_rivning_bedomning_227.py tests/test_rivning_lagrum_436.py test

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QN — baslinje och kartlaggning
Status: OK. Nyckelord: BASLINJE.
## QO — kod och register
Status: OK. Nyckelord: bedomning.
## QP — tester och bilder
Status: STOPP.
## QQ — avslut
Status: EJ KORD (orsak: QP stoppade pa pre-existerande testfail fran 449). Ingen commit, ingen push, ingen `spegla_docs.py`, ingen `granska.py`. Servern ar stoppad.

## FORSLAG
1. Lagg till `page.evaluate("document.getElementById('rv-area').value = '30';")` fore `wizStep(3)` i `tests/test_rivning_default_223.py:82` som eget uppdrag (inte som del av 439b). Det ar strikt en setup-rad, inte en assert-andring, men den ligger utanfor spec 439b.
2. Alternativt: aterstall en default-value pa `rv-area` i HTML eller i `startRivning`, saa UI och testet aterspeglar sessionens 443-utseende. Val av vag bor Max fatta.
3. Innan nasta deploy: ett regressionstest som bevarar "default state visar en bedomning", saa att UI-andringar framtida sessioner inte brytes tyst.
