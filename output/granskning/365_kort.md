# Kort granskning session 365

## COMMITS
6f8be85 docs: kontroll av produktion (session 365)

## FALLNA KOMMANDON
- 2026-11-03T06:33:09Z exit=2 bash scripts/baslinje.py
- 2026-11-03T06:35:00Z exit=2 grep -l e2e_prod_360/kor.py logs/arkiv/
- 2026-11-03T06:47:20Z exit=1 python3 output/e2e_prod_365/kor_presentation.py
- 2026-11-03T07:04:45Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FT — förkontroll
## FU — kontroll i produktion
Status: AVVIKELSE (steg3_dra: pil `0,0 m` vs kand `5 cm` / `28 cm`; förväntat enligt spec `0 cm` samma värde som pilen; alla övriga punkter OK).
## FV — avslut
Status: OK.

## FORSLAG
1. Textraden `Yttervägg inom 1 m: bakom X cm; vänster X cm` räknas av `eldStralavstand` (`_eldByggKandText`) i cm från eldstadens kant medan pilarna avrundas till `0,0 m`. När snäpparen placerar rektangeln precis mot innerlinjen blir pil-värdet `0,0` men faktisk kant-till-vägg kan vara 5-28 cm pga rektangelns rotation (`_eldSnapRektTillInre` placerar hornpunkterna på innerlinjen, inte sido-mittpunkterna). Antingen (a) runda kand-raden till `0 cm` när pilen rundar till `0,0 m`, eller (b) räkna pilen från sido-mittpunkt istället för hornpunkt så den matchar kand-mätningen. Nytta: UI = textrad = PDF; risk: båda ändringar kräver nya tester och kan dölja faktisk fysisk avstånd från hörn vs sidomittpunkt.
2. `bash scripts/k.sh python3 output/e2e_prod_365/kor_presentation.py` behövde köras två gånger (först för _till_handlingar-fix, sedan för scrollIntoView på kartan i pres_steg1_karta). Lyft gemensamma hjälpare från `kor_bilder.py` och `kor_presentation.py` till `scripts/prod_ui_hjalpare.py` (steg1→Sök, _losa_header, _dator, _iphone, _placera_eldstad_center) så framtida presentationer slipper duplicering och fel-selektor-kompromisser. Nytta: färre förväxlingar mellan `#eld-fasad-takform-grid` och `#eld-takform-grid`; risk: ingen om bara extraktion.
3. `output/e2e_prod_365/kor.py` dupliceras ur `output/e2e_prod_360/kor.py` oförändrad. Lyft `_PWWrap`-omslaget till `scripts/e2e_prod_omslag.py` och lås det med en kommando-flagga `python3 -m scripts.e2e_prod --no-proxy-server --bas ... --kommun ...` så varje session slipper cp:a filen (sessions 335, 351, 359, 360, 364, 365 har alla gjort det). Nytta: en kodbas för Chrome-flaggan, risk: minimal om omslaget är opt-in via flagga.
