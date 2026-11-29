# Kort granskning session 246

## COMMITS
f684cd4 feat(session246): rattningar i rivningsguiden efter 244

## FALLNA KOMMANDON
- 2026-10-22T06:58:44Z exit=2 python3 /Users/max/StartKlart/scripts/baslinje.py
- 2026-10-22T07:03:12Z exit=1 python3 -m pytest tests/test_guide_rivning_rattning_246.py -q
- 2026-10-22T07:03:45Z exit=1 python3 -m pytest tests/test_guide_rivning_rattning_246.py tests/test_kundguide_rivning_244.py -q
- 2026-10-22T07:44:07Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-22T07:40:27Z  2567 passed, 1 skipped, 59 warnings in 1941.86s (0:32:21)

## TESTANDRINGAR
- Write tests/test_guide_rivning_rattning_246.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OX — baslinje
## OY — rättningar
## OZ — avslut

## FORSLAG
1. **Kartlägg `ovriga_typeOfBuilding` och `attachments_page` för 0115/0117/0162** via Max BankID + ByggR-dump. Nytta: ersätter de generiska texterna i steg 2 (0115/0162) och bekräftar Österåkers exakta radiotext (katalogsidans `Rivningslov eller marklov` kan avvika från formulärets); möjliggör ombudsmodell. Risk: engångsarbete per kommun.
2. **Lägg till pilotrutan (`#rv-pilot-info`) i rivningsflödet** — fortfarande kvar som förslag från 244. Rivningens wizard saknar pilotrutan som eldstadsflödet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Hooken bör acceptera `run_in_background` när prompten uttryckligen ber om det** (ex. spec:n "starta ... med Bash-verktygets run_in_background"). Nytta: speck-styrda bakgrundskörningar fungerar som planerat; mindre risk att behöva kringgå spärren med nohup. Risk: hooken måste läsa prompten likadant som för produktionskommandon.
HEAD lokalt: `f684cd47756484caf65331425d146fee96045249`
origin/main: `f684cd47756484caf65331425d146fee96045249`
VPS: ej kontrollerad.
