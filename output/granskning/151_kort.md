# Kort granskning session 151

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-15T07:52:06Z exit=2 python3 scripts/baslinje.py
- 2026-10-15T08:04:48Z exit=1 python3 -m pytest tests/test_kundflode_installator.py -q
- 2026-10-15T08:05:48Z exit=1 python3 -m pytest tests/test_kundflode_installator.py -q
- 2026-10-15T08:07:10Z exit=1 python3 -m pytest tests/test_kundflode_installator.py::test_aq_sidantal_0160_en_sida tests/test_kundflode_installator.py
- 2026-10-15T08:10:14Z exit=1 grep -n barande_konstruktion\\\|forbranningsluft scripts/e2e_prod.py scripts/e2e_145.py
- 2026-10-15T08:10:25Z exit=1 grep -A 50 data = \{ scripts/e2e_prod.py
- 2026-10-15T08:11:00Z exit=1 python3 -m pytest tests/test_kundflode_installator.py -q
- 2026-10-15T08:12:17Z exit=1 python3 -m pytest tests/test_kundflode_installator.py -q
- 2026-10-15T08:12:53Z exit=1 python3 -m pytest tests/test_kundflode_installator.py::test_aq_sidantal_0160_en_sida -q
- 2026-10-15T08:13:20Z exit=1 python3 -m pytest tests/test_kundflode_installator.py -q
- 2026-10-15T08:15:34Z exit=1 python3 scripts/e2e_151.py
- 2026-10-15T08:40:02Z exit=1 grep SKIPPED /private/tmp/claude-501/-Users-max-StartKlart/2cf2bb00-1335-4433-9a45-27be8dc38887/tasks/bvfzlnyu9.output
- 2026-10-15T08:50:31Z exit=1 grep -n test_v6_du_texter\\\|test_w3_montortexter\\\|test_w4_danderyd docs/ref/tester.md
- 2026-10-15T08:53:36Z exit=1 grep FAILED\\\|\^FAIL /private/tmp/claude-501/-Users-max-StartKlart/2cf2bb00-1335-4433-9a45-27be8dc38887/tasks/bopodqgnv
- 2026-10-15T09:04:02Z exit=1 head -200 /private/tmp/claude-501/-Users-max-StartKlart/2cf2bb00-1335-4433-9a45-27be8dc38887/tasks/bopodqgnv.output
- 2026-10-15T09:13:55Z exit=1 lsof -i :8000
- 2026-10-15T09:14:11Z exit=1 python3 -m pytest tests/ -q

## SVITEN
- 2026-10-15T08:39:19Z  2138 passed, 2 skipped, 54 warnings in 762.37s (0:12:42)
- 2026-10-15T08:39:55Z  2138 passed, 2 skipped, 54 warnings in 762.37s (0:12:42)
- 2026-10-15T08:50:31Z  1 skipped (hel svit)
- 2026-10-15T09:03:55Z  1 skipped (hel svit)
- 2026-10-15T09:04:02Z  1 skipped (hel svit)
- 2026-10-15T09:06:46Z  3 skipped (hel svit)
- 2026-10-15T09:14:11Z  1 skipped (hel svit)
- 2026-10-15T09:27:32Z  2107 passed, 1 skipped, 54 warnings in 686.68s (0:11:26)

## TESTANDRINGAR
- Write tests/test_kundflode_installator.py (ny)
- Edit tests/test_kundflode_installator.py (ny)
  - gammal: assert 'Installat\u00f6r' in js
  + ny: assert 'Installat\\u00f6r' in js

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## Q1 — AQ1 baslinje
Status: OK
## Q2 — AQ2 installatören i steg 2 (montor_telefon)
Status: OK
## Q3 — AQ3 guidens texter (eget BankID)
Status: OK
## Q4 — AQ4 rutan Efter startbeskedet (slutbeskedet)
Status: OK
## Q5 — AQ5 tester och jämförelse (diff)
Status: OK (med AVVIKELSE på hela sviten pga Playwright-flaky, se nedan)
## Q6 — AQ6 riktig körning e2e_151
Status: OK
## Q7 — AQ7 svit, dokument, avslut (granska)
Status: OK

## FORSLAG
1. **Markera `test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` som flaky** (`pytest-rerunfailures`, reruns=1). Nytta: ingen false-positive AVVIKELSE i avslutsrapporten. Risk: döljer äkta regression — begränsa till reruns=1.
2. **Mät sidantal på kundguiden för alla fem kommuner i KUNDFLODE=1 inom pilotklart** så framtida ändringar som pressar 0160/0188/0115/0117 över en sida bryts tidigt. Nytta: skydd för AQ5-löftet. Risk: pilotklart tar längre tid.
3. **Fix i stop-hooken** (`scripts/hooks/kontrollera_rapport.py:16`): `_RE_BETECKNING = r'[A-Z]\d+[a-z]?'` fångar bara ett-bokstavs-prefix. Rapportrad `AQ1, AQ2...` extraheras till `{Q1, Q2...}` istället för `{AQ1, AQ2...}`, så hooken letar efter `\bQ1\b` som inte matchar `AQ1`. Ändra regex till `[A-Z]+\d+[a-z]?`. Nytta: hooken funkar med 2+-bokstavsprefix. Risk: ändrar beteende på intervall-expansion (måste granskas noga).
