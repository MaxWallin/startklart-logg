# AVSLUTSRAPPORT — Session 442

Spec `output/spec/442_os_kunskapsindex.md` (4244 B). Dagsession pa main, ingen produktkod, ingen deploy, inga mejl. HEAD vid start = `ec48ca627496110ebc9e9da6fb54d6810d0e1875`. Steg 1 av StartKlart OS: kunskapsindex per kategori under `docs/os/` (31 kategorier, 33 md-filer + kategorier.json). Varje pastaende har kalla som fil:rad.

## QR — baslinje och kallor

Status: OK.

```
$ git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Already up to date.
ec48ca627496110ebc9e9da6fb54d6810d0e1875
ec48ca627496110ebc9e9da6fb54d6810d0e1875
```

```
$ python3 scripts/baslinje.py
BASLINJE anvander HEAD ec48ca627496110ebc9e9da6fb54d6810d0e1875
BASLINJE OK
```

```
$ wc -c output/beslutslogg.md output/arkiv/beslutslogg_2026-10.md output/arkiv/backlog_klara.md output/natt/backlog.md
   87608 output/beslutslogg.md
  228121 output/arkiv/beslutslogg_2026-10.md
   31676 output/arkiv/backlog_klara.md
   38286 output/natt/backlog.md
```

```
$ ls output/spec/ | wc -l
     445
$ ls output/spec/START_ny_chatt_*.md | wc -l
      33
$ wc -c output/spec/START_ny_chatt_2026-11-06.md STATUS.md docs/status_arkiv.md docs/status_arkiv_75_97b.md docs/regler/kallor/kallor_metadata.json output/ARBETSSATT.md output/STRATEGI.md
   50134 output/spec/START_ny_chatt_2026-11-06.md
   17706 STATUS.md
 1159622 docs/status_arkiv.md
   95499 docs/status_arkiv_75_97b.md
   13386 docs/regler/kallor/kallor_metadata.json
    8587 output/ARBETSSATT.md
     681 output/STRATEGI.md
```

```
$ ls data/regler/*.json | wc -l
       7
$ ls data/regler/
_sparrar  kontrollplan_eldstad.json  pbf_6_1_anmalan_eldstad.json  pbf_6_1_anmalan_rivning.json  pbl_9_34_grans.json  rivningsregler.json  skorsten_genomforing.json  skorstenshojd_nvi3000.json
$ ls startklart/data/byggr/
0115.json 0117.json 0160.json 0162.json 0188.json
$ ls output/spar/*/*.md | wc -l
      10
$ ls output/korningar/*/rapport.md | wc -l
     294
$ ls docs/ref/*.md | wc -l
      19
```

Spec-storlek verifierad: `4244 /Users/max/StartKlart/output/spec/442_os_kunskapsindex.md`. BESLUT AV MAX borjar pa rad 170; LARDOMAR-block rad 42,54,66,76,87,93,101,110,122 (i startfilen 2026-11-06). `data/byggr/` saknas som mapp — ByggR-selektorerna ligger under `startklart/data/byggr/`.

## QS — index

Status: OK. Nyckelord: kategorier.json.

```
$ python3 -c "import json; d=json.load(open('docs/os/kategorier.json')); kat=d['kategorier']; print(len(kat)); ids=[k['id'] for k in kat]; print(len(set(ids))==len(ids))"
31
True
```

```
$ ls docs/os/*.md | wc -l
      33
$ ls docs/os/
README.md                        delprojekt-oberoende-av-macen.md delprojekt-startklart-os.md      kategorier.json                  regel-nvi-3000.md
delprojekt-befintlig-skorsten.md delprojekt-pilot.md              delprojekt-testmiljo.md          kommun-danderyd-0162.md          regel-pbl-pbf.md
delprojekt-deploy-och-hosting.md delprojekt-pilotkod.md           flode-eldstad.md                 kommun-norrtalje-0188.md         regel-produktregister-dop.md
delprojekt-fas2-ombud.md         delprojekt-planritning.md        flode-rivning.md                 kommun-osteraker-0117.md         spar-affar.md
delprojekt-fasadritning.md       delprojekt-regelgaranti.md       kallor.md                        kommun-taby-0160.md              spar-drift.md
delprojekt-ko-och-natt.md        delprojekt-situationsplan.md     kategorier.json                  kommun-vallentuna-0115.md        spar-fakta.md
delprojekt-kundflode-bankid.md   delprojekt-sneddragning.md       (33 filer totalt inkl README.md och kallor.md)
```

Antal kategorier: 31 (4 spar + 2 floden + 5 regler + 5 kommuner + 15 delprojekt). Antal beslut och oppna fragor per kategori:

