# Kort granskning session 164

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T19:13:59Z exit=1 grep -rn Fri st\\\|vrum\\\|v\\\\u00e4gghojd /Users/max/StartKlart/tests
- 2026-10-16T19:14:22Z exit=1 grep -n 2.6\\\|2\,6 /Users/max/StartKlart/startklart/routes/eldstad.py /Users/max/StartKlart/startklart/generators/fasad
- 2026-10-16T19:16:09Z exit=1 grep -n bredd_m\\\|_byggnadBredd\\\|bredd:\\\|bredd = /Users/max/StartKlart/static/js/eldstad.js
- 2026-10-16T19:19:14Z exit=1 grep -rn V\\\\u00e4gghojd\\\|v\\\\u00e4gghojd\\\|vrum\\\\u00e4rke\\\|Fri st\\\\u00e5ende /Users/max/StartKlart/tests
- 2026-10-16T19:19:19Z exit=1 grep -rn Fri st.ende\\\|vrum.rke\\\|v.gghojd ska\\\|v.gghojd\$ /Users/max/StartKlart/tests
- 2026-10-16T19:24:56Z exit=1 grep -rn \'Forrad\'\\\|\'Soker\'\\\|\'Kraver\'\\\|\'Godkand\' /Users/max/StartKlart/tests
- 2026-10-16T19:29:02Z exit=1 grep -rn eld-tak-val\\\|eld-nock-wrap\\\|eld-lutning-wrap /Users/max/StartKlart/tests
- 2026-10-16T19:32:38Z exit=1 grep LAHALL\\\|LAH\\u00c4LL\\\|Lahäll\\\|Täby /Users/max/StartKlart/config/testfastigheter.csv

## SVITEN
- 2026-10-16T19:07:55Z  2193 passed, 1 skipped, 54 warnings in 868.09s (0:14:28)
- 2026-10-16T19:47:08Z  2193 passed, 1 skipped, 54 warnings in 862.72s (0:14:22)
- 2026-10-16T19:51:45Z  2193 passed, 1 skipped, 54 warnings in 862.72s (0:14:22)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- Rivning.js och attefall.js har manga svenska strangar skrivna som ASCII utan unicode-escapes (visar som t.ex. "Soker...", "Kraver bygglov"). Att en separat session rattar dem systematiskt skulle oka UX-kvaliteten. Risk: lag — de ligger utanfor eldstadsflodet.
- scripts/granska.py registrerar grep-sokningar med inga traffar som "fallna kommandon" (exit=1). En foljesession kan antingen specialbehandla grep eller lata granskningen filtrera bort grep nar sokmonstret ar en kontroll. Nytta: tydligare granskningsrapporter. Risk: lag.
- `scripts/e2e_164.py` kor manuella `page.evaluate`-steg for CF-flodet. Dessa gar att gora om till ett ordinarie pytest Playwright-test (som ratten i t.ex. test_frontend_eldstad_behavior.py) sa att de kors i hela sviten. Nytta: regression-skydd for standardvarden/Justera. Risk: medium — Playwright-tester tar extra tid.
