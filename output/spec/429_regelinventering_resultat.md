# Session 429 - Regelinventering: regeltext, hanvisningar och gransvarden utanfor regelregistret

Status: lasning. Ingen kodandring, ingen deploy. HEAD vid start = `f84a4290addebd3618f70caa7379e191168dd9cc` (origin/main).

Scope: alla hanvisningar (PBL, BBR, BFS, EN-standarder, Lag) och gransvarden (kvm, kg, meter) som ligger i `startklart/`, `static/` och `scripts/` (utom tester) men INTE i `data/regler/*.json`. Trafflistan slar sedan ihop med `405_kartlaggning_resultat.md` LC.

Register idag (`data/regler/`): `kontrollplan_eldstad` (facit, Akersberga Vedspisar), `skorsten_genomforing` (utkast), `skorstenshojd_nvi3000` (facit).

---

## OT - Baslinje och sokning

BASLINJE OK. `git switch main` + `git pull --ff-only` -> `Already up to date.` HEAD lokalt = origin/main.

Grep-resultat per mall (alla rader fran `startklart/` och `static/` utom tester):

- `PBL`-strangar i produktkod: 8 rader (alla 8 kommer in i traffabellen).
- `BBR`/`BFS`-strangar i produktkod: 0 rader (ar borttagna i session 424-427; registret agerar nu kalla via `kontrollplan_eldstad.json`).
- `NVI`-strangar i produktkod: 7 rader (fasadritning + eldstad-route + kundguide + eldstad.js).
- `EN 13229/EN 13240/EN 16510/EN 15250`-strangar i produktkod: 7 rader (DoP-val, dop/katalog, produktdata).
- `EN 1856-2`-utanfor-scope: 2 rader (admin.py + admin_dop.js).
- `4,5 m`/`4.5` i regelbetydelse: 9 rader (attefall-regel + resolver + routes).
- `Lag 2025:974`: 5 rader (resolver + ACTION_REGISTRY).
- `GDPR art. 13` + `lag (2000:832)`: 2 rader (fullmakt).
- `TUNG_ELDSTAD_KG = 400.0` + `GRANNHUS_TILLUFT_M = 10.0`: 2 konstanter (`produktdata.py`).
- `INRE_LINJE_M = 0.3` i `avstand_yttervagg.py` och `placering_zoner.py`.
- `kvm`/`kg`/`m` i `conditions`/`reason` for ACTION_REGISTRY: 15 rader.

```
BASLINJE OK
HEAD: f84a4290addebd3618f70caa7379e191168dd9cc
origin/main: f84a4290addebd3618f70caa7379e191168dd9cc
Grep startklart/ PBL|BBR|BFS|NVI|EN 1[36]: 24 unika regelforekomster i 12 filer
Grep static/ PBL|NVI: 6 forekomster i 2 filer
Grep scripts/ PBL i produktionskontext: 1 (e2e_201.py hardkodat svar - demo, ej produktion)
```

Status: OK.

---

## OU - Klassning (nyckelord: regelregister)

### Eldstad / rokkanal (rokkanal_typ-driven anmalan)

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 1 | `startklart/actions/__init__.py:57` | `Anmalan kravs enligt PBL 6 kap 5 § vid installation/vasentlig andring av eldstad` | Resultatsida: reason i banner; API `/api/actions/*` | hanvisning | nej | PBL 2010:900 9/6 kap (ej i docs/regler/) | hog (visas for kund) | Ny regel `pbl_eldstad_anmalan` med kalla=riksdagen.se paragrafbeteckning |
| 2 | `startklart/actions/resolver.py:118` | `Anmalan kravs vid installation av eldstad med ny rokkanal (PBL 6 kap 5 §). Sotarbesiktning kravs innan slutbesked.` | Resultatsida: reason | hanvisning | nej | samma | hog | samma regel |
| 3 | `startklart/actions/resolver.py:129` | `Anmalan kravs vid installation/andring av eldstad (PBL 6 kap 5 §). Sotarbesiktning kravs innan slutbesked.` | Resultatsida: reason | hanvisning | nej | samma | hog | samma regel |
| 4 | `startklart/actions/resolver.py:108` | `Utanpaliggande skorsten inom detaljplan kraver bygglov som vasentlig fasadandring (PBL 9 kap 2 §).` | Resultatsida: reason | hanvisning | nej | PBL 9 kap 2 § | hog | Ny regel `pbl_fasadandring` |
| 5 | `startklart/actions/resolver.py:142` | `Bygglov kravs - byggnaden ar kulturhistoriskt vardefull eller ligger inom skyddsomrade (PBL 9 kap 2 §).` | solceller-route reason | hanvisning | nej | samma | hog | samma regel |
| 6 | `startklart/actions/resolver.py:153` | `Anmalan kravs nar installationen vasentligen paverkar barande konstruktion eller brandskydd (PBL 6 kap 5 §).` | solceller-route reason | hanvisning | nej | PBL 6 kap 5 § | hog | samma som #1 |
| 7 | `static/index.html:1262` | `Anmalan kravs (PBL 6 kap 5 §) - kontrollplan maste lamnas in.` | Solceller-UI warn-box | hanvisning | nej | samma | hog | las regeltexten fran register i stallet for att hardkoda |
| 8 | `scripts/e2e_201.py:69` | `Anmalan kravs vid installation av eldstad med ny rokkanal (PBL 6 kap 5 §).` | demo-testskript | hanvisning | nej | - | lag | lamna som demo; speglar #2 |

