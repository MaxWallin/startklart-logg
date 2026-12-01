# Kort granskning session 717

## COMMITS
9bca506 Ko 717: kundguiden fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30

## FALLNA KOMMANDON
- 2026-11-30T12:41:13Z exit=2 grep -l etjanst_falt /Users/max/StartKlart/startklart/data/byggr/
- 2026-11-30T12:53:30Z exit=1 python3 -m pytest tests/test_kundguide.py tests/test_kundguide_154.py tests/test_kundguide_header.py tests/test_kundguid
- 2026-11-30T12:54:06Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py -q
- 2026-11-30T12:54:10Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py -q
- 2026-11-30T12:54:33Z exit=1 python3 -m pytest tests/test_kundguide.py::test_kundguide_etjanst_falt_i_pdf tests/test_kundguide_r5.py::test_r5_7_tabel
- 2026-11-30T12:58:21Z exit=1 python3 -m pytest tests/test_kundguide_r5.py tests/test_kundguide.py tests/test_kundguide_z3.py -q
- 2026-11-30T12:58:52Z exit=1 python3 -m pytest tests/test_kundguide_z3.py -q
- 2026-11-30T12:59:20Z exit=1 python3 -m pytest tests/test_kundguide_etjanst_717.py tests/test_kundguide.py tests/test_kundguide_154.py tests/test_kun
- 2026-11-30T13:00:04Z exit=1 python3 -m pytest tests/test_kundguide_etjanst_717.py::test_fritext_fylls_med_standardtext tests/test_kundguide_etjanst_
- 2026-11-30T13:02:53Z exit=1 python3 -m pytest tests/ -q -k innehall or kundguide or kommun or profil or eldstad or pilotklart or steg --ignore=tests
- 2026-11-30T13:05:46Z exit=1 python3 -c $'\nimport json, os, sys\nsys.path.insert(0, \'/Users/max/StartKlart\')\nfrom startklart.kommuner.profil impo
- 2026-11-30T13:06:06Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunprofil_2580_596.py test
- 2026-11-30T13:06:23Z exit=1 python3 -m pytest tests/test_mejl_h5.py -x
- 2026-11-30T13:37:03Z exit=1 bash -c diff -u /Users/max/StartKlart/output/kartlaggning_716/guide_0115.txt /Users/max/StartKlart/output/kartlaggning_7
- 2026-11-30T13:37:06Z exit=1 bash -c diff -u /Users/max/StartKlart/output/kartlaggning_716/guide_0162.txt /Users/max/StartKlart/output/kartlaggning_7

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kundguide_etjanst_717.py (ny)
- Edit tests/test_kundguide_r5.py (HEAD)
  - gammal: assert 'Fr\u00e5ga' in t or 'Svar' in t, 'Fraga/Svar-rubriker saknas i uppgiftstabellen'
  + ny: assert ('F\u00e4lt' in t or 'Skriv' in t or 'Fr\u00e5ga' in t or 'Svar' in t), (
- Edit tests/test_kundguide_etjanst_717.py (ny)
  - gammal: assert 'Enbostadshus' in text
  + ny: assert 'bifogade handlingar' in text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIX - data i profilerna (etjanst_svar)
Status: OK
## BIY - kundguiden (Fyll i-tabell + stegtexter)
Status: OK
## BIZ - tester, commit
Status: OK

## FORSLAG
1. **Formulardata till kundguiden:** `routes/eldstad.py::_em_entry` stoppar in ett semantiskt `kalla`-falt sa att kundguiden inte behover pattern-matcha etikett. Da kan tabellen alltid plocka ratt varde ur formulardatan oavsett om kommunens etikett avviker fran byggr. Berorar bara en rad kod.
2. **Punktlistan i 0160:** Nar kunden fyller i Tabys informativa punktlista visas den som text i stegtexten. Overvag att lagga den som egna rader i tabellen med varde "Skriv i beskrivning" om layout-bredden racker.
3. **Ange rum / Referens for 2580:** idag blir vardet alltid "Fyll i". Om formularet lagger till rum-falt (tabell i resultatsidan) kan kundguiden fylla i. Billig vinst.
4. **Byggstart-datum:** Om profilen har `byggstart_offset_veckor` kan guiden rakna ut faktiskt datum (dagens + 6v) och skriva ut som default. Spar mojliga fel hos kunden.
5. **2580 fasadritning vid ny skorsten:** `etjanst_svar.fasadritning_kravs_ny_skorsten=true` ar satt men anvands inte av upload_rader. Nasta session kan koppla det till logik i upload.py sa att fasadritning visas som "kravs" i bilagetabellen vid utanpaliggande skorsten.
6. **gen_guide.py i output/kartlaggning_717:** generatorn ligger under output/ som tracakatalog. Bor kanske flyttas till scripts/ dir sa att varje session inte duplicerar koden.
