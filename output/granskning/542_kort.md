# Kort granskning session 542

## COMMITS
b6b1879 docs: uppdatera CLAUDE.md och STATUS.md
dfafb32 542: kundmejlets BILAGOR matchar bilagorna + amne med fastighet

## FALLNA KOMMANDON
- 2026-11-15T10:59:58Z exit=2 grep -E \"label\"\|\"roll\"\|\"logiska_nycklar\"\|\"lage\" /Users/max/StartKlart/data/byggr/0160.json
- 2026-11-15T11:00:00Z exit=1 ls /Users/max/StartKlart/data/byggr/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_mejl_kund_542.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AGB — rattning
Status: OK. Nyckelord: BILAGOR.
## AGC — dokument
Status: OK. Nyckelord: STATUS.
## AGD — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- 1) `_las_dokument` i `routes/mejl.py:701` matchar `'fasadritning' in fname.lower()` som fangar `fasadritning_meta.json` (eller alla filer som bara har 'fasadritning' i namnet). Spar att strama till till PDF/PNG/JPG — fallet i prod skulle da aldrig ha natt mejlet oavsett fixen i byggare.
- 2) Kunden kan vilja veta hur stor zip-filen ar (3,9 MB) i mejlet, sa att val mellan 'bifogat' och 'lank' blir begripligt om lanken behovs senare. Ingen akut, men latt att lagga pa en rad under BILAGOR.
- 3) Kontrollplanen/DoP ligger alla under 'Ovriga filtyper'. Overvag att fortydliga for kunden att det ar e-tjanstens falt, inte en gemensam katalog — t.ex. 'laddas upp i e-tjanstens falt Ovriga filtyper'. Behover specas, inte en session.
