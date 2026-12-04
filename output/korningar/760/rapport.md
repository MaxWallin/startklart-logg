# Avslutsrapport session 760 — Exempelpaket Lahäll 12:9, eldstaden flyttad

Max 2026-12-03. Inga kodändringar, inga commits, inget mot produktionen, inga mejl.

## BNU — indata

Nyckelord: indata

Läst `scripts/paket_lahall_615c.py` (genererade 2026-11-23-paketet) och `startklart/generators/fasad_geometri.py` (byggnad_matt, OBB-projektion). Hämtat samma byggnad som 2026-11-23 via `POST /fastighet/search` (riktig Lantmäteriedata — ingen mock-LM).

```
langd=12.40 m bredd=8.70 m obb_vinkel=101.3 grad
bounds (SWEREF99 TM) minx=674206.34 miny=6591229.24 maxx=674216.95 maxy=6591242.91
OBB origin=(674214.52, 6591242.95) lang_dir=(0.1965, -0.9805) kort_dir=(-0.9805, -0.1965)
Ny OBB-koord: sxm=6.20 (langd/2)  sym=2.17 (bredd/4 = mitt mellan nock och langsida)
Ny varldskoord: wx=674213.60 wy=6591236.44
Ny placement_x=7.2647 placement_y=7.2085 (lokalt mot bounds min)
OK indata.json skrivet
```

Indata samma som 2026-11-23 (sparade i `output/exempelpaket_760/indata.json`): takform sadeltak, vägghöjd 2,60 m, taklutning 27,0°, Contura i8, NVI 3000 invändig rökkanal 150 mm, barande betongplatta, rumsluft, kontrollplan eldstad standard. Beräknad nyplacering 2,175 m från nock (bredd/4 från långsida) → cc skorsten–nock 2,175 m, överensstämmer med specens «ca 2,2 m».

Status: OK

## BNV — regelmotor

Nyckelord: regelmotor

Genererat om hela paketet via `POST /api/generate/eldstad` med nya placement_x/placement_y. Ingen kodändring behövdes, ingen manuell styrning av skorstenshöjden — regelmotorn räknar.

```
Ny placement_lokal=(7.2647, 7.2085)
cc skorsten-nock forvantat 2.175 m
eld_pid=54a0db16-be2f-4c88-b88f-0d122c5ded0d sk_pid=5d2268ef-2d06-467a-b86d-269decc8b6a1
ZIP ur svaret: eldstad_taby_lahall_12_9_3ac6db05/taby_lahall_12_9_eldstad.zip
warnings: 0
zip sparad: /Users/max/StartKlart/output/exempelpaket_760/paket.zip (717069 bytes)
ZIP medlemmar: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf']
OK
```

Status: OK

## BNW — exempelpaket_760

Nyckelord: exempelpaket_760

Sparat zip och alla PDF:er under `output/exempelpaket_760/`, renderat PNG 100 dpi per sida (under `output/exempelpaket_760/png/`), skrivit `jamforelse.json`.

```
1_Situationsplan.pdf sidor=1 storlek=22234  andrad=True
2_Planritning.pdf sidor=1 storlek=39724  andrad=True
3_Fasadritning.pdf sidor=2 storlek=30919  andrad=True
4_Prestandadeklaration_eldstad.pdf sidor=1 storlek=537334  andrad=False
5_Prestandadeklaration_skorsten.pdf sidor=1 storlek=114247  andrad=False
6_Kontrollplan.pdf sidor=1 storlek=44339  andrad=True
kundguide.pdf sidor=1 storlek=50200  andrad=True
```

Nya mått från fasadritningens titelfält/text (jämförda mot 2026-11-23):

```
            NY                       GAMMAL 2026-11-23
Nock                   4,82 m        4,82 m
Avstand cc skorsten-nock 2,18 m      0,18 m
Skorsten over takbelaggning 1,50 m   1,00 m
Skorsten over nock       0,44 m      0,97 m
Skorstenens topp         5,26 m      5,79 m
Skorstenens bredd        0,22 m      0,22 m (oforandrat)
```

Ändrade filer: `1_Situationsplan.pdf`, `2_Planritning.pdf`, `3_Fasadritning.pdf`, `6_Kontrollplan.pdf`, `kundguide.pdf`. Oförändrade: `4_Prestandadeklaration_eldstad.pdf`, `5_Prestandadeklaration_skorsten.pdf` (tillverkarens datablad).

Not om specens filnamn: specen listar `3a_Fasadritning_langsida.pdf + 3b_Fasadritning_gavel.pdf (ensidiga, Uppsala)` och `4_Kontrollplan.pdf`. Täby 0160 följer ByggR-upplägget med `3_Fasadritning.pdf` i två blad och `6_Kontrollplan.pdf` (med prestandadeklarationerna på plats 4 och 5). Inga 3a/3b skapas för Täby — det gäller Uppsala.

Status: OK

## BNX — titelfalt

Nyckelord: titelfalt

Kontroll via pymupdf över varje PDF: text, antal sidor, storlek. Alla våra ritningar + kundguiden innehåller «Täby» och «Lähäll 12:9» i titelfält/rubrik.

```
1_Situationsplan.pdf bytes=22234 sidor=1   'Situationsplan - Eldstad/Rokkanal - Taby Lahall 12:9'
2_Planritning.pdf    bytes=39724 sidor=1   'Taby Lahall 12:9'  +  'Lahall 12:9' / 'Taby kommun'
3_Fasadritning.pdf   bytes=30919 sidor=2   'Lahall 12:9' / 'Taby kommun' (per blad)
6_Kontrollplan.pdf   bytes=44339 sidor=1   'Fastighetsbeteckning: Taby Lahall 12:9'
kundguide.pdf        bytes=50200 sidor=1   'Anmalan om eldstad / rokkanal - Taby kommun - Lahall 12:9'
```

Inga platshållar-PDF: minsta egen ritning = 22 234 bytes (> 5 kB). Prestandadeklarationerna 4 och 5 är tillverkarens egna datablad (537 kB respektive 114 kB), inte våra ritningar — de saknar fastighetsnamn vilket är väntat.

Sidor per blad: 1, 2, 6 och kundguiden har 1 sida = 1 blad. 3_Fasadritning har 2 sidor = 2 blad (långsida resp. gavel), som specen begär.

Status: OK

## HEAD

```
lokalt HEAD: 6294507 (docs: uppdatera CLAUDE.md och STATUS.md)
origin HEAD: 6294507 (origin/main - oforandrat denna session)
VPS:         ingen deploy denna session (produktion = 78e2d5f)
```

## Förslag

- Spara `scripts/paket_lahall_760.py` som variant av `paket_lahall_615c.py` med `sym = bredd/4`-placering som referens för fler exempelpaket (BFS-rimliga skorstenshöjder vid asymmetrisk placering).
- Komplettera `output/utskick_2026-11-23/lahall/sammanfattning.json` med ett fält `cc_skorsten_nock_m` så framtida sessioner slipper leta måttet i PDF-texten.
- Lägg till ett regressionstest som matar två placement-värden (nära nock + mitt mellan nock och långsida) och bekräftar att `Skorsten över takbeläggning` höjs när takytan sjunker — skulle fånga om regelmotorn någon gång slutar räkna om skorstenshöjden efter flytt.
