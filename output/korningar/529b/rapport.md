# Session 529b — Avslutsrapport

Spec: `output/spec/529b_skorsten_bredd.md` (4827 B, kontrollerat med `bash scripts/k.sh wc -c` = `4827`).
Bas (HEAD fran ADS start): `18c094a45423d0475078fd96c7a77d0862636d63`.

## ADS — kod

Status: OK. Nyckelord: Justera skorsten.

Andringar:

```
 scripts/yttermatt_529.py              | 217 ++++++++++++
 startklart/generators/fasadritning.py |  58 ++--
 startklart/routes/eldstad.py          |  13 +-
 startklart/routes/produkter.py        |   3 +
 static/index.html                     |  17 +-
 static/js/eldstad.js                  |  73 +++-
 tests/test_skorsten_bredd_529.py      | 310 ++++++++++++++++
```

Nyckelbeslut i `startklart/generators/fasadritning.py`:

- Ny konstant `SKORSTEN_BREDD_STANDARD_M = 0.25` (typisk ytter-diameter for
  isolerad stalskorsten enligt RISEFR-kallorna 0,224 m resp. 0,265 m).
- `_SKORSTEN_BREDD_M = SKORSTEN_BREDD_STANDARD_M` — bakatkompatibel alias
  sa att 7 befintliga testfiler som importerar namnet fortsatter fungera.
- Ny `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` som default i
  `_takbelaggning_hojd` (fysiskt fotavtryck genom taket for
  NVI3000-berakningen — separat fran display-bredden; preserves
  `test_fasad_nvi3000_408.py`).
- Alla direktreferenser till `_SKORSTEN_BREDD_M` i ritfunktionerna
  (`_rita_matt_vy`, `_takbelaggning_hojd`, `_rita_skorsten_pa_tak`,
  `_rita_vy_langsida`, `_rita_vy_gavel`) ersatta med
  `_skorsten_bredd_matt_m(d)` / `_skorsten_bredd_resolved_m(d)` / ny
  `skorsten_bredd_m`-kwarg. Prioritet: anvandarens justerade bredd >
  produktens yttermatt > standardmatt.
- `meta['skorsten_x_m_i_{langsida,gavel}_vy']` rundas till 3 decimaler
  (preserves `test_505b_utanpaliggande_skorsten_utanfor_gavel`).

`startklart/routes/eldstad.py`:

- `_bygg_fasad_dict` tar `skorsten_bredd_m=None` kwarg.
- `/api/eldstad/fasad_forhandsvisning` + `/api/generate/eldstad` har
  nya Form-faltet `skorsten_bredd_m` som normaliseras via
  `_normalisera_tal`.
- Resolvern for `sk_produkt_id` kopierar `specs.yttermatt_bredd_m` som
  default nar form-faltet saknas.

`startklart/routes/produkter.py`: `_bygg_skorsten_post` exponerar
`yttermatt_bredd_m`, `yttermatt_form` och `yttermatt_djup_m`.

`static/index.html`:

- Ny rubrik `<div class='section-label' id='eld-rubrik-justera-tak'>
  Justera tak</div>` mellan fasad-intro och takform-grid.
- Ny rubrik `<div class='section-label'
  id='eld-rubrik-justera-skorsten'>Justera skorsten</div>` ovanfor
  skorsten-raderna.
- Ny `fasad-rad` + `fasad-rad-detalj` med range 0,10-1,00 m (steg 0,01)
  for `eld-skorstenbredd-m`/`-r`.
- Ny field-hint 'Standardmatt - justera till verkligt matt' som doljs
  nar varde kommer fran registret eller anvandaren justerat.
- Cacheversion `?v=20261113b` -> `?v=20261114a` (12 forekomster).

`static/js/eldstad.js`:

- `_eldFasadJust` + `_eldFasadNollstallRader` far nycken `skorstenbredd`.
- `_eldFasadUppdateraRadtexter` uppdaterar radtexten med markor
  `justerat` / `ur registret` / `standardmatt`.
- `eldFasadForhandsvisa` + genereringsflodet lagger till
  `fd.append('skorsten_bredd_m', ...)` nar anvandaren justerat eller
  nar produkten har ett yttermatt-startvarde.