### Skorsten / tak (NVI 3000-driven)

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 9 | `startklart/generators/fasadritning.py:598` | `Krav enligt NVI 3000 (fall %d): minst %s m over taktackningen` | Fasadritning-PDF (kund + kommun) | hanvisning+gransvarde | delvis | `skorstenshojd_nvi3000` (parametrar finns, textmallen inte) | hog | Flytta textmall till register-falt `malltext_krav` |
| 10 | `startklart/generators/fasadritning.py:614` | `Befintlig skorsten: hojden ej uppmatt - ritad enligt kravet i NVI 3000.` | Fasadritning (befintlig) | hanvisning | nej | - | hog | Ny regelradstext i `kontrollplan_eldstad` tillagget eller i `skorstenshojd_nvi3000` |
| 11 | `startklart/generators/fasadritning.py:623` | `Uppfyller inte kravet i NVI 3000.` | Fasadritning (befintlig, matt) | hanvisning | nej | - | hog | samma |
| 12 | `startklart/generators/fasadritning.py:601,620` | `minst 0,4 m over nock` | Fasadritning text (fall 1) | gransvarde | ja (`min_over_nock_m=0.4`) i `skorstenshojd_nvi3000.json` | NVI 3000 | medel | Byt hardkodat 0,4 till `_regel()['parametrar']['min_over_nock_m']` |
| 13 | `startklart/routes/eldstad.py:987` | `Under kravet i NVI 3000 (minst %s m over taktackningen).` | Upload-warning (resultatsida) | hanvisning | delvis | NVI 3000 | hog | samma som #9 |
| 14 | `startklart/generators/kundguide.py:283` | `Sotaren kontrollerar vid besiktningen att den befintliga skorstenen uppfyller hojdkravet enligt NVI 3000.` | Kundguide-PDF (kund) | hanvisning | nej | NVI 3000 | hog | lagg som `rad_i_guide` i register, eller hamta ur `skorstenshojd_nvi3000.kalla` |
| 15 | `static/js/eldstad.js:2136` | `Under kravet i NVI 3000 (minst ... m over taktackningen).` | UI-warn (befintlig skorsten) | hanvisning | delvis | NVI 3000 | hog | Backend levererar textmallen; JS hardkodar den inte |
| 16 | `static/js/eldstad.js:2293` | `Krav enligt NVI 3000: minst ... m over taktackningen` | UI-info (befintlig) | hanvisning | delvis | NVI 3000 | hog | samma som #15 |
| 17 | `static/js/eldstad.js:2305` | `Skorstenen uppfyller inte NVI 3000 (minst ...).` | UI-warn (befintlig, uppmatt) | hanvisning | delvis | NVI 3000 | hog | samma som #15 |
| 18 | `static/js/eldstad.js:2332` | `branschstandard (NVI 3000): ... m over taktackningen (fall ...)` | UI-text (fasadsteg) | hanvisning | delvis | NVI 3000 | hog | samma som #15 |

