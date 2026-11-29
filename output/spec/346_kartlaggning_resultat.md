# Session 346 — Kartlaggning: ett nummerfalt i stallet for Block + Enhet i steg 1

HEAD vid start: `e0cd68c7716b61b4e33ffa17c1ba0b65b13b241f` (origin/main).

Spec: `output/spec/346_kartlagg_ett_nummerfalt.md`.

Byggsessionen (347) gor de fyra formularens `#*-block` och `#*-enhet` till
`type=hidden`. Ett nytt synligt falt (t.ex. `#eld-nummer`) tolkas av JS och
fyller de dolda faltena innan sok. Serverns API, `fd.append('block'|'enhet',...)`
och fallback oforandrade. Tabellen nedan listar alla rader som rorer de attio
ID:na i `static/`, `tests/`, `scripts/` och `startklart/`, och vilken typ de har:

- **a** — fyller faltet via Playwright `fill/type/press/locator().fill` (bryts
  nar inputen blir `hidden`, Playwright kastar fel pa dolda element).
- **b** — laser eller kontrollerar synlighet, DOM-ordning, bounding-rect eller
  HTML-attribut som bara galler synliga inputs (bryts).
- **c** — satter `.value` direkt via `page.evaluate`, laser varde i browser, eller
  skickar `block`/`enhet` direkt till API:t utan att ga via inputen (bryts inte,
  dolda inputs kan fortfarande fa varde satt och lasas).

Produktionskod i `static/js/` (ingen andring, listas som referens for 347):

| fil | rad | funktion | vad som maste andras |
|---|---|---|---|
| static/js/eldstad.js | 285-286 | `eldSok` fetch `/fastighet/search` | las fran de dolda faltena som JS redan har fyllt fran `eld-nummer` |
| static/js/eldstad.js | 304-305 | fastighet-summary text `TR bl:en` | las fran de dolda faltena |
| static/js/eldstad.js | 945-946 | `fd.append('block'/'enhet', ...)` eldstad-generate | las fran de dolda faltena |
| static/js/eldstad.js | 1453-1454 | `fd.append('block'/'enhet', ...)` | las fran de dolda faltena |
| static/js/eldstad.js | 1863-1864 | URL-encode fastighetsbeteckning | las fran de dolda faltena |
| static/js/eldstad.js | 2023-2024 | `fd.append('block'/'enhet', ...)` fallback (339) | oforandrad, dolda falt |
| static/js/rivning.js | 36-37 | `rvSearch` fetch `/fastighet/search` | las fran de dolda faltena |
| static/js/rivning.js | 201-202 | `doGenerate` POST `/api/generate/*` | las fran de dolda faltena |
| static/js/map.js | 195-196 | ortofoto-querysträng | las fran de dolda faltena |
| static/js/attefall.js | 27-28 | sok | las fran de dolda faltena |
| static/js/attefall.js | 62-63 | generate | las fran de dolda faltena |
| static/js/solceller.js | 376-377 | sok | las fran de dolda faltena |
| static/js/solceller.js | 431-432 | generate | las fran de dolda faltena |

HTML-labels (byts bort / blir till 'Nummer' i 347):

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/index.html | 103 | b | `<label>Enhet</label>` for rv tas bort, erstatts av ett `Nummer`-falt |
| static/index.html | 104 | b | `<input id='rv-enhet' ... inputmode='numeric' oninput='filtreraHeltal(this)'>` blir `type='hidden'` |
| static/index.html | 107 | b | `<label>Block</label>` tas bort for rv |
| static/index.html | 108 | b | `<input id='rv-block' ... inputmode='numeric' oninput='filtreraHeltal(this)'>` blir `type='hidden'` |
| static/index.html | 311 | b | `<label>Enhet</label>` tas bort for kb |
| static/index.html | 312 | b | `<input id='kb-enhet' ...>` blir `type='hidden'` |
| static/index.html | 315 | b | `<label>Block</label>` tas bort for kb |
| static/index.html | 316 | b | `<input id='kb-block' ...>` blir `type='hidden'` |
| static/index.html | 456 | b | `<label>Enhet</label>` tas bort for eld |
| static/index.html | 457 | b | `<input id='eld-enhet' ... _eldFiltreraHeltal>` blir `type='hidden'` |
| static/index.html | 460 | b | `<label>Block</label>` tas bort for eld |
| static/index.html | 461 | b | `<input id='eld-block' ... _eldFiltreraHeltal>` blir `type='hidden'` |
| static/index.html | 1162 | b | `<label>Enhet</label>` tas bort for sol |
| static/index.html | 1163 | b | `<input id='sol-enhet' ...>` blir `type='hidden'` |
| static/index.html | 1166 | b | `<label>Block</label>` tas bort for sol |
| static/index.html | 1167 | b | `<input id='sol-block' ...>` blir `type='hidden'` |