- `skModChange` seedar `_eldSkorstenYtterMatt` + input-faltet fran
  `mod.yttermatt_bredd_m` nar produkt valts.

Kartlaggning av justerbara varden i fasadsteget — **fore** (ingen
gruppering): Takform-grid, `Vagghojd`, `Taklutning`/`Nockhojd`,
`Skorstenens hojd over taket`, A-punkt-rad, cc-rad. **Efter**:
rubriken `Justera tak` ovanfor Takform + Vagghojd + Taklutning +
Nockhojd; rubriken `Justera skorsten` ovanfor ny `Skorstenens bredd`
+ befintlig `Skorstenens hojd over taket` + A-punkt + cc. Befintliga
etiketter (`Vagghojd`, `Taklutning`, `Nockhojd`, `Skorstenens hojd
over taket`, `Beraknas nar eldstaden ar placerad.`) bevaras exakt sa
att tester som letar efter texten fortsatt hittar dem.

Testkorning (utan server):

```
pytest tests/test_fasad*.py tests/test_fasadritning_*.py tests/test_skorsten_bredd_529.py
187 passed, 17 skipped, 6 warnings in 111.34s
```

Testkorning (med server pa localhost:8000):

```
pytest tests/test_skorsten_bredd_529.py
14 passed, 5 warnings in 43.96s
```

Smal batch frontend+docs:

```
pytest tests/test_skorsten_*.py tests/test_skorstenar_*.py tests/test_skorstenshojd_*.py \
       tests/test_skorstenslista_*.py tests/test_frontend_sektioner.py \
       tests/test_frontend_kontrakt.py tests/test_cacheversion_519.py \
       tests/test_docs_storlek.py
74 passed, 22 skipped in 5.23s
```

Inga nya `failed`, inga nya `skipped`. Inga befintliga tester andrade
(`test_fasad_bredd_526.py` orort).

Bilder till `output/e2e_529/`:

```
nvi3000_yttermatt_0_224.png  92352 bytes  'Skorsten 0,22 m' ovanfor smal skorsten
nvi3000_yttermatt_0_224.pdf  27097 bytes
standardmatt_0_25.png        92405 bytes  'Skorsten 0,25 m' (default)
standardmatt_0_25.pdf        27085 bytes
justerad_0_40.png            92371 bytes  'Skorsten 0,40 m' (anvandarens val)
justerad_0_40.pdf            27079 bytes
ui_dator.png                 87916 bytes  rubriker syns + Skorstenens bredd-rad
ui_iphone.png                74545 bytes  samma rubriker + rad i mobilvy
```

Claude-lasning av `nvi3000_yttermatt_0_224.png`: tydlig text
`Skorsten 0,22 m` ovanfor en smal skorsten (markant smalare an fore
529 sedan standarden sankts fran 0,5 till 0,25). Mattpilar
(`_tick45`) och hjalp-linjer korsar inga andra texter. `Skorsten over
nock 1,00 m`, `Skorstenens topp 5,64 m`, `Nock 4,64 m`, `Takfot 2,60 m`
och niva-trianglar oforandrade i hogerkolumnen. ANMARKNINGAR under
`Krav enligt NVI 3000 (fall 1)` visar `minst 1,3 m over
taktackningen` (`_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` bevarar
NVI-matematiken).

## ADT — data

Status: STOPP for `--apply` (PreToolUse-hook). Dry-run OK. Nyckelord: yttermatt_bredd_m.

Dry-run-korning:

```
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py \
    --dry-run --out-md /Users/max/StartKlart/output/korningar/529b/plan.md
```

Plan:

