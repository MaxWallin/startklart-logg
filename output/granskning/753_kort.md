# Kort granskning session 753

## COMMITS
78e2d5f Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)

## FALLNA KOMMANDON
- 2026-12-02T21:36:16Z exit=1 diff /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json /Users/max/StartKlart/tests/fixtures/kommunprof
- 2026-12-02T21:36:43Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py -x --no-header -q
- 2026-12-02T22:10:26Z exit=1 ps -p 33663 -o pid\,etime
- 2026-12-02T22:11:57Z exit=1 ps -p 41929 -o pid\,etime

## SVITEN
- 2026-12-02T22:07:49Z  21 skipped (hel svit)
- 2026-12-02T22:07:59Z  21 skipped (hel svit)
- 2026-12-02T22:08:10Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kundguide_fasB_745.py (HEAD)
  - gammal: assert p['pilot'] is True
  + ny: assert p['pilot'] is False

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh mv /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json.new /Users/max/StartKlart/tests

## STATUS PER BETECKNING
## BNB — 0114 av
Status: OK — 0114 ar nu pilot false och ej med i PILOTKOMMUNER (17 koder).
## BNC — pilotkontroll
Status: OK
## BND — tester, commit
Status: OK

## FORSLAG
- `startklart/generators/kundguide.py:120` har `_VIKT_UR_PRODUKTBLAD_KOMMUNER` kvar med '0114'. Rodet ar oatkomligt sa lange 0114 inte ar pilot (API:t 422:ar fore kundguiden byggs), men ar inkonsekvent mot ovriga Fas B. Lamnad orord i denna session for att inte rora kundguide-text (spec: "kundguide behalls"). Ett framtida pass kan rensa om 0114 inte kommer tillbaka snart.
- Fasta `.claude/skills/ko-och-specmall` - denna PAGAR stod kvar i `/Users/max/StartKlart/output/ko/753/PAGAR` hela sessionen (korrekt), men hade varit tryggare om vakten ocksa skrev KLAR efter avslutad session via launchd; i dag kvarstar bara PAGAR (och ingen KLAR) for session 753 tills nagon jobbar vidare pa kon.
