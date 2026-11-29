# Session 395 — Kartlaggningsresultat (ingen kodandring)

Fore-bilder: `output/kartlaggning_395/fore_startsida_1440.png`, `fore_startsida_390.png`, `fore_rokkanal_1440.png`, `fore_rokkanal_390.png`, `fore_rumsval_1440.png`, `fore_rumsval_bada_1440.png`, `fore_rumsval_390.png`.

HEAD vid kartlaggning: `95cd173f5c2d822866502123c5d17df8670f2b5c`.

## Punkt 1 — 'Bygga nytt' bort fran startsidan

Startsidan byggs i `static/js/ui.js` av `buildCats()`. Den filtrerar bort `riva` idag; `bygga_nytt` behover laggas till i filtret sa kortet aldrig skapas som 'Kommer snart'.

| Fil | Rad | Typ | Vad som maste andras |
|-----|-----|-----|----------------------|
| `static/js/ui.js` | 177 | (a) data | `CATS[0]` (id `bygga_nytt`, label 'Bygga nytt') behalls i listan (den anvands fortfarande internt via `WIZARDS.kompl`/`kompl_b` fran `showActions`) MEN... |
| `static/js/ui.js` | 253 | (a) filter | `CATS.filter(function(cat) { return cat.id !== 'riva'; })` — utoka med `&& cat.id !== 'bygga_nytt'` sa startsidan inte visar kortet. |

Downstream: ingen testfil har strangen `Bygga nytt` eller `bygga_nytt` (`grep -rn "Bygga nytt\\|bygga_nytt" tests/ scripts/e2e_prod.py` ger tom). Backend-data kvar (ex. `startklart/data/byggr/0160.json:128`) men ror inte startsidan. Konsekvensen: kundflodet pa startsidan tappar en ruta i 'KOMMER SNART'.

## Punkt 2 — 'Ny invandig rokkanal' = 'Kommer snart' (ej valbar)

| Fil | Rad | Typ | Vad som maste andras |
|-----|-----|-----|----------------------|
| `static/index.html` | 677-680 | (a) UI | `label.check-row` for 'Ny invandig rokkanal' andras till `label.check-row check-row-soon`. `input[value=invandig]` far `disabled` (och ta bort `onchange`). Lagg till `<span class='cat-soon'>Kommer snart</span>` under texten — identisk struktur som 'Ny utanpaliggande skorsten' (680-688). |
| `static/index.html` | 673-676 | (a) UI | 'Befintlig skorsten' har redan `checked` — fortsatter vara enda valbara, redan forvald (OK, ingen andring). |
| `static/js/eldstad.js` | 357-407 | (c) beror inte | `eldUpdateRokkanal()` laser `input[name=rokkanal]:checked`. Nar invandig inte langre kan valjas aktivt faller val alltid pa `befintlig` → fasadritning, konstruktionshandling och stegmatare visar `befintlig`-beteende, vilket matchar nuvarande default. Logik for `invandig`/`utanpaliggande` behalls intakt (de anvands vid skarpa handlingar i framtiden). |
| `static/js/eldstad.js` | 1817, 1843, 1858, 2247, 2419-2473, 1981, 2023 | (c) beror inte | `rokkanal_typ` plockas fortfarande ur `:checked` — vardet `befintlig` alltid. |
| `startklart/routes/eldstad.py` | 302, 448, 661, 728, 797, 859, 921, 968, 1122-1123, 1255, 1336, 1377 | (c) beror inte | Backend tar emot `rokkanal_typ`-form-falt; nar klienten alltid skickar `befintlig` sker ingen regelforandring i handlingsgeneratorerna. Ingen migration. |
| `startklart/rules/fasad.py` | 11, 45-81 | (c) beror inte | `_ROKKANAL_TYPER = ('befintlig', 'invandig', 'utanpaliggande')` behalls, inga per-rokkanal-regler andras. |
| `startklart/rules/kommunkrav.py` | 440, 450, 469, 478, 519, 540, 598, 619, 685, 686, 708 | (c) beror inte | Alla `fasad_rokkanal_typer`-listor och mappningar fortsatter innehalla `'invandig'`. |
| `startklart/mejl/upload.py` | 102-317 | (c) beror inte | `_handling_niva(rokkanal_typ)` fortsatter stodja alla tre vardena. |
| `tests/test_frontend_klick.py` | 96 | (a) UI-klick | `page.check('input[name="rokkanal"][value="invandig"]')` kommer falla eftersom Playwright `check()` vagrar pa disabled input. Byt till `befintlig` (default) eller ta bort raden; rakna om `actions` (rad 97). |
| `tests/test_frontend_eldstad_behavior.py` | 79-83, 262-492 | (a) UI-klick | `_click_rokkanal(page, 'invandig')` satter `r.checked = true` i JS och kallar `eldUpdateRokkanal()` direkt — fungerar aven for disabled radio. Testerna som verifierar fasad/KH-logik for `invandig` bor behallas; logiken finns kvar aven om den inte kan triggas av anvandare. Inget behov andras om vi tillater JS-overridden (vilket vi redan gor). |
| `tests/test_stegmatare_rokkanal.py` | 75-79 | (c) beror inte | `_valj_rokkanal` satter `.checked = true` via JS — fungerar aven for disabled. Testen prover alla tre varden; inga av dem beror. |
| `tests/test_fasad_steg2.py`, `tests/test_fasad_forhandsvisning.py`, `tests/test_takform_mobil.py` | (div) | (c) beror inte | Satter `rokkanal` via JS, inte UI-klick; disabled stor inte. |
| `scripts/e2e_prod.py` | 211, 563-564 | (b) ska granskas | Default `--rokkanal invandig`. For att det skarpa flodet via webb-UI inte ska valja en Kommer-snart-ruta: andra defaulten till `befintlig`. (`scripts/e2e_prod.py` ska enligt CLAUDE.md inte ersattas av nya skript, men kan uppdateras.) |

