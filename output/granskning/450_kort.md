# Kort granskning session 450

## COMMITS
8f5ed88 450: kontrollplanen i kundguidens design, innehall oforandrat

## FALLNA KOMMANDON
- 2026-11-08T09:39:22Z exit=127 python -c $'\nfrom startklart.generators.kontrollplan_eldstad import generate_kontrollplan_eldstad\nfrom startklart.gene
- 2026-11-08T09:45:18Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py tests/test_kommunnamn_241.py tests/test_rivning_materialsteg_237.
- 2026-11-08T09:45:35Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py tests/test_kommunnamn_241.py tests/test_rivning_materialsteg_237.
- 2026-11-08T09:51:38Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py -v --tb=short
- 2026-11-08T09:52:16Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_k
- 2026-11-08T09:53:00Z exit=1 python3 -m pytest tests/test_rattning_425.py -v --tb=short
- 2026-11-08T09:54:25Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans -vvs --tb=long
- 2026-11-08T09:55:04Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_k
- 2026-11-08T09:55:10Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans -vv --tb=long
- 2026-11-08T10:04:33Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py -v --tb=short
- 2026-11-08T10:05:04Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py --tb=short
- 2026-11-08T10:05:11Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py::test_eldstad_ordmangd_bevarad tests/test_kontrollplan_layout_45
- 2026-11-08T10:06:30Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py --tb=short
- 2026-11-08T10:06:37Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py::test_eldstad_ordmangd_bevarad tests/test_kontrollplan_layout_45
- 2026-11-08T10:06:55Z exit=1 python3 -m pytest tests/test_kontrollplan_layout_450.py::test_eldstad_ingen_textoverlapp -v --tb=long
- 2026-11-08T10:07:17Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py tests/test_rattning_425.py tests/test_kommunnamn_241.py tests/tes
- 2026-11-08T10:09:07Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py -v --tb=short
- 2026-11-08T10:09:49Z exit=1 python3 -m pytest tests/test_kontrollplan_facit_406.py tests/test_regelgaranti_434.py -v --tb=short
- 2026-11-08T10:15:33Z exit=1 python3 -c $'\nimport pymupdf, os, tempfile\nfrom startklart.generators.kundguide import generate_kundguide\n# Generate 
- 2026-11-08T10:15:52Z exit=1 python3 -c $'\nimport pymupdf\nfrom startklart.generators.kundguide import generate_kundguide\nout = \'output/e2e_450/_k

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  - gammal: assert float(box.width) > float(box.height)
  + ny: assert float(box.height) > float(box.width)
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  - gammal: assert p.rect.width > p.rect.height
  + ny: assert p.rect.height > p.rect.width
- Write tests/test_kontrollplan_layout_450.py (ny)
- Edit tests/test_kontrollplan_layout_450.py (ny)
  + ny: assert _VIKTIGA_BEFINTLIG <= t_efter, _VIKTIGA_BEFINTLIG - t_efter

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git rm --cached tests/data/kontrollplan_eldstad_befintlig_efter.txt tests/data/kontrollplan_eldstad_in

## STATUS PER BETECKNING
## RW - baslinje och kartlaggning
Status: OK
## RX - ny layout
Status: OK
## RY - tester och bilder
Status: OK
## RZ - avslut
Status: OK

## FORSLAG
- Flytta ocksa `startklart/generators/kontrollplan.py` (den aldre Komplementbyggnad-varianten + fullmakt) till samma layout-modul for konsistens; i dag anvander endast fullmakt hela filen.
- Overvag om kundguide_layout.py kan refaktoreras till en gemensam `layout_base.py` (fargkonstanter + font loading), sa kontrollplan_layout och kundguide_layout bada importerar grunden utan cyklisk koppling.
- Overvag en Kontroll mot-footnote-knapp eller sidbreddande "anmarkning"-rad under tabellen sa Anmärkning-kolumnen inte behover vara sa bred (idag 130 pt - nästan 25 % av sidbredden - for att rymma "Se inskickad prestandadeklaration"); det skulle oka Kontrollen avser-kolumnens bredd och ge storre font (8+ pt).
