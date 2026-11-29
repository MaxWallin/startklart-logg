# Rapport session 620 - Steg 1 plan 290: nationell grundprofil + niva per kommun

## AVQ - grundprofil

Status: OK

Ny gren natt/2026-11-24 fran origin/main (c4ae37e). Ny fil `startklart/data/kommuner/_grund.json` med generiska bilagor (Situationsplan, Planritning, Fasadritning bara ny skorsten, Prestandadeklaration, Kontrollplan, Konstruktionshandling vid behov) och kallor PBL 9-10 kap, PBF 6 kap, BFS 2024:7 4 kap. 16 S, Boverket. `pilot: false`, `kod: "_grund"` (inte en kommun). `max_mb` + `dop_skorsten.niva` markerade `kalla_saknas`.

`profil.py`:
- `alla_profiler()` hoppar over filer som borjar med `_`
- `las_grund()` laser och validerar grundprofilen (kraver pilot=false + eldstad-dict)
- `slaihop(grund, profil)` deep-merge dar kommunens falt vinner (nycklar `borttag`/`tillagg` stods i signaturen men anvands inte an)
- `niva(kod)` returnerar int 0-3 (0 om saknas eller okand kommun)
- `_validera()` validerar nytt valfritt falt `niva` (int 0-3)

`niva` satt i 11 kommunprofiler:

```
0160 Taby       niva=3
0188 Norrtalje  niva=3
0115 Vallentuna niva=3
0117 Osterak    niva=3
0162 Danderyd   niva=3
0123 Jarfalla   niva=2
0163 Sollentuna niva=2
0186 Lidingo    niva=2
2380 Ostersund  niva=2
2580 Lulea      niva=2
2321 Are        niva=2
```

Filer som borjar med `_` hoppas over i `alla_profiler()`. `PILOTKOMMUNER` oforandrad (bekraftas av `test_pilotkommuner_och_text_ordagrant` i 571).

```
diff --stat:
 startklart/data/kommuner/0115.json |   1 +
 startklart/data/kommuner/0117.json |   1 +
 startklart/data/kommuner/0123.json |   1 +
 startklart/data/kommuner/0160.json |   1 +
 startklart/data/kommuner/0162.json |   1 +
 startklart/data/kommuner/0163.json |   1 +
 startklart/data/kommuner/0186.json |   1 +
 startklart/data/kommuner/0188.json |   1 +
 startklart/data/kommuner/2321.json |   1 +
 startklart/data/kommuner/2380.json |   1 +
 startklart/data/kommuner/2580.json |   1 +
 startklart/data/kommuner/_grund.json | ny (92 rader)
 startklart/kommuner/profil.py      | 60 andrade
 tests/test_grundprofil_620.py      | ny (67 rader)
```

## AVR - prova

Status: OK

Pytest-slutrad for test_kommunprofil_571, test_kommunprofil_572, test_kommunprofil_2321_615, test_kommunprofil_2380_595, test_kommunprofil_2580_596, test_pilotkommuner_180, test_frontend_kontrakt + test_grundprofil_620:

```
96 passed, 4 skipped, 1 warning in 15.83s
```

Baslinje 571-fixturen bytes oforandrad (samma `_eldstad_ur_profiler` -> `profil['eldstad']` vag; `niva` ligger pa toppniva och paverkar inte dumpen). `test_baslinjen_ar_identisk` passed.

Nyckelordet `passed` forekommer i slutraden.

HELA SVITEN KORS INTE (per spec).

## AVS - avslut

Status: OK

Commit pa `natt/2026-11-24`:

```
cf45c40 620: nationell grundprofil + niva per kommun (steg 1 plan 290)
14 files changed, 245 insertions(+)
```

Push:

```
* [new branch]      natt/2026-11-24 -> natt/2026-11-24
branch 'natt/2026-11-24' set up to track 'origin/natt/2026-11-24'.
```

`granska.py --session 620 --bas origin/main` kordes: `SKREV /Users/max/StartKlart/output/granskning/620.md`.

`git checkout main` klart (ren).

### _grund.json i sin helhet

