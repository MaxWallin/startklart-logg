# Avslutsrapport session 750

Utredning (las-bar) for 0114 Upplands Vasby: sektionsritning + gavelfasad med skorstenshojd over nock och taktackningsmaterial. Inga andringar i kod/tester/data. Nya filer under `output/korningar/750/`.

## BMR - nulage

### 1. Vilka ritningar ritmotorn gor i dag for eldstad

Fasadritning for eldstadsflodet ritas av `startklart/generators/fasadritning.py:1862` (`rita_fasadritning`). Tva blad pa A3:

- Blad 1 - langsida: `_bygg_blad_1` (kallas `fasadritning.py:2006-2010`), ritar `_rita_vy_langsida` (`fasadritning.py:1470`).
- Blad 2 - GAVEL: `_bygg_blad_2` (`fasadritning.py:2013-2020`), ritar `_rita_vy_gavel` (`fasadritning.py:1638`). Gavelvyn har skorsten, mattsatt nockhojd ("Nock X,X m") och "Skorsten over nock Y,Y m" via `_rita_matt_vy` (`fasadritning.py:292-340`).

Planritning: `startklart/generators/planritning_eldstad.py` (planritning_inomhus for eldstad).
Kontrollplan eldstad: `startklart/generators/kontrollplan_eldstad.py`.
Prestandadeklaration: `startklart/dop/` (DoP for eldstad+rokkanal).
Situationsplan: `startklart/generators/situationsplan.py`.

Sektionsritning i `startklart/generators/sektionsritning.py` (56 rader, platta, rumshojd, regelstomme) ar en GENERISK attefall-mall och anvands bara i `startklart/routes/attefall.py:124`. Den ritar INTE eldstad, bjalklag eller skorstenens genomforing. Inte med i eldstad-actionens `required/optional_documents` (`startklart/actions/resolver.py`) annat an som optional i vissa fall.

Skorstenens hojd over nock (A-matt, over_nock_m) ritas och matts redan i gavelvyn — bekraftat i mock-korning (`meta.skorsten_over_nock_m = 1.0`, `meta.skorsten_over_takbelaggning_m = 1.0`):

```
{
  "nockhojd_m": 4.54,
  "skorsten_topp_m": 5.54,
  "skorsten_over_nock_m": 1.0,
  "skorsten_over_takbelaggning_m": 1.0,
  "nvi_fall": 1,
  "nvi_min_over_taktackning_m": 1.0,
  "nvi_min_over_nock_m": 1.0,
  "sidformat": "A3",
  "skala_blad_1": 50,
  "skala_blad_2": 50
}
```

Taktackningsmaterial finns INTE som indata i formularet:

```
$ bash scripts/k.sh grep -n 'taktackningsmaterial\|taktack_material' /Users/max/StartKlart/static/index.html /Users/max/StartKlart/static/js/eldstad.js /Users/max/StartKlart/startklart/routes/eldstad.py
(ingen traff)
```

Enda formfaltet som beskriver taket ar `takform` (sadeltak/pulpettak/valmat), via `static/js/eldstad.js:507` (`eld-takform-grid`). Ingen etikett/text med takmaterialet skrivs pa ritningen. `_takbelaggning_hojd` (`fasadritning.py:362`) beraknar bara geometrin for mynning over tak, inte materialtyp.

Status: OK

### 2. docs/ref/fasadritning_utredning.md och regelkallor for skorstenshojd

`docs/ref/fasadritning_utredning.md` finns (session 127, 2026-10-12). Behandlar vad kommuner kraver pa fasadritning och Boverkets BBR 6:741-6:743 (ej citerat i koden) som skorstenens placering/mynning.

Regelkallor i `data/regler/`:

```
$ bash scripts/k.sh ls /Users/max/StartKlart/data/regler/
_sparrar
kontrollplan_eldstad.json
pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json
pbl_9_34_grans.json
rivningsregler.json
skorsten_genomforing.json
skorstenshojd_nvi3000.json
```

- `skorstenshojd_nvi3000.json`: `status: facit`, NVI 3000 fall 1-3. `min_over_taktackning_m = 1.0`, `min_over_nock_m = 0.4`. `kalla.citat` ur NVI 3000-dokumentet, `kontrollerad_av = NVI 3000 via Akersberga Vedspisar, 2026-11-05`. ANVANDS redan i fasadritningen (`startklart/rules/nvi3000.py`).
- `skorsten_genomforing.json`: `status: utkast`, sneddragning + klampning, parametrar utan kalla ("utkast StartKlart 2026-11-05: parameterforslag ... vantar pa besked fran firmorna").

Ingen regelpost finns for "taktackningsmaterialet skall anges pa ritningen" (det ar kommunkrav, inte BBR). Ingen for "sektionsritning for eldstad".

Status: OK

### 3. Vilka kommuner som har Sektionsritning som bilagefalt

```
$ for f in 0114 0139 0183 0184 0187; do python3 -c "import json; d=json.load(open('startklart/data/kommuner/$f.json')); [print(f.get('id'), f.get('lage')) for f in d.get('eldstad',{}).get('bilagor',{}).get('falt',[]) if f.get('id') == 'sektionsritning']"; done
0114: sektionsritning kravs
0139: sektionsritning valfri
0183: sektionsritning valfri
0184: sektionsritning valfri
0187: sektionsritning valfri
```