Testfiler:

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| tests/test_block_enhet_heltal_185.py | 98-99 | c | `document.getElementById("eld-block"/"eld-enhet")` i init-JS — oforandrad, dolda falt |
| tests/test_block_enhet_heltal_185.py | 103 | a | `p.type('#eld-block', 'ab1c2')` bryts — hidden input tar inte `type` i Playwright |
| tests/test_block_enhet_heltal_185.py | 104 | a | `p.type('#eld-enhet', '9:x')` bryts |
| tests/test_block_enhet_heltal_185.py | 105-106 | c | las `.value` via evaluate (fungerar pa hidden), kvarstar som verifiering att JS fyllde ratt |
| tests/test_block_enhet_heltal_185.py | 110,112 | b | `getAttribute("inputmode")` forvantas vara `'numeric'` — pa hidden input finns inte `inputmode` → bryts |
| tests/test_byggval_272.py | 135-136 | c | satter `.value` via evaluate — fungerar pa hidden; ingen andring kravs |
| tests/test_fasad_forhandsvisning.py | 223-224 | c | satter `.value` via evaluate — fungerar pa hidden; ingen andring kravs |
| tests/test_frontend_eldstad_behavior.py | 567 | a | `p2.fill('#eld-block', '1')` bryts |
| tests/test_frontend_eldstad_behavior.py | 568 | a | `p2.fill('#eld-enhet', '14')` bryts |
| tests/test_frontend_klick.py | 53 | a | `page.fill('#eld-block', '12')` bryts |
| tests/test_frontend_klick.py | 55 | a | `page.fill('#eld-enhet', '9')` bryts |
| tests/test_karta_byggnader_255.py | 196-197 | c | satter `.value` via evaluate — fungerar pa hidden; ingen andring kravs |
| tests/test_rivning_heltal_snurra_227.py | 63-66 | b | HTML-regex kraver `id='rv-block' inputmode='numeric' oninput='filtreraHeltal...'` pa inputen — hidden input har inte `inputmode`/`oninput` → bryts |
| tests/test_rivning_heltal_snurra_227.py | 119 | c | `@_SKIP` — satter `.value` via evaluate; ingen andring kravs |
| tests/test_rivning_karta_236.py | 163-164 | c | satter `.value` via evaluate — ingen andring kravs |
| tests/test_rivning_karta_238.py | 210-211 | c | satter `.value` via evaluate — ingen andring kravs |
| tests/test_rivning_karttext_260.py | 115-116 | c | satter `.value` via evaluate — ingen andring kravs |
| tests/test_faltordning_341.py | 48-54 | b | DOM-ordning `enhet < block` i HTML — hidden-inputs tas bort fran synlig layout; den synliga ordningen galler nu `Nummer`, inte Enhet/Block |
| tests/test_faltordning_341.py | 57-63 | b | DOM-ordning `trakt < enhet < block` — se ovan |
| tests/test_faltordning_341.py | 90-106 | b | `getBoundingClientRect()` pa `-enhet`/`-block` — hidden inputs har `rect` 0,0,0,0 → testets x-jamforelse bryts |
| tests/test_faltordning_341.py | 109-128 | b | Mobil version av samma — bryts pa samma satt |
| tests/test_faltordning_341.py | 131-151 | c | POST till `/fastighet/search` direkt med `block/enhet` — oberoende av UI, ingen andring kravs |

Server-API med texten 'Block och enhet' (ingen andring, listas som referens):

| fil | rad | notering |
|---|---|---|
| startklart/routes/fastighet.py | 49 | `raise HTTPException(422, 'Block och enhet ska vara heltal.')` — serverfel, kundens Nummer-falt gor att klienten splittar innan den skickar |
| startklart/routes/eldstad.py | 266 | samma text |

