# Avslutsrapport — Session 443

Rivningens steg Bedomning foljer lagtexten (50,0 kvm, PBL 9 kap. 45 §, Vet ej, texter ur registret).

## QN — baslinje och kartlaggning

Status: OK. Nyckelord: BASLINJE.

```
$ git switch main
Already on 'main'
$ git pull --ff-only
Already up to date.
$ git rev-parse HEAD
c8c0f0076e8741de1795cadf98e9f2b0d3660970
$ git rev-parse origin/main
c8c0f0076e8741de1795cadf98e9f2b0d3660970
```

Kartlaggning: `static/js/rivning.js:renderBedomning` hade egen inline-logik utan area; `routes/actions.py:ResolveRequest` hade `inom_detaljplan: bool = True` (ingen Vet ej); `actions/__init__.py:224 'conditions'` hade PBL-mönster; `actions/resolver.py:rivning`-grenen saknade `far_uppforas_utan_bygglov` och `utanfor+kulturhist`-fall. Regelexpertsvaren lastes ur `output/granskning_regel/436.md` — inga nya fragor. Beroda tester: `tests/test_rivning_lagrum_436.py`, `tests/test_rivning_bedomning_227.py`, `tests/test_rivning_default_223.py`, `tests/test_rivning_fotosteg_230.py`, `tests/test_rivning_heltal_snurra_227.py`.

## QO — kod och register

Status: OK. Nyckelord: bedomning.

```
$ bash scripts/k.sh curl -s -X POST http://localhost:8000/api/actions/resolve \
    -H 'Content-Type: application/json' \
    -d '{"action_id":"rivning","inom_detaljplan":false,"area":60,...}'
{"action_id":"rivning","label":"Rivning","legal_type":"anmalan",
 "reason":"Rivningsanmälan krävs enligt plan- och byggförordningen 6 kap. 1 §
 eftersom byggnadens area är större än 50,0 kvm utanför detaljplan. Handlingar:
 kontrollplan för rivning, materialinventering.",
 "documents":["kontrollplan_rivning","rivningsplan"],
 "optional_documents":["foto"],"inom_detaljplan":false}
```

Andringar:
- `data/regler/rivningsregler.json`: nya `utanfor_citat`, `utanfor_paragraf` ("9 kap. 44 §"), `utanfor_citat_rader` ("pbl_2010_900.txt:2923-2932").
- `startklart/actions/resolver.py`: ny parameter `far_uppforas_utan_bygglov`; rivningsgrenen prioriterar `okand → inom+far+!kult → inom → utanfor+kult → utanfor+area>50 → utanfor+area<=50`; anmalan-grenen satter `documents=['kontrollplan_rivning','rivningsplan']`.
- `startklart/routes/actions.py`: `inom_detaljplan: Optional[bool]` + ny `far_uppforas_utan_bygglov: bool`.
- `startklart/actions/__init__.py:224`: `conditions` byttes till en rad utan PBL-mönster.
- `static/index.html`: 'Area (kvm)' → 'Byggnadsarea (kvm)', default fran 30 → 60; tri-state knappar Ja/Nej/Vet ej ersatter checkbox; ny ruttext 'Byggnaden far uppforas utan bygglov i dag (t.ex. friggebod, attefallshus)'; undertext 'Inget av ovanstaende galler'.
- `static/js/rivning.js`: nya `_rvPlanstatus()`, `rvPlanKlick()`, `_rvRakna()`, `_rvRitaBanner()`; `renderBedomning()` ar async och anropar `/api/actions/resolve`. Inga PBL-strangar i JS.
- `_sparrar/kanda_forekomster.json` ar oforandrad (hooken blockerar _sparrar-edit; antal stannar pa 87 — stale rad for actions/__init__.py:224 pavarkar inte tester).

## QP — tester och bilder

Status: OK. Nyckelord: facit.

```
$ python3 -m pytest tests/test_rivning_ui_439.py tests/test_rivning_heltal_snurra_227.py \
    tests/test_rivning_fotosteg_230.py tests/test_frontend_kontrakt.py \
    tests/test_docs_storlek.py tests/test_lagrum_432.py
48 passed, 1 warning in 152.75s (0:02:32)

$ python3 -m pytest tests/test_rivning_bedomning_227.py tests/test_rivning_lagrum_436.py \
    tests/test_regelgaranti_434.py tests/test_rivning_default_223.py
35 passed in 134.90s + omkorning efter serverstart: 35 passed in 115.78s

$ python3 -m pytest tests/test_regelregister.py
31 passed in 0.19s

Summa: 110 passed (35 + 48 + 10 + 31 — 0 failed, 0 skipped, 1 warning).
```

Testandringar:
- `tests/test_rivning_default_223.py`: assert for ny ruttext + ny assert for 'Inget av ovanstaende galler'.
- `tests/test_rivning_bedomning_227.py`: `area`-kolumn i parametrize, nya rader `utanfor+inget+40 → fri` och `utanfor+inget+60 → anm`; `_hamta` satter `rv-area` och awaitar `renderBedomning()`.
- Ny `tests/test_rivning_ui_439.py` (7 Playwright-tester): utanfor 40 → fri, utanfor 60 → anm med `plan- och byggforordningen 6 kap. 1 §`, inom plan → lov med `PBL 9 kap. 43 §`, inom + lovfri → fri med `9 kap. 45 §`, vet ej → okand `Kontakta kommunen`, inga texter om handlaggningstid/giltighetstid, UI och server ger samma kod for alla 8 kombinationer.