### Attefall / komplement / 4,5 m-regeln

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 19 | `startklart/routes/attefall.py:156` | `Avstand till allman vag ... (krav >= 4.5 m enligt PBL 9 kap 4a).` | Attefall-warning till kund | gransvarde+hanvisning | nej | PBL 9 kap 4a § | hog | Ny regel `pbl_9_4a_avstand_vag` i register, parameter `min_avstand_vag_m=4.5`. OBS: paragrafbeteckningen bor kontrolleras mot Boverket - "4a" ar oklar punkt |
| 20 | `startklart/routes/rivning.py:317` | samma text | Rivning-warning till kund | gransvarde+hanvisning | nej | samma | hog | samma |
| 21 | `startklart/rules/attefall.py:42` | `min_dist_to_border < 4.5` -> `Avstand till grans ... < 4.5 m - grannmedgivande kravs` | Attefall-API warning | gransvarde | nej | PBL/attefallsregel (4,5 m tomtgrans) | hog | Ny regel med parameter |
| 22 | `startklart/rules/attefall.py:6-14` | `max_single=30/50`, `max_ridge=4.0/4.5`, `pott=45.0/65.0` inom/utanfor detaljplan | Attefall-validering (anmalan/bygglov) | gransvarde | nej | Lag 2025:974 | hog | Ny regel `attefall_komplement` med parametrar; kallan ar Lag 2025:974 |
| 23 | `startklart/actions/__init__.py:10` | `Max 15 kvm BYA, nockhojd max 4,0 m, min 4,5 m till grans` | ACTION-registry condition-text | gransvarde | nej | Lag 2025:974 | hog | Flytta villkorstext till regel |
| 24 | `startklart/actions/__init__.py:188` | `Max 15 kvm, max 3 m nockhojd, bakom huvudbyggnaden, min 4,5 m till grans` (friggebod) | ACTION-registry condition | gransvarde | nej | Boverkets friggebodsregel | hog | Ny regel `friggebod` |
| 25 | `startklart/actions/__init__.py:121` | `Max 15 kvm, max 1,8 m over mark, direkt ansluten till en- eller tvabostadshus, inom 3,6 m fran huset` (altan) | ACTION-registry condition | gransvarde | nej | Boverkets altanregel | medel (altan disabled) | Parkera tills altan-flodet oppnas |
| 26 | `startklart/actions/resolver.py:27-37` | `Max 30 kvm per byggnad (Lag 2025:974)`, `totalt max 45 kvm`, `fr.o.m. 1 dec 2025` | Resolver-reason (Attefall) | gransvarde+hanvisning | nej | Lag 2025:974 | hog | samma regel som #22 |
| 27 | `startklart/actions/resolver.py:162` | `Lovfri atgard for en- och tvabostadshus sedan 1 dec 2025 (Lag 2025:974).` (solceller) | Resolver-reason | hanvisning | nej | Lag 2025:974 | hog | Ny regel `solceller_lovfri_2025` |
| 28 | `startklart/actions/__init__.py:83` | `Normalt lovfritt for en- och tvabostadshus sedan 1 dec 2025.` | ACTION-registry condition | hanvisning | nej | Lag 2025:974 | hog | samma som #27 |
| 29 | `static/js/ui.js:180-194` | `Utan bygglov upp till 30 kvm` x3, `Utan bygglov sedan 1 dec 2025` (solceller) | Stegchoice-UI | gransvarde | nej | Lag 2025:974 | medel | Las fran kommunkrav/register, inte hardkod i UI |

### Kontrollplan / rivning

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 30 | `startklart/generators/kontrollplan_rivning.py:124` | `Enligt PBL 10 kap. 6-8 §§` | Kontrollplan rivning PDF | hanvisning | nej | PBL 10 kap 6-8 §§ | hog | Ny regel `kontrollplan_rivning` i register (aterstar som sista bit fran 405 LC) |
| 31 | `startklart/generators/kontrollplan.py:37` | `Enligt PBL 10 kap. 6-8 §§` (komplementbyggnad) | Kontrollplan komplement PDF | hanvisning | nej | PBL 10 kap 6-8 §§ | hog | Ny regel `kontrollplan_komplement` i register |
| 32 | `startklart/generators/kontrollplan_rivning.py:8-81` | 12 kontrollpunkter hardkodade (`Inventering farligt avfall`, `Asbest omhandertaget`, ...) | Kontrollplan rivning PDF | kravlogik | nej | avfallsforordning 2020:614 + Boverkets rivningsplan-text | hog | Flytta radtextema till `data/regler/kontrollplan_rivning.json` med kalla=branschstandard el. Boverket |
| 33 | `startklart/generators/kontrollplan.py:40-61` | 10 kontrollpunkter hardkodade (`Utsattning`, `Grundlaggning`, `Stomme`, `Takstol/tak`, `Brandskydd`, `Vatrum`, `Ventilation`, `Isolering`, `Tillganglighet`, `Slutbesiktning`) | Kontrollplan komplement PDF | kravlogik | nej | BBR/branschstandard | hog | samma; flytta till register |
| 34 | `startklart/generators/kontrollplan_rivning.py:130` | legend `BH = Byggherre | E = Entreprenor | KA = Kontrollansvarig` | Rivning-PDF | definition | nej | - | lag | lagg i register som `legend_rader` |