Ovriga `grep -l '"id": "sektionsritning"' startklart/data/kommuner/` ger 5 filer: 0114, 0139, 0183, 0184, 0187 (de fem pilotkommunerna). Bara 0114 har `lage: kravs`; ovriga `valfri`. `0160.json` har bara `Marksektionsritning` (annat).

Status: OK

### Mock-paket for 0114 standardfallet

Korning via `output/korningar/750/mock_paket.py` (8x10 m sadelstug, vagg 2.5 m, taklutning 27 grader, invandig rokkanal mitt pa huset):

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/750/mock_paket.py
{
  "fasad_pdf": "/Users/max/StartKlart/output/korningar/750/0114_fasadritning.pdf",
  "fasad_png": "/Users/max/StartKlart/output/korningar/750/0114_fasadritning.png",
  "sektion_png": "/Users/max/StartKlart/output/korningar/750/generisk_sektionsritning.png",
  "fasad_fel": null
}
```

Resolver eldstad + invandig:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/750/resolver_check.py
{
  "legal_type": "anmalan",
  "documents": [ "situationsplan", "planritning", "kontrollplan", "prestandadeklaration" ],
  "optional_documents": [ "fasadritning", "sektionsritning", "foto", "konstruktionshandling" ]
}
```

Vilka ritningar kommer FAKTISKT ut i paketet for 0114 i dag:

- 1_Situationsplan.pdf
- 2_Planritning.pdf (planritning_eldstad)
- Fasadritning (gavel-blad finns i samma PDF - redan 'blad 2')
- 3_Prestandadeklaration_eldstad.pdf + skorsten
- 4_Kontrollplan.pdf

Sektionsritning for eldstad GENERERAS EJ (bekraftat i `kommuner/0114.json:42`: "kommunen begar sektionsritning (genereras ej av StartKlart)"). Taktackningsmaterial skrivs INTE pa fasadritningen.

Skarmbild pa fasadritningen: `output/korningar/750/0114_fasadritning.png` (117 688 byte) och PDF `0114_fasadritning.pdf` (29 107 byte) — tva blad A3, blad 2 = gavel med nock + skorsten over nock 1,0 m. Generisk attefall-sektion `generisk_sektionsritning.png` (65 511 byte) finns ocksa med for jamforelse.

Status: OK

## BMS - forslag

`output/korningar/750/forslag.md` skriven (4,0 KB). Innehall:

- (a) Gavelfasad med taktackningsmaterial: 1 session, ~450 rader + 3 tester. Nytt formfalt `taktackningsmaterial` (val), textrad i `_rita_vy_gavel`, samma strang pa resultatsida/mejl/kundguide. Risk: hall en strang per paket; pulpettak-flip pakar inte texten. Krav regelpost `kommunkrav_0114_eldstad.json` med ordagrant upplandsvasby.se-citat (status facit).
- (b) Sektionsritning for eldstad: 3-4 sessioner, ~700 rader totalt. Nya formfalt `eldstad_hojd_m`, `bjalklag_typ`. Ny `startklart/generators/sektionsritning_eldstad.py` som ritar A-A genom skorstenen, atervanvand geometri fran fasad_geometri.py. Koppla in i eldstadsflodet (resolver `required_documents`, merge.py, zip-filnamn `5_Sektionsritning.pdf`). Risker: bjalklag ej i Lantmateriet (defaults markeras antagande), sektionslinje maste vara entydig (A-A = genom skorstens X), brandregler for rokkanal (BBR 5:4 + NVI 3000) ger ny regelpost initialt som `status: utkast`.
- Regelkallor att lagga till: `data/regler/kommunkrav_0114_eldstad.json` (facit), `data/regler/sektion_rokkanal_brannbart.json` (utkast forst, undantagspost tills facit).
- Hur Max far se ritningarna fore deploy: per session genereras PDF via ett mock-skript under `output/korningar/<N>/` som Max oppnar pa Macen; regelgranskning enligt regel 433 kors fore ko; inget deploy forran explicit DEPLOY_GODKAND.

Status: OK

## HEAD lokalt / origin / VPS

```
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
fac9d6cabec819e18c4e588972e9dbaf27c13902
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
fac9d6cabec819e18c4e588972e9dbaf27c13902
$ bash scripts/k.sh git -C /Users/max/StartKlart status --short
(ren arbetskopia)
```

VPS: EJ KONTROLLERAD (enligt specen).

## Forslag

- Dela (a) och (b) i tva skilda sessioner. (a) ar liten och kan prioriteras dar 0114 vill se taktackningsmaterial skrivet pa ritningen redan nu. (b) kraver en regelrunda forst (BBR 5:4 + NVI 3000) sa sektion_rokkanal_brannbart kan bli facit innan den anvands i kundhandling.
- Formularfaltet `taktackningsmaterial` passar in i befintlig takform-grid (`static/js/eldstad.js:507`) som en foljdfraga - inget nytt formatblock behovs.
- Fasadritningens blad 2 ar redan "gavelfasad med skorsten over nock" - det kommunen formellt begar ar ALLTSA till 90 % redan uppfyllt. Enda som saknas ar textetiketten "Taktackning: &lt;val&gt;". Detta kan Max vilja visa Upplands Vasby direkt i nasta mejl.
- Overvag att behalla `startklart/generators/sektionsritning.py` som i dag (attefall-mall) men dopa den till `sektionsritning_attefall.py` i (b)-arbetet for att undvika att fel generator kallas for eldstad.
