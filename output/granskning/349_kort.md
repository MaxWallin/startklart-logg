# Kort granskning session 349

## COMMITS
c07a90d fix(session349): nummerfalt decimal tangentbord

## FALLNA KOMMANDON
- 2026-10-31T14:30:08Z exit=1 python3 scripts/bild_349.py
- 2026-10-31T14:34:35Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_block_enhet_heltal_185.py (HEAD)
  - gammal: assert im_n == 'numeric', im_n
  + ny: assert im_n == 'decimal', im_n

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DL — rattning (TANGENTBORD)
Status: OK
## DM — avslut (granska)
Status: OK

## FORSLAG
1. Kontextuell e2e-fixture som delar `pw.chromium.launch(channel='chrome', headless=True)` mellan testfiler. Nytta: snabbare suite + fardre Chrome-krascher. Risk: delad kontext laker state mellan tester om kontextcleanup glomms.
2. Smoke-regex i `tests/test_frontend_kontrakt.py` som bevakar att alla `#*-nummer`-fält har `inputmode='decimal'`. Nytta: hindrar framtida regress tillbaka till `numeric`. Risk: ingen, enkel grep-regex.
3. Hjalpscript `scripts/skarmbild_steg1.py` som genererar iPhone-vyn pa begaran via argparse. Nytta: aterkommande upprepning av 349-flodet (`3,68`) blir en kommandorad; dagens `scripts/bild_349.py` kan ersattas av det. Risk: liten; ingen produktionslogik.
HEAD lokalt: c07a90d7eb461ac5e9f89e289d645d2198c6423b
origin/main: c07a90d7eb461ac5e9f89e289d645d2198c6423b
VPS: ej kontrollerad.
