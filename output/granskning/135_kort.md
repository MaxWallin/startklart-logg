# Kort granskning session 135

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T09:25:44Z exit=1 grep -n $'T\\u00e4by\\|T�\204BY\\|Taby' /Users/max/StartKlart/tests/test_fasadritning_z5.py /Users/max/StartKlart/tests/
- 2026-10-13T09:26:33Z exit=1 ls /Users/max/StartKlart/static/img/
- 2026-10-13T09:31:06Z exit=1 grep -n v=20261007 /Users/max/StartKlart/tests/test_frontend_sektioner.py
- 2026-10-13T09:33:07Z exit=1 python3 -m pytest tests/test_fasad_steg2.py -x -q
- 2026-10-13T09:36:01Z exit=1 python3 scripts/e2e_135.py
- 2026-10-13T09:37:23Z exit=1 python3 scripts/e2e_135.py
- 2026-10-13T09:38:36Z exit=1 python3 scripts/e2e_135.py
- 2026-10-13T09:50:24Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
- 2026-10-13T10:01:56Z exit=1 grep -c lsof -ti:8000 /dev/null
- 2026-10-13T10:01:57Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-13T09:41:24Z  2069 passed, 1 skipped, 38 warnings in 534.29s (0:08:54)

## TESTANDRINGAR
- Write tests/test_fasad_steg2.py (ny)
- Edit tests/test_fasad_steg2.py (ny)
  - gammal: assert b'T\xc3\xa4by kommun' in pdf_b or b'(T\\u00e4by kommun)' in pdf_b or \
  + ny: assert 'T\u00e4by kommun' in text, text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- Lägg till `fieldDefId`-mappning för takform i `data/byggr/<kod>.json` när ByggR-fältet är kartlagt, så att serversidans e-tjänstlistning kan använda samma svar som fasadritningens generator.
- Mät andelen kunder som väljer "Jag har en egen fasadritning"-länken (ingen loggning i dag) om vi senare behöver bedöma om genereringen räcker.
- Granska `startklart/routes/eldstad.py:617-624`-kedjan: fasadritning är nu obligatorisk även vid befintlig rökkanal men JS wrappar fortfarande `fd.append('fasadritning', ...)` i det villkoret för upload-sec; min nya logik baseras på visibility istället, men upload-sec visas numera även vid befintlig så ingen fil förloras — värt att gå igenom helhetsvägen efter piloten.