### DoP / standarder

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 35 | `startklart/rules/dop_val.py:13-15` | `('EN 16510', 3), ('EN 13229', 2), ('EN 13240', 1)` | Val av basta DoP vid syskonrader | kravlogik | nej | Branschstandard (EN 16510 modernast) | medel | Ny regel `dop_standardordning` med prioritet + ikrafttradande; `kalla=branschstandard, status=utkast` |
| 36 | `startklart/dop/katalog.py:153,156` | `sektion = 'EN 16510'` / `'EN 13240'` | Jotul-skord | kravlogik | nej | Jotul.com sidrubriker | lag | Inget fel; speglar skordrubriken |
| 37 | `startklart/rules/produktdata.py:3-4` | `TUNG_ELDSTAD_KG = 400.0`, `GRANNHUS_TILLUFT_M = 10.0` | Avgor konstruktionshandling + tilluftkrav | gransvarde | nej | Branschstandard (ingenjorstabell + tilluftsregel) | hog | Ny regel `tung_eldstad` med parameter 400 kg och kalla=Boverkets allmanna rad eller tillverkar-krav |
| 38 | `startklart/rules/produktdata.py:10` | `en_standard.startswith('EN 15250')` -> tung_eldstad | Avgor konstruktionshandling for kakelugn | kravlogik | nej | EN 15250 (kakelugn) definition | hog | Lagg EN 15250 i `tung_eldstad.json` som `vikt_okand_impl_tung` |
| 39 | `static/js/eldstad.js:2027,2031-2032` | `eldstadens vikt ar over 400 kg.` + `eldstaden ar varmelagrande (EN 15250) och vikten ar okand.` | UI-banner konstruktionshandling | gransvarde+hanvisning | nej | samma som #37 | hog | Text levereras fran backend/register |
| 40 | `static/index.html:894` | `Kravs vid utanpaliggande skorsten, nar eldstaden vager mer an 400 kg eller nar en kakelugn eller annan varmelagrande eldstad saknar viktuppgift` | UI-hint konstruktionshandling | gransvarde+hanvisning | nej | samma | hog | samma |
| 41 | `startklart/routes/admin.py:714` | `utanfor_scope: EN 1856-2 stods ej` | Admin DoP-granskning | kravlogik | nej | Produktscope-beslut | lag | Intern - behover ingen regelfil |
| 42 | `static/js/admin_dop.js:432` | `EN 1856-2 (rokrorsanslutning) stods ej` | Admin UI | kravlogik | nej | samma | lag | samma |

### Avstand (interna geometriregler)

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 43 | `startklart/rules/avstand_yttervagg.py:12` | `INRE_LINJE_M = 0.3` (yttervaggens tjocklek) | Planritning + avstandsberakning | gransvarde | delvis | `skorsten_genomforing.vaggtjocklek_m=0.30` | medel | En kalla: lat `avstand_yttervagg` lasa `skorsten_genomforing.vaggtjocklek_m` |
| 44 | `startklart/rules/placering_zoner.py:INRE_LINJE_M` | samma, duplicering | samma | gransvarde | delvis | samma | medel | samma; inte dubbelt hardkodat |

### Lag / GDPR / kommunkrav

| # | Fil:rad | Citat (kort) | Paverkar | Typ | I register | Kalla | Risk | Forslag |
|---|---------|--------------|----------|-----|-----------|-------|------|---------|
| 45 | `startklart/generators/kontrollplan.py:269` | `enligt lag (2000:832) om kvalificerade elektroniska signaturer` | Fullmakt-PDF | hanvisning | nej | Lag 2000:832 | medel | Ny regel `fullmakt_bankid` om fullmakten ska fortsatt anvandas. Pilotmodell = ingen fullmakt |
| 46 | `startklart/generators/kontrollplan.py:277` | `Information om personuppgiftsbehandling lamnas separat enligt GDPR art. 13.` | Fullmakt-PDF | hanvisning | nej | GDPR 2016/679 art 13 | medel | samma |
| 47 | `startklart/rules/kommunkrav.py` (hela filen) | Fem pilotkommuner, krav-dict med `lage`, `lage_kalla.url`, `lage_kalla.citat`, `samlad_etikett`, `filtyper`, `max_mb` | Observera-rutan + Bilagor | kravlogik | delvis | Kommunens e-tjanst-sidor (citat finns) | hog | Flytta hela dict till `data/regler/kommunkrav_<kod>.json` med samma form som kontrollplan_eldstad.json (version, ikraft, senast_kontrollerad). Registret validerar datum |