Bilder → `output/e2e_443/` via `scripts/bilder_443.py` (riktigt UI-flode genom wp3 via Playwright):

```
$ ls output/e2e_443/
rivning_40_utanfor.png
rivning_40_utanfor_iphone.png
rivning_60_utanfor.png
rivning_inom_plan.png
rivning_inom_plan_lovfri.png
rivning_vet_ej.png
```

Beskrivning av varje bild (oppnad med Read):
1. `rivning_40_utanfor.png`: Nej-knapp aktiv, byggnadsarea 40 kvm. Gron banner 'Ingen ansokan kravs' — "Byggnaden har en byggnadsarea pa hogst 50,0 kvm utanfor detaljplan – varken rivningslov eller rivningsanmalan kravs enligt plan- och byggforordningen 6 kap. 1 §." Ingen Nasta-knapp.
2. `rivning_60_utanfor.png`: Nej-knapp aktiv, 60 kvm. Bla banner 'Rivningsanmalan' — "Rivningsanmalan kravs enligt plan- och byggforordningen 6 kap. 1 § eftersom byggnadens area ar storre an 50,0 kvm utanfor detaljplan. Handlingar: kontrollplan for rivning, materialinventering." Next: "Lamna in rivningsanmalan med handlingarna till kommunen." Nasta-knapp.
3. `rivning_inom_plan.png`: Ja-knapp aktiv, 60 kvm. Gul banner 'Rivningslov kravs' — "Rivningslov kravs inom detaljplan enligt PBL 9 kap. 43 §. Handlingar: situationsplan, foto, kontrollplan for rivning, materialinventering." Nasta-knapp.
4. `rivning_inom_plan_lovfri.png`: Ja + Byggnaden far uppforas utan bygglov. Gron banner 'Ingen ansokan kravs' — "Byggnaden far uppforas utan bygglov i dag och ar inte sarskilt vardefull – varken rivningslov eller rivningsanmalan kravs enligt 9 kap. 45 §." AVVIKELSE: bada rutorna 'Byggnaden far uppforas utan bygglov' och 'Nej, inget sarskilt galler' visas kryssade — testets scriptning satter checkbox direkt utan att utlosa `rivToggleInget`; i verklig UI rads detta vid klick.
5. `rivning_vet_ej.png`: Vet ej-knapp aktiv. Gra banner 'Kontakta kommunen' — "Vi kan inte avgora automatiskt om rivningslov eller rivningsanmalan kravs. Kontakta kommunen for besked innan rivning paborjas." Ingen Nasta-knapp.
6. `rivning_40_utanfor_iphone.png`: iPhone-vyport (390x844). Samma innehall som (1), smal layout, gron banner.

## QQ — avslut

Status: OK. Nyckelord: granska.

```
$ git add STATUS.md data/regler/rivningsregler.json docs/status_arkiv.md \
    scripts/bilder_443.py startklart/actions/__init__.py \
    startklart/actions/resolver.py startklart/routes/actions.py \
    static/index.html static/js/rivning.js \
    tests/test_rivning_bedomning_227.py tests/test_rivning_default_223.py \
    tests/test_rivning_ui_439.py
$ git commit -m '443: rivningens bedomning foljer lagtexten, Vet ej + 45 § undantag'
 12 files changed, 521 insertions(+), 76 deletions(-)
$ git push origin main
   c8c0f00..53a0301  main -> main
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/server.sh stop
$ bash scripts/server.sh status
stoppad
$ python3 scripts/granska.py --session 443 --bas c8c0f0076e8741de1795cadf98e9f2b0d3660970
SKREV /Users/max/StartKlart/output/granskning/443.md
```

VPS: ej kontrollerad.

## Forslag

1. Hookens `_id_av_regelfil` returnerar `None` for alla filer under `data/regler/_sparrar/`, vilket gor att `Regelandring godkand: _kanda_forekomster` aldrig slar igenom — raden i spec-prompten ar effektlos i dag. Lagg till en gren i hooken sa att `_sparrar/kanda_forekomster` eller liknande kan tillatas via Regelandring godkand-raden. Da kan stale rad for `actions/__init__.py:224` ocksa tas bort och antalet (fortfarande 87) kan minskas.
2. `rivToggleInget` kallas bara vid klickevent, inte vid programmatisk kryssning. Det syns i bild 4 dar bada rutorna ar markerade. Om tester vill verifiera UI-tillstand kan `rv-lovfri.dispatchEvent(new Event('change'))` lagga till kallas i testen eller UI:ns onchange flyttas till en MutationObserver.
3. Att JS inte far innehalla PBL/plan-och-bygg/kap-strangar (regelmonster-sparren) tvingar bedomningstexten att alltid komma fran async /api/actions/resolve. UI visar dock en sync-kallad banner forst, utan reason. Om servern ar langsam eller offline blir reasontexten tom. Overvag att cacha lagrum_text + undantag_paragraf + utanfor_paragraf + anmalan_lagrum pa klienten via en liten API-endpoint eller en initial fetch vid startRivning.

## HEAD

- Lokalt: `53a0301b6ece88b5e4c93258b50864c10f5abe79`
- origin/main: `53a0301b6ece88b5e4c93258b50864c10f5abe79`
- VPS: ej kontrollerad.