```json
{
  "_meta": {
    "datum": "2026-11-24",
    "kalla": "Nationell grundprofil (620): PBL 9-10 kap, PBF 6 kap, BFS 2024:7 4 kap. 16 §, Boverket 'Att göra en anmälan'. Används som bas; varje kommun kan overrida fält. Inte en kommun — pilot=false."
  },
  "byggr": "_grund.json",
  "eldstad": {
    "bilagor": {
      "falt": [
        {"id": "splan", "etikett": "Situationsplan", "dokument": ["situationsplan"], "lage": "kravs", "lage_kalla": {"citat": "Situationsplan som visar byggnad och skorstenens placering", "url": "https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/"}, "skalor": [400, 500, 1000]},
        {"id": "plan", "etikett": "Planritning", "dokument": ["planritning"], "lage": "kravs", "lage_kalla": {"citat": "Planritning som visar eldstadens placering i rummet", "url": "https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/"}, "skalor": [100]},
        {"id": "fasad", "etikett": "Fasadritning (bara ny skorsten)", "dokument": ["fasad"], "lage": "kravs_om_ny_skorsten", "lage_kalla": {"citat": "Fasadritning krävs om åtgärden påverkar byggnadens yttre utseende, t.ex. ny skorsten utanpåliggande", "url": "https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/"}, "skalor": [100]},
        {"id": "dop", "etikett": "Prestandadeklaration", "dokument": ["dop_eldstad", "dop_skorsten"], "lage": "kravs", "lage_kalla": {"citat": "Prestandadeklaration (DoP) enligt BFS 2024:7 4 kap. 16 § för eldstad och skorsten", "url": "https://www.boverket.se/sv/byggregler/"}, "skalor": null},
        {"id": "kplan", "etikett": "Kontrollplan", "dokument": ["kontrollplan"], "lage": "kravs", "lage_kalla": {"citat": "Kontrollplan enligt PBL 10 kap. 6 §", "url": "https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/plan--och-bygglag-2010900_sfs-2010-900/"}, "skalor": null},
        {"id": "konstr", "etikett": "Konstruktionshandling (vid behov)", "dokument": ["konstruktionshandling"], "lage": "vid_behov", "lage_kalla": {"citat": "Konstruktionshandling vid behov enligt PBF 6 kap.", "url": "https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/plan--och-byggforordning-2011338_sfs-2011-338/"}, "skalor": null}
      ],
      "filtyper": ["pdf"],
      "format": "separata",
      "kalla": {"beskrivning": "Nationell grundprofil (PBL/PBF/BFS/Boverket)", "datum": "2026-11-24", "url": "https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/"},
      "max_mb": "kalla_saknas",
      "samlad_etikett": null
    },
    "dop_skorsten": {"kalla": {"citat": "DoP för skorsten enligt BFS 2024:7 4 kap. 16 §; nivå varierar per kommun", "url": "https://www.boverket.se/sv/byggregler/"}, "niva": "kalla_saknas"}
  },
  "kod": "_grund",
  "namn": "Nationell grundprofil",
  "pilot": false
}
```

## Forslag

Steg 2 (nasta session): borja flytta `fasad_text`, `filtyper`, `skalor` till `_grund.json` nar kommunerna faktiskt har samma varde, och plocka bort det ur kommunprofiler som da blir identiska. Infor samtidigt konsumenter av `niva(kod)` - t.ex. for att styra utseende/strikthet i framtida steg (1=standard, 2=verifierad, 3=verifierad-i-granskning). Fylla `max_mb` + `dop_skorsten.niva` i `_grund.json` med riktiga varden sa snart `_sparrar/undantag.json` eller en kalla finns. Infor `borttag`/`tillagg` i `slaihop()` nar forsta kommun behover det. Komplettera med `niva` for ovriga 279 kommuner vid steg 2b.

## HEAD

```
HEAD natt/2026-11-24: cf45c40c7d910bd5f1b52e408f423132d55154e5
origin/natt/2026-11-24: cf45c40c7d910bd5f1b52e408f423132d55154e5
origin/main:           c4ae37ee4599152ee1b7dabb3918542edcda41f3
git branch --show-current: main
```

VPS ej kontrollerad.

SAMLAT: OK