Konsekvensforslag: forval `befintlig` kvarstar som checked. 'Kommer snart'-visning fungerar identiskt med den utanpaliggande raden (gra farg, badge). Inga konstruktions- eller fasadhandlingar paverkas eftersom klientens `rokkanal_typ` alltid blir `befintlig`. Backend-koden (routes, rules, generators) ror vi inte — latent stod finns kvar for `invandig`/`utanpaliggande` tills de slappas val.

## Punkt 3 — 'Sovrum' forst pa overvaningen

Listan `#eld-rum-ov-seg` i `static/index.html` har knappordningen Vardagsrum → Kok → Sovrum → Hall → Annat. Default-aktiv knapp och `<input id='eld-rum-ov'>` har varde `'Vardagsrum'`. Default-aterstallningen i `eldRumOvToggle()` (`static/js/eldstad.js:241-242`) valjer ocksa 'Vardagsrum'.

| Fil | Rad | Typ | Vad som maste andras |
|-----|-----|-----|----------------------|
| `static/index.html` | 965-969 | (a) UI | Byt ordning sa Sovrum blir forsta knapp. `<button data-value='Sovrum' aria-pressed='true' class='seg-btn active'>` som forsta; Vardagsrum/Kok/(Hall)/Annat efter. Ta aven bort `class='seg-btn active' aria-pressed='true'` fran Vardagsrum. |
| `static/index.html` | 972 | (a) UI | `<input type='hidden' id='eld-rum-ov' value='Vardagsrum'>` → `value='Sovrum'`. |
| `static/js/eldstad.js` | 241 | (a) default-val | `var def = document.querySelector('#eld-rum-ov-seg .seg-btn[data-value="Vardagsrum"]');` → `data-value="Sovrum"`. Rad 242: `eldRumOvValj('Vardagsrum', def)` → `'Sovrum'`. |
| `tests/test_planritning_rum_ui_316.py` | 180, 197 | (b) kontroll | Satter `eld-rum-ov` till `'Sovrum'` och verifierar `rum_overvaning == 'Sovrum'`. Fortsatter funka (defaulten ar nu Sovrum). |
| `tests/test_planritning_rum_316.py` | 91, 102 | (c) beror inte | Anropar generator direkt med `rum_overvaning='Sovrum'`. |

Ingen PDF-text eller handlingsgenerator villkorar pa rumsnamnet — det passerar bara in i planritningens etikett (`startklart/generators/planritning_inomhus.py:697-702`).

## Punkt 4 — 'Hall' bort ur bada rumslistorna (nedervaning + overvaning)

