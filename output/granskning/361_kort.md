# Kort granskning session 361

## COMMITS
88af5cb fix(session361): innervaggsetiketter och overlapp

## FALLNA KOMMANDON
- 2026-11-02T17:11:54Z exit=2 grep -n ha=\'bottom\'\\\|bh \\\* 1.03 tests/__init__.py tests/_pdf_hjalp.py tests/conftest.py tests/test_ad_fasad_136.py
- 2026-11-02T17:13:20Z exit=2 grep -n PILOTSPARR .env.example scripts/server.sh startklart/config.py
- 2026-11-02T17:14:44Z exit=1 python3 output/e2e_361/bilder.py
- 2026-11-02T17:15:40Z exit=1 python3 output/e2e_361/bilder.py
- 2026-11-02T17:16:53Z exit=1 python3 output/e2e_361/bilder.py
- 2026-11-02T17:23:15Z exit=1 python3 output/e2e_361/bilder.py
- 2026-11-02T17:27:38Z exit=1 python3 output/e2e_361/bilder.py
- 2026-11-02T17:40:02Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_innervagg_etikett_361.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FF — rättningar
Status: OK.
## FG — tester och bilder
Status: OK.
## FH — avslut
Status: OK.

## FORSLAG
1. En Playwright-rendering av `.eld-innerv-label` i `test_frontend_kontrakt.py` skulle ha fångat (a) utan att vänta på en produktionsbild — en liten CSS-regression-smoke för alla aktiva etikett-klasser (eld-pil-label, eld-innerv-label, eld-zbl, eld-eldbl) skulle räcka. Nytta: fångar `.className` som saknar CSS. Risk: smal, lätt att hoppa över.
2. `output/e2e_361/bilder.py` sätter `_KUNDFLODE = true` i browsern för att få innerväggsfrågan att rendera lokalt. En flagga `STARTKLART_LOCAL_KUNDFLODE=1` till `server.sh start` som sätter `KUNDFLODE=1` skulle göra lokala e2e-bilder enklare utan att behöva mocka från klienten. Nytta: ingen klientside-override, bilderna blir närmare produktionen. Risk: hela sviten körs fortfarande i standardmiljön enligt CLAUDE.md — flaggan styrs explicit per anrop.
3. `_bygg_textrad` behåller fortfarande legacy-koden från session 356 som konverterar `bak/vanster/hoger`-dicten. Nu när session 356 är deployad kan den tas bort tillsammans med `tests/test_placering_zoner_319.py`-kallvägen `_bygg_textrad` när nästa städning sker. Nytta: färre förgreningar att resonera om. Risk: ingen omedelbar effekt — ren upprensning.