```
| nr | id                                   | varumarke | modell              | status     | fore                                                                                     | efter                                                                                                                                                                                                                                                             |
|----|--------------------------------------|-----------|---------------------|------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | 5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI       | NVI 3000            | verifierad | {"yttermatt_form": null, "yttermatt_bredd_m": null, "yttermatt_djup_m": null, "kalla_falt.yttermatt_bredd_m": null} | {"yttermatt_form": "rund", "yttermatt_bredd_m": 0.224, "yttermatt_djup_m": 0.224, "kalla_falt.yttermatt_bredd_m": "RISEFR 120-0264 s.2 avsn. 3: \"...\", Claude session 529b / Max 2026-11-14"} |
| 2  | 539c9621-f2f1-4fa0-87b1-55e6e6ac654c | NVI       | NVI 2000 T450 Combi | kandidat   | {"yttermatt_form": null, "yttermatt_bredd_m": null, "yttermatt_djup_m": null, "kalla_falt.yttermatt_bredd_m": null} | {"yttermatt_form": "rund", "yttermatt_bredd_m": 0.265, "yttermatt_djup_m": 0.265, "kalla_falt.yttermatt_bredd_m": "RISEFR 120-0232 s.2 avsn. 3: \"...\", Claude session 529b / Max 2026-11-14"} |

fore.json  -> /Users/max/StartKlart/output/korningar/529b/fore.json
efter.json -> /Users/max/StartKlart/output/korningar/529b/efter.json

SUMMA rader = 2
dry-run klar. anvand --apply --bekrafta 2 (kraver godkannandefilen i output/ko/529b/)
```

Apply-forsok:

```
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --apply --bekrafta 2
PreToolUse:Bash hook error: [python3 /Users/max/StartKlart/scripts/hooks/sparra_kommando.py]:
SPARR: produktionskommando som inte star ordagrant i prompten:
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --apply --bekrafta 2
```

Enligt CLAUDE.md regel 'Nekas ett verktyg eller sparras en atgard av
en hook: ga aldrig runt det via bash eller python, STOPP for den
delen': STOPP for `--apply`. Dry-run-artefakten ligger kvar i
`output/korningar/529b/` sa Max kan kora det sjalv med den exakta
commandoraden i prompten.

Scriptet har aven `--aterstall` som laser `fore.json` och skriver
tillbaka exakta specs vid behov.

## ADU — dokument

Status: OK. Nyckelord: STATUS.

Ny `## Session 529 (2026-11-14) — Skorstensbredd ur data, justerbar,
Justera-rubriker` overst i `STATUS.md`. Aldsta session (`524`)
flyttad till `docs/status_arkiv.md`. Rad `Senast uppdaterad:
2026-11-14 (session 529)` uppdaterad.

```
   19973 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

STATUS.md < 20 000 B (OK). CLAUDE.md < 30 000 B (OK).

```
pytest tests/test_docs_storlek.py
5 passed in 0.12s
```

## ADV — avslut

Status: OK. Nyckelord: granska.

Commits + push (main):

```
ae20323 docs: uppdatera CLAUDE.md och STATUS.md
c35c31c 529: skorstensbredd ur yttermatt, justerbar i fasadsteget, Justera-rubriker
18c094a docs: uppdatera CLAUDE.md och STATUS.md
```

```
   18c094a..ae20323  main -> main
```

Spegla docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/529b.md
```

`granska.py` korde `--session 529b --bas
18c094a45423d0475078fd96c7a77d0862636d63`.

```
granska
```

## Forslag

- Max bor kora `bash scripts/k.sh python3
  /Users/max/StartKlart/scripts/yttermatt_529.py --apply --bekrafta 2`
  manuellt i ett eget fonster for att skriva yttermatt_bredd_m till
  Neon pa NVI 3000 och NVI 2000 T450 Combi. Godkannandefilen finns
  redan i `output/ko/529b/`. Scriptet har aven `--aterstall` som
  rollback.
- NVI 2000 T450 Combi har status `kandidat` och visas inte i UI.
  yttermatt_bredd_m skrivs anda sa att fasadritningen far ratt matt
  om modellen i framtiden promoveras till `verifierad`.
- `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` kan i framtiden flyttas till
  `data/regler/skorsten_genomforing.json` (sessionsupplysningar
  i 527-kartlaggningen) sa att regel-id kan styra bade kontur och
  NVI-berakning fran samma fakta.
- Bada endpointerna kan i framtiden ocksa returnera
  `yttermatt_bredd_m_used` i meta sa UI kan visa exakta anvanda
  vardet i forhandsvisningen.

## HEAD

```
HEAD lokalt:  ae203237348d1ef8884deb821e1d418c70f05e8c
origin/main:  ae203237348d1ef8884deb821e1d418c70f05e8c
VPS:          ej kontrollerad (ingen deploy; pilot ligger kvar pa a9bf157)
```