Bada listorna har idag fem knappar (Vardagsrum, Kok, Sovrum, Hall, Annat). Pa dator 1440 ryms fyra per rad och Annat wrappar; pa iPhone 390 ryms tre per rad (CSS `.ruta-grid { grid-template-columns: repeat(auto-fit, minmax(110px, 1fr)) }`, `static/css/main.css:377`). Efter Hall-borttag ar fyra alternativ kvar — far rymmas pa EN rad bade pa dator och iPhone.

For att garantera en rad pa iPhone 390 behovs klass-trixet som redan anvands av `#eld-antal-van` (`static/index.html:513`): `<div class='ruta-grid ruta-grid-rad' style='--rad-kolumner:4'>`. `.ruta-grid-rad` definieras i `static/css/main.css:367-368` och sidosatter auto-fit till exakt 4 kolumner.

Bottenvaning efter andring: Vardagsrum, Kok, Sovrum, Annat (4 st — ryms).
Overvaning efter andring: Sovrum (default/aktiv), Vardagsrum, Kok, Annat (4 st — ryms).

| Fil | Rad | Typ | Vad som maste andras |
|-----|-----|-----|----------------------|
| `static/index.html` | 952 | (a) UI | `<div class='ruta-grid' id='eld-rum-seg'>` → lagg till `ruta-grid-rad` och `style='--rad-kolumner:4'`. |
| `static/index.html` | 956 | (a) UI | Ta bort raden med `data-value='Hall'`. Kvar: Vardagsrum (aktiv, default), Kok, Sovrum, Annat. |
| `static/index.html` | 964 | (a) UI | `<div class='ruta-grid' id='eld-rum-ov-seg'>` → lagg till `ruta-grid-rad` och `style='--rad-kolumner:4'`. |
| `static/index.html` | 968 | (a) UI | Ta bort raden med `data-value='Hall'`. Kvar efter punkt 3: Sovrum (aktiv, default), Vardagsrum, Kok, Annat. |
| PDF-generatorer | — | (c) beror inte | `grep -rn "'Hall'\\|\"Hall\"" startklart/generators/ tests/ scripts/` — inga traffar pa rumsnamnet 'Hall' i genererad text. 'hall' forekommer bara som substring i andra ord (ex. kundguide-kommentar om DoP), inte som rumsval. |
| Testfiler | — | (c) beror inte | `grep -rn "'Hall'\\|\"Hall\"" tests/` ger inga traffar. |

Resultat for 4-alternativ-kravet: INGET ovrigt val maste tas bort — exakt 4 kvar pa bada listorna efter Hall-borttag.

## Forslag pa byggsession (session 396)

En byggsession, hogst 5 beteckningar:

- **KA** — `static/js/ui.js`: `buildCats()` filter utokas med `cat.id !== 'bygga_nytt'`. Fre-bild + screenshot efter + test att `#cat-grid` inte innehaller texten 'Bygga nytt'.
- **KB** — `static/index.html` rokkanal: raden `invandig` disablas och far 'Kommer snart'-utseende (kopiera strukturen fran `utanpaliggande`-raden). Screenshot fore/efter.
- **KC** — `static/index.html` + `static/js/eldstad.js:241-242`: overvaningens rumslista far Sovrum som forsta aktiva knapp; hidden input `eld-rum-ov` default `'Sovrum'`; `eldRumOvToggle()` aterstaller till Sovrum.
- **KD** — `static/index.html`: Hall-knappen tas bort ur `#eld-rum-seg` och `#eld-rum-ov-seg`; bada listorna far klassen `ruta-grid-rad` och `style='--rad-kolumner:4'`. Screenshot bade dator 1440 och iPhone 390 for att bekrafta 1-rads-layout.
- **KE** — Testjusteringar: `tests/test_frontend_klick.py:95-97` byt `invandig` till `befintlig` (eller ta bort raden och minska `actions`); `scripts/e2e_prod.py:211,563-564` andra default `--rokkanal` fran `invandig` till `befintlig`. Ny Playwright-test i `tests/test_frontend_sektioner.py` eller nytt filnamn (tex `tests/test_395_rumslistor.py`) som verifierar rummens ordning, antal (4) och forvalda knapp per lista + att 'Bygga nytt' inte visas pa startsidan + att `invandig` ar `disabled`.

Tillatna testandringar: tests/test_frontend_klick.py, scripts/e2e_prod.py
