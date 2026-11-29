# Kort granskning session 412

## COMMITS
603c2df 412: skala 1:100/1:400 i planritning_inomhus och situationsplan + fasadsteg-bild

## FALLNA KOMMANDON
- 2026-11-05T22:13:09Z exit=1 python3 output/e2e_412/mat_skala.py
- 2026-11-05T22:21:02Z exit=1 python3 -m pytest tests/test_skala_pdf.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py tests/te
- 2026-11-05T22:41:36Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:42:25Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:43:28Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:45:38Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:47:00Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:48:20Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:50:06Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:51:27Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:52:58Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:54:36Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:56:06Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:57:39Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T22:59:06Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T23:00:52Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T23:02:20Z exit=1 python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-05T23:11:15Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skala_ovriga_412.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MD — baslinje
Status: OK
## ME — mätning (före)
Status: OK
## MF — rättning och tester
Status: OK
## MG — fasadstegets bild, bilder och avslut
Status: OK

## FORSLAG
1. **Gör takplansritning skalenlig som PDF** — idag returnerar `generate_takplansritning` endast PNG med `bbox_inches='tight'` och titel 'skala 1:100' som inte kan verifieras. Nytt `generate_takplansritning_pdf` som använder samma mm-baserade add_axes-mönster som planritning_inomhus skulle göra solcellsflödet skalenligt. Nytta: handling kan skrivas ut i exakt 1:100. Risk: liten, ändrar bara solcellsrouten.
2. **Spegla `_SITU_TOP_MM` / `_SITU_BOT_MM`** i situationsplan — idag reserveras bara 15 mm överst för titeln. Om kommuner senare lägger till krav på marginal för plan-nord-pil eller skalstock kan det behövas en bottenmarginal. Nytta: proaktiv headroom. Risk: minimal.
3. **Centralisera paper/axes-helpers** — tre generatorer (fasadritning, planritning_inomhus, situationsplan) duplicerar logik för 'välj papper + placera add_axes så aspect='equal' inte krymper boxen'. En gemensam helper i `startklart/generators/_skala.py` skulle göra framtida rättningar enklare. Nytta: mindre risk att samma bugg uppstår igen. Risk: måttlig refaktorering.