Summering: 47 traffar i 15 filer. Av dem: `data/regler/` innehaller idag parametrarna till 3 av 47 (#12, #43, #44 delvis) + `kontrollplan_eldstad.json` som regel #1-8 skulle kunna peka till. Overiga 44 ligger hardkodade i produktkod.

Status: OK.

---

## OV - Sammanstallning och avslut (nyckelord: granska)

### Antal traffar per risk

| Risk | Antal | Andel |
|------|------:|------:|
| Hog  | 34 | 72 % |
| Medel | 8 | 17 % |
| Lag | 5 | 11 % |
| **Summa** | **47** | 100 % |

Traffar utan kalla i dag: 44 av 47 (allt som inte stodjer sig pa `kontrollplan_eldstad.json` eller `skorstenshojd_nvi3000.json`).

### Kallor som behovs (innan nasta regel flyttas in)

| Kalla (dokument) | Fran vem | Behovs for traffar | Status |
|-------------------|----------|---------------------|--------|
| PBL (SFS 2010:900) kap 6 § 5 | Riksdagen/Boverket (lagen.nu) | #1,#2,#3,#6,#7,#8 | Finns i Boverkets kunskapsbank - kraver nedladdning till `docs/regler/` |
| PBL kap 9 § 2 (fasadandring) | samma | #4,#5 | samma |
| PBL kap 9 § 4a (avstand allman vag) | samma | #19,#20 | samma - OBS "4a" bor verifieras; kan vara kap 9 § 2 st 3 eller plan- och byggforordningen |
| PBL kap 10 § 6-8 (kontrollplan) | samma | #30,#31 | samma |
| Lag 2025:974 (storre lovfria komplementbyggnader) | Riksdagen | #22,#23,#26,#27,#28,#29 | Finns pa riksdagen.se - nedladdning till `docs/regler/` |
| Boverkets allmanna rad om friggebod (4,5 m-regeln) | Boverket | #21,#24 | Hamtas fran Boverkets webb |
| NVI 3000 installationsanvisning (textmallar for fasadritning) | Akersberga Vedspisar / NVI | #9,#10,#11,#13-18 | Foto redan i `docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg` - texten behover extraheras |
| Boverkets avfallsforordning (SFS 2020:614) | Riksdagen | #32 | nedladdning |
| BBR/branschstandard for komplementbyggnads kontrollplan | Boverket/bransch | #33 | behover val av kalla |
| EN 15250 (kakelugn)-definitionen | CEN / SIS | #38 | dyr standard; refereras typiskt via Boverkets allm. rad |
| Branschregel: tung eldstad 400 kg kraver konstruktionshandling | Boverket allmanna rad om eldstader | #37,#39,#40 | nedladdning |
| Lag 2000:832 (elektroniska signaturer) | Riksdagen | #45 | nedladdning om fullmakt aktiveras |
| GDPR 2016/679 art 13 | EU | #46 | kanda referens |
| Kommunens e-tjanstsidor (fem pilotkommuner) | respektive kommun | #47 | citat redan i kommunkrav.py; skarmbild saknas i `docs/regler/` |

### Nasta steg (forslag, inte beslut)

1. `pbl_6_5.json` + `pbl_9_2.json` + `pbl_10_6_8.json` i `data/regler/` med `kalla=riksdagen.se/SFS 2010:900` och citat. Kontrollplan-generatorerna + resolver laser texten darifran.
2. `lag_2025_974.json` - en fil som samlar bade attefall-komplement- och solceller-regeln (samma lag).
3. `friggebod.json` + `attefall_komplement.json` med gransvardena idag (30/45 kvm inom detaljplan; 50/65 kvm utanfor; 4,5 m grans).
4. `nvi3000_text.json` (eller lagga `malltext_krav` i befintliga `skorstenshojd_nvi3000.json`) sa alla textmallar for NVI-rader kommer fran registret, bade PDF och UI.
5. `tung_eldstad.json` med parameter `vikt_grans_kg=400` och `tung_ar_default_for=['EN 15250']`.
6. `kommunkrav_<kod>.json` per pilotkommun, importeras av `rules/kommunkrav.py` i stallet for att vara hardkodad dict.

### JSON

Maskinlasbar lista med alla 47 traffar: `output/spar/fakta/regelinventering.json`. En post per traff med falten fil, rad, citat_kort, amne, paverkar, typ, i_register, kalla, risk, forslag.

granska.

Status: OK.
