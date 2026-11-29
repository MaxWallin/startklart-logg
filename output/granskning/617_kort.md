# Kort granskning session 617

## COMMITS
6c8f49c Kundguide for blankettkommun (617)

## FALLNA KOMMANDON
- 2026-11-23T18:21:09Z exit=1 python3 -m pytest tests/test_kommunprofil_2321_615.py tests/test_kundguide_j2.py tests/test_kommunprofil_571.py tests/te
- 2026-11-23T18:21:52Z exit=1 python3 -m pytest tests/test_kommunprofil_2321_615.py tests/test_kundguide_j2.py tests/test_kommunprofil_571.py tests/te
- 2026-11-23T18:23:33Z exit=1 ls /Users/max/StartKlart/output/eldstad_are_lien_3_18_238aa945/
- 2026-11-23T18:24:21Z exit=1 cp /Users/max/StartKlart/output/eldstad_are_lien_3_18_4327162b/kundguide.pdf /Users/max/StartKlart/output/korningar/617/
- 2026-11-23T18:25:27Z exit=1 ls /Users/max/StartKlart/output/e2e_prod_616/guide_0160\*
- 2026-11-23T18:25:47Z exit=1 python3 -c $'\nimport subprocess\nout = subprocess.run([\'pdftoppm\', \'-r\', \'120\', \'/Users/max/StartKlart/output/ko

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kundguide_j2.py (HEAD)
  + ny: assert rubriker[0] == '\u00d6ppna blanketten', rubriker
- Edit tests/test_kommunprofil_2321_615.py (HEAD)
  + ny: assert '\u00d6ppna blanketten' in txt
- Edit tests/test_kommunprofil_2321_615.py (HEAD)
  - gammal: assert 'Ans\u00f6kan om bygglov, anm\u00e4lan m.m.' in txt
  + ny: assert 'Ans\u00f6kan om bygglov, anm\u00e4lan m.m.' in enrad

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AVF — Guiden (OK)
Status: OK
## AVG — Prova (OK)
Status: OK
## AVH — Avslut (OK)
Status: OK

## FORSLAG
- `_bygg_steg_blankett` ligger i kundguide.py tillsammans med e-tjanst-vagen. Om fler kommuner far blankett-vag kan detta brytas ut till en egen modul.
- Mejltextens meddelandemall (MEDDELANDE_MALL i byggare.py) namner 'e-tjänst' och 'BankID'. For 2321 anvands den inte som default (tests kor meddelande=None ger prod 0160), men nar/om mejl till 2321 skickas i kundflode-utan-meddelande bor mallen ocksa branches for blankett.
- Regelexpert flaggade att `byggenheten@are.se` ar markerad 'EJ VERIFIERAD' i kartlaggningen (PDF-texten trasig). Innan skarp produktion for 2321 bor adressen bekraftas fran en lasbar kalla och `startklart/data/byggr/2321.json` `_meta.status` uppdateras.
- Prestandadeklaration finns inte som ett eget kryss pa blanketten. Guidens formulering 'kryssa de handlingar du bifogar' loser det neutralt, men nar fler eldstadsarenden kors kan det blir tydligare att instruera om att prestandadeklarationen bifogas utan eget kryss.