Scripts (`scripts/`):

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| scripts/e2e_prod.py | 219 | a | `page.fill('#eld-block', block or '')` → fyll `#eld-nummer` med `block + ':' + enhet` (eller `enhet` om block saknas) |
| scripts/e2e_prod.py | 220 | a | `page.fill('#eld-enhet', enhet)` → samma, tas bort |
| scripts/e2e_124_upload.py | 56-57 | a | fyller via `page.fill` — ersatt med Nummer |
| scripts/e2e_154.py | 41-42 | a | samma |
| scripts/e2e_140.py | 181-182 | a | samma |
| scripts/e2e_174.py | 203-204 | a | samma |
| scripts/e2e_prod_96.py | 38-39 | a | samma |
| scripts/e2e_135.py | 183-184 | a | samma |
| scripts/e2e_164.py | 29-30 | a | samma |
| scripts/e2e_164.py | 194-195 | a | samma |
| scripts/e2e_150.py | 47-48 | a | samma |
| scripts/skarmbilder_rivning_223.py | 29-30 | a | samma, `#rv-block`/`#rv-enhet` |
| scripts/e2e_316.py | 54-55 | a | samma |
| scripts/e2e_151.py | 42-43 | a | samma |
| scripts/e2e_145.py | 41-42 | a | samma |
| scripts/skarmbilder_263.py | 30-31 | a | `#rv-block/#rv-enhet` |
| scripts/skarmbilder_263.py | 76-77 | a | `#eld-block/#eld-enhet` |
| scripts/e2e_95.py | 80-81 | a | samma |
| scripts/e2e_93d.py | 65-66 | a | samma |
| scripts/e2e_100_webb.py | 56-57 | a | `page.locator('#eld-...').fill(...)` bryts |
| scripts/e2e_98b_webb.py | 72-73 | a | samma |
| scripts/e2e_93e.py | 83-84 | a | samma |
| scripts/e2e_101_webb.py | 76-77 | a | samma |
| scripts/e2e_prod_99.py | 42-43 | a | samma |
| scripts/bild_272.py | 104-105 | c | satter `.value` via evaluate — ingen andring kravs |
| scripts/e2e_93f.py | 80-81 | a | fill |
| scripts/e2e_97.py | 83-84 | a | fill |
| scripts/e2e_93b.py | 31-32 | a | fill |
| scripts/e2e_prod_103.py | 53-54 | a | fill |
| scripts/snapshot_161.py | 38-39 | a | fill |
| scripts/e2e_138.py | 176-177 | a | fill |
| scripts/steg3_nock_184.py | 30-31 | a | fill |
| scripts/skarmbilder_eldstad_224.py | 31-32 | a | fill |
| scripts/e2e_93g.py | 80-81 | a | fill |
| scripts/e2e_prod_94.py | 38-39 | a | fill |
| scripts/e2e_rivning_229.py | 37-38 | a | fill |
| scripts/e2e_166.py | 39-40 | a | fill |
| scripts/e2e_172.py | 71-72 | a | fill |
| scripts/skarmbilder_rivning_224.py | 30-31 | a | fill |
| scripts/e2e_147.py | 36-37 | a | fill |
| scripts/tid_184.py | 24-25 | a | fill |
| scripts/e2e_98_webb.py | 71-72 | a | locator().fill() |
| scripts/skarmbilder_rivning_250.py | 46-47 | a | fill |
| scripts/e2e_201.py | 24-25 | a | fill |
| scripts/e2e_205.py | 61-62 | a | fill |
| scripts/e2e_205.py | 275-276 | c | diagnostisk las via evaluate — ingen andring kravs |
| scripts/e2e_136.py | 200-201 | a | fill |

Noteringar:
- `scripts/e2e_prod.py` ar den enda skarpa korningen; dess `block or ''`-rad
  (219) splittar vid `':'` eller `' '` i ett nytt Nummer-falt, dvs
  `page.fill('#eld-nummer', (block + ':' + enhet) if block else enhet)`.
- Gamla engangsskript (e2e_93b..g, e2e_95..103, e2e_124..174, e2e_201, e2e_205,
  e2e_316, e2e_prod_94/96/99/103, skarmbilder_*, snapshot_161, steg3_nock_184,
  tid_184, bild_272) kors inte i sviten och behover inte uppdateras om de inte
  anropas igen; de listas har for fullstandighet.
- `tests/test_pre_commit_personnummer.py`, `tests/test_e2e_rivning_229*.py` m.fl.
  rorde inte dessa ID:n — enda testfilerna med traff ar de nio listade ovan.
- Kundguiden, mejlet och resultatsidan har inga texter som namner 'Block' eller
  'Enhet' (grep bekraftar). Enda forekomsten av ordet 'enhet' i genererade PDF
  ar strangen 'bygglovsenhet' i rivningsguidens 'fragor'-text, som inte avser
  faltet.
- Server-API-texten `'Block och enhet ska vara heltal.'` returneras bara vid
  422; i kundens vanliga flode skickar JS alltid heltal, sa texten syns
  normalt inte for anvandaren.

Tillatna testandringar: tests/test_block_enhet_heltal_185.py, tests/test_frontend_eldstad_behavior.py, tests/test_frontend_klick.py, tests/test_rivning_heltal_snurra_227.py, tests/test_faltordning_341.py
