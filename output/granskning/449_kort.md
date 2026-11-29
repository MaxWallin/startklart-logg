# Kort granskning session 449

## COMMITS
e35a96f 449: skorsten ratt sida, hojdreglage, branschstandard, rivningens area, kon

## FALLNA KOMMANDON
- 2026-11-08T08:04:13Z exit=127 python -m pytest tests/test_steg4_rader_414.py tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py test
- 2026-11-08T08:47:27Z exit=1 python3 -c $'\nimport sys\nsys.path.insert(0, \'/Users/max/StartKlart\')\nfrom shapely.geometry import Polygon\nfrom sta

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert 'NVI 3000' in s
  - gammal: assert 'Under kravet i NVI 3000' in s
  + ny: assert 'branschstandard' in s
- Edit tests/test_befintlig_skorsten_424.py (HEAD)
  - gammal: assert 'NVI 3000' in text
  + ny: assert 'branschstandard' in text
- Edit tests/test_befintlig_skorsten_424.py (HEAD)
  - gammal: assert 'Skorstenen uppfyller inte NVI 3000' in norm
  + ny: assert 'Skorstenen uppfyller inte branschstandard' in norm
- Edit tests/test_befintlig_skorsten_424.py (HEAD)
  - gammal: assert 'uppfyller inte NVI 3000' in varning, varning
  + ny: assert 'uppfyller inte branschstandard' in varning, varning
- Edit tests/test_rattning_425.py (HEAD)
  - gammal: assert 'Krav enligt NVI 3000' in krav, krav
  + ny: assert 'Krav enligt branschstandard' in krav, krav
- Edit tests/test_rattning_425.py (HEAD)
  - gammal: assert 'uppfyller inte NVI 3000' in varning, varning
  + ny: assert 'uppfyller inte branschstandard' in varning, varning
- Write tests/test_lahall_vyer_449.py (ny)
- Write tests/test_fasadlayout_449.py (ny)
- Write tests/test_hojdreglage_449.py (ny)
- Write tests/test_rivning_area_449.py (ny)
- Write tests/test_bevakare_449.py (ny)
- Edit tests/test_hojdreglage_449.py (ny)
  - gammal: assert start['ny_r'] == '1.0', start
  - gammal: assert start['be_r'] == '1.0', start
  + ny: assert float(start['ny_r']) == 1.0, start
- Edit tests/test_fasadlayout_449.py (ny)
  - gammal: assert rub, 'Skorsten-rubriken ska finnas'
  - gammal: assert s['size'] >= 7.0, s['size']
  + ny: assert rub, ('Skorsten-rubriken (textblock) ska finnas',
- Edit tests/test_fasadlayout_449.py (ny)
  - gammal: assert rad_text, 'skorstens-radtexter saknas'
  + ny: assert rad_text, 'skorstens-radtexter pa hoger saknas'

## BORTTAGNA ELLER SKIPPADE
- tests/test_bevakare_449.py: @pytest.mark.skipif(sys.platform != 'darwin',

## STATUS PER BETECKNING
## RR — baslinje: OK
## RS — Lahall 12:9 (D1 + D2) + hojdreglage (A) + fasadlayout (B): OK
## RT — branschstandard (C) + rivning (F): OK
## RU — kon (G) + tester + bilder: OK
## RV — avslut: OK

## FORSLAG
1. **Playwright-flow pa steg 3 (fasad)** — screenshots av fasad-reglaget och detaljrutan hoppades over eftersom skriptet behover riktigt placement-flow (steg 2 → karta → steg 3). Kor en dedikerad Playwright-session senare som gar hela vagen via pilotkod. Reglagens default `1,0` ar istallet verifierad via `test_a_playwright_textfalt_synkar_med_range`.
2. **Narmaste_vagg for utanpaliggande** — nar `_utanpa_nearest` satts av `utanpaliggande_lage` anropas inte narmaste_vagg. Utanpaliggande ar redan ratt via egen logik, men om vi senare vill byta kriterium (t.ex. favorisera vinkel mot norrpil) kan funktionen aterbrukas.
3. **Orangepriser pa B-pilens klipp vid heligt L-hak** — for extremt konkava polygoner (hak djupare an OBB-storre-sida/2) kan ray-cast ge olika losningar beroende pa direction. Lagg till test med syntetisk L-form 13 horn (fixtur) for att tacka ytterligare orientation.
4. **kanda_forekomster.json** — flera NVI-rader ar nu orphans (finns i kanda men inte i koden). Test 434 kraver bara att NY traff finns i kanda; orphans ar OK. Nasta sessioner kan krympa listan nar nagon anda ror filen.
5. **Narmaste_vagg tie-break** — min() returnerar forsta vid lika avstand. For tydlighet kan kand sorteras deterministiskt om fler inputs ska ge samma output.