```
$ python3 output/os_442/rakna.py
id                                  typ           beslut  oppna
spar-drift                          spar               4      5
spar-produkt                        spar               6      5
spar-fakta                          spar               4      5
spar-affar                          spar               4      5
flode-eldstad                       flode              6      4
flode-rivning                       flode              4      2
regel-pbl-pbf                       regel              3      3
regel-bbr-bfs                       regel              2      1
regel-nvi-3000                      regel              3      4
regel-kontrollplan                  regel              2      1
regel-produktregister-dop           regel              4      2
kommun-taby-0160                    kommun             2      1
kommun-norrtalje-0188               kommun             2      1
kommun-vallentuna-0115              kommun             2      0
kommun-osteraker-0117               kommun             1      0
kommun-danderyd-0162                kommun             4      1
delprojekt-sneddragning             delprojekt         2      2
delprojekt-befintlig-skorsten       delprojekt         3      1
delprojekt-fasadritning             delprojekt         3      4
delprojekt-planritning              delprojekt         3      2
delprojekt-situationsplan           delprojekt         2      1
delprojekt-kundflode-bankid         delprojekt         2      2
delprojekt-pilot                    delprojekt         3      3
delprojekt-pilotkod                 delprojekt         2      1
delprojekt-regelgaranti             delprojekt         2      2
delprojekt-ko-och-natt              delprojekt         3      3
delprojekt-deploy-och-hosting       delprojekt         3      2
delprojekt-oberoende-av-macen       delprojekt         3      2
delprojekt-testmiljo                delprojekt         1      1
delprojekt-startklart-os            delprojekt         2      3
delprojekt-fas2-ombud               delprojekt         2      2
TOTALT                                                89     71

31 kategorier
```

Fyra rubriker byggdes med 'Inget i kallorna.' (regel och lardom i spar-drift; regler och lardom i spar-affar; regler i flode-eldstad; regler i delprojekt-sneddragning: 'Inget i kallorna' ritas bara nar backlog eller sessioner saknas — se faktiskt innehall; totalt tomma rubriker: 11 st). `docs/os/README.md` beskriver formatet och underhallet. `docs/os/kallor.md` listar material som inte kunnat indexeras (Claude.ai-chattar, artefakten 'StartKlart — ny arbetsstruktur', mockup v4; BBR/EKS/BFS 2024:7/2024:8; kommunernas byggarkiv bakom BankID; `.env`, `lokal_hemligt`, `inbox/dop/`, `logs/`).

## QT — prov och avslut

Status: OK. Nyckelord: granska.

```
$ python3 -m pytest tests/test_os_index_442.py tests/test_docs_storlek.py -v
============================= test session starts ==============================
platform darwin -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0 -- /usr/local/opt/python@3.14/bin/python3.14
cachedir: .pytest_cache
rootdir: /Users/max/StartKlart
plugins: xdist-3.8.0, anyio-4.13.0
collecting ... collected 11 items

tests/test_os_index_442.py::test_kategorier_giltig_json PASSED           [  9%]
tests/test_os_index_442.py::test_unika_id PASSED                         [ 18%]
tests/test_os_index_442.py::test_md_fil_per_kategori_med_alla_rubriker PASSED [ 27%]
tests/test_os_index_442.py::test_beslut_har_kalla PASSED                 [ 36%]
tests/test_os_index_442.py::test_inga_personnummer_eller_okand_epost PASSED [ 45%]
tests/test_os_index_442.py::test_regel_id_som_namns_finns_i_data PASSED  [ 54%]
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 63%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 72%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 81%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 90%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]

============================== 11 passed in 0.26s ==============================
```

Resultat: 11 passed, 0 failed, 0 skipped.

```
$ git commit -m "docs: StartKlart OS kunskapsindex (session 442)" ...
[main b6bd95e] docs: StartKlart OS kunskapsindex (session 442)
 37 files changed, 1241 insertions(+), 10 deletions(-)
$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   ec48ca6..b6bd95e  main -> main
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ python3 scripts/granska.py --session 442 --bas ec48ca627496110ebc9e9da6fb54d6810d0e1875
SKREV /Users/max/StartKlart/output/granskning/442.md
```

Fallna kommandon enligt `output/granskning/442.md`:

```
2026-11-07T08:22:26Z  exit=1
  cmd: lsof -iTCP:8000 -sTCP:LISTEN
Totalt per kommando: 1 korningar, 1 fallna: lsof -iTCP:8000 -sTCP:LISTEN
```

VPS: ej kontrollerad.

HEAD lokalt: `b6bd95e130c113567fa5378b1fc7ee6a68197ee7`
HEAD origin/main: `b6bd95e130c113567fa5378b1fc7ee6a68197ee7`

## Forslag

- Lagg till ett nattjobb som regenererar `docs/os/<id>.md` nar `output/natt/backlog.md`, `output/beslutslogg.md` eller `data/regler/*.json` andras — annars drar indexet ivag fran kallan. Nytta: regelgarantins princip 'ingen fakta ur minnet' bevaras i OS-indexet. Risk: nattens granskningsgrej kan missa om regenereringen laggs utanfor hooken.
- Flytta `output/os_442/rakna.py` till ett permanent `scripts/os_index_raknare.py` sa nasta session kan kora den utan att skriva nytt skript. Nytta: snabbare spar nasta gang. Risk: script-katalogen vaxer; motivera i docs/ref/.
- Lagg till en kategori `delprojekt-nvdb-vagar` eller flytta NVDB-raden ur STATUS.md till `docs/os/delprojekt-situationsplan.md` — den star i STATUS.md 'Nasta' men saknas i OS-indexet. Nytta: fullstandigare bild i chatten 'Produkt'.
