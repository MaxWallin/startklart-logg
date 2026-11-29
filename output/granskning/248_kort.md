# Kort granskning session 248

## COMMITS
18d91b2 feat(session248): paminnelse om fasadfoton i Danderyd och Norrtaljes rivningsguide

## FALLNA KOMMANDON
- 2026-10-22T08:28:24Z exit=1 python3 /Users/max/StartKlart/output/korningar/248/generera.py
- 2026-10-22T09:09:53Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-22T09:04:59Z  1 skipped (hel svit)
- 2026-10-22T09:05:11Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_guide_rivning_fasadfoton_248.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PD — baslinje
## PE — paminnelse om fasadfoton
## PF — avslut
AVVIKELSE: Forvantat 0 fel per spec, fick 3 fel. Isolerad omkorning av de tre:

## FORSLAG
1. **Markera flaky-testerna som flaky med retry eller isolera dem i egen svit** — `test_a7_0115_hacksta_wizard...`, `test_forvalt_nej_ger_samma_resultat_som_tidigare_nej` och `test_stop_frigor_porten` har fallit sporadiskt i tidigare sessioner (`test_stop_frigor_porten` har racet med portbindning; Playwright-testerna racer med chromium-processstart under last). Nytta: ren slutrad `0 failed` nar sviten korer orort; AVVIKELSE i rapporterna forsvinner. Risk: dolda regressions om markeringen gors fel.
2. **Lagg till pilotrutan (`#rv-pilot-info`) i rivningsflodet** — fortfarande kvar som forslag fran 244 och 246. Rivningens wizard saknar pilotrutan som eldstadsflodet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Kartlagg `attachments_page` for 0117 och 0162** med Max BankID + ByggR-dump — later `_steg_bilagor` for Osteraker och Danderyd anvanda ratt faltnamn (som 0160 redan gor) istallet for den allmanna `Handling`-kolumnen. Nytta: tydligare guide; forberedelse for ombudsmodell. Risk: engangsarbete.
HEAD lokalt: `18d91b27c412efd6e4352e5c077b4a299909c73d`
origin/main: `18d91b27c412efd6e4352e5c077b4a299909c73d`
VPS: ej kontrollerad.
