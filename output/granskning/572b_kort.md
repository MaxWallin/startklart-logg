# Kort granskning session 572b

## COMMITS
62ad37a Tester: pilotlistor 8 kommuner (572b)

## FALLNA KOMMANDON
- 2026-11-20T19:34:08Z exit=1 ls /Users/max/StartKlart/data/kommunprofiler/
- 2026-11-20T19:39:21Z exit=2 bash -c grep -n \"def download_fastighetsindelning\\\|def download_byggnader\\\|def find_fastighet_by\" /Users/max/Start
- 2026-11-20T19:41:54Z exit=1 bash -c $'python3 -c "\nimport os\nos.environ.setdefault(\\"LM_CLIENT_ID\\", \\"dummy\\"); os.environ.setdefault(\\"LM_C

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0160', '0162', '0188'}
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188']
  + ny: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188']
  + ny: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AOL — PILOTKOMMUNER (sparrade testrader)
Status: OK
## AOM — EREMITEN (riktiga ritningar)
Status: OK
## AON — SAMLAT (tester och avslut)
Status: OK

## FORSLAG
- 0186 2_Planritning levereras som PNG istallet for PDF - undersok varfor; det kan bryta kommunens krav pa PDF-bilagor i e-tjansten.
- 0186 profil har bilagerubriken "Produktinformation" men zip:en har inget sant fallet - kontrollera om produktinformation ska fyllas automatiskt eller tas bort ur profilen.
- 0123/0186 planritningar skalas sa att fastighet dominerar och byggnad blir visuellt liten - fundera pa om planritningen ska zooma in pa byggnadens bbox istallet for att visa hela fastigheten.
- 0123 Fasadritning blad 1: maattexten langst upp verkar vara oklart (mork siffra). Kontrollera grafisk rendering vid storre langsider.
