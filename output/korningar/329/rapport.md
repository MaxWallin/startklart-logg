# AVSLUTSRAPPORT — Session 329

Spec: `output/spec/329c_iphone_steg3_flamma_abc.md` (6088 bytes).

## BG — ändring

Nyckelord: BASLINJE. Status: OK.

Spec-storlek + baslinje:
```
    6088 /Users/max/StartKlart/output/spec/329c_iphone_steg3_flamma_abc.md
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
992645a87dc7f0b11498b1208ff16c125e0dae1a
992645a87dc7f0b11498b1208ff16c125e0dae1a
BASLINJE OK
```

Krav `output/ko/326/KLAR`:
```
-rw-r--r--  1 max  staff  149 Oct 30 12:39 output/ko/326/KLAR
```

Ändringar (bara `static/js/eldstad.js` + `static/css/main.css` + ett nytt test):

1. **Flamma i stället för 'E'** (`static/js/eldstad.js`): ny konstant `_ELD_FLAMMA_SVG` med exakt de två path-strängarna som `tests/test_eldstad_flamma_274.py` kontrollerar (`M12 22c-3.9 0-7-2.9-7-6.8...` + `M12 22c-1.7 0-3-1.3-3-3...`). Ny `_eldOverlayAddFlamma(cx, cy)` sätter `aria-label='Eldstad'`, `role='img'` och `innerHTML = _ELD_FLAMMA_SVG`. `_eldRitaEldstad` byter `_eldOverlayAdd('eld-eldbl', ..., 'E')` -> `_eldOverlayAddFlamma(p[0], p[1])`. `static/css/main.css`: `.eld-eldbl svg { width: 16px; height: 16px; stroke: #fff; fill: none; }` (18 px på iPhone 390). Höjden >= 18 px på iPhone bibehålls (`test_eldstadsymbol_hojd_minst_18_px_pa_iphone_390` passerar).

2. **A/B/C som text i de skuggade områdena utan vita rutor**: `.eld-zbl` i CSS har `background: transparent; border: none; text-shadow: 0 0 2px #fff, 0 0 3px #fff, 1px 1px 0 #fff, -1px -1px 0 #fff, 1px -1px 0 #fff, -1px 1px 0 #fff; paint-order: stroke fill;` (mörk fet text + ljus textkontur). Ny `_eldZonLabelPos(ox, oy, vx, vy, halv)` räknar `depth` från (ox, oy) längs v till polygonkanten (steg 0,05 m, max 1,0 m) och väljer `tpos = max(0.9, 36 / eldScale - halv)` m så bokstavens centrum ligger minst ca 32 px från eldstadens centrum i canvaskoord — säker gräns på iPhone 390 där canvas skalas ned ~0,67x. När zonens djup är mindre än `tpos` sticker bokstaven ut utanför byggnadspolygonen (bort från eldstaden) hellre än att överlappa. Textfärg = zonens accent (`color` i CSS = `currentColor`).

3. **Decimalkomma i steg 3-texter** (`static/js/eldstad.js`): `info.dist.toFixed(2).replace('.', ',')` i `eld-cv-hint`-raden (`Avstånd till vägg: X,YY m`). Byggnadsmåtten i canvasens dim-linjer: `eldBW.toFixed(1).replace('.', ',')` och `eldBH.toFixed(1).replace('.', ',')` -> t.ex. `12,0 m` + `9,0 m`. Övriga `toFixed`-rader i filen (fasadförhandsvisning-tid på raden 1811, mejl-bilagemängd 2347, raknare 1711/2985/3010) ligger utanför steg 3-kundtexter och lämnas.

4. **Valda svar på alla frågor samtidigt**: ny CSS-regel `#eld-zoner-fragor .zq-row button[aria-pressed='true'] { border-color: var(--blue); background: var(--blue-light); color: var(--blue); }` (samma stil som valt takform-kort). Ja/Nej/Vet ej-knapparna håller `aria-pressed='true'` när `eldZonerRender` bygger om panelen (`row.innerHTML` sätter `aria-pressed` från `eldZonerSvar[k]`). CSS-regeln ger varje frågas val en synlig markering oberoende av fokus.

Nytt test `tests/test_iphone_steg3_329.py` (5 Playwright, viewport 390x844, kräver localhost:8000):
- `test_eldbl_har_svg_och_inte_e`: `.eld-eldbl` innehåller en `<svg>`, textContent är tomt, `aria-label` = `Eldstad`.
- `test_zbl_transparent_bakgrund_ingen_ram`: `getComputedStyle(.eld-zbl).backgroundColor` = `rgba(0,0,0,0)`/`transparent` och border = `0px`/`none` för alla tre.
- `test_zbl_ingen_overlapp_och_inom_polygon`: för fyra placeringar (`(6,4.5)` mitt i 12x9 m; `(6,0.3)` nära nedre vägg; `(0.6,0.6)` i hörnet; `(0.5,7.0)` i 10x14 m-liten skala) kontrolleras att inga `.eld-zbl` överlappar varandra eller `.eld-eldbl` (AABB + 1 px marginal), och att alla ligger inom canvasens rect.
- `test_hint_anvander_decimalkomma`: dispatcha `MouseEvent('click', ...)` på canvasen vid (6, 4.5) -> `eld-cv-hint.textContent` innehåller `,` men inte `.`.
- `test_valda_svar_syns_pa_alla_tre_fragor`: klicka Ja på A, Nej på B, Nej på C och flytta fokus till body -> alla tre valda knappar har `aria-pressed='true'` och annan `backgroundColor` än ovalda i samma rad.

Hela berörda tester (`test_iphone_steg3_329` + `test_rattning_320` + `test_placering_zoner_ui_319` + `test_dolj_vaggruta_324` + `test_frontend_kontrakt` + `test_eldstad_flamma_274` + `test_docs_storlek`) mot lokal server:
```
40 passed, 5 warnings in 260.66s (0:04:20)
```
0 failed, 0 skipped. Första körningen gav 2 failed (initial placering gav bokstavs-overlapp på iPhone-skala, och hint-testet dispatchade pointerdown i stället för click); båda rättades (`_eldZonLabelPos` pixelbaserad, `MouseEvent('click', ...)`) och testerna gjordes om till grönt. Noterad fallen körning:
```
- 2026-10-30T12:07:39Z  exit=1
  cmd: python3 -m pytest tests/test_iphone_steg3_329.py tests/test_rattning_320.py tests/test_placering_zoner_ui_319.py tests/test_dolj_vaggruta_324.py tests/test_frontend_kontrakt.py tests/test_eldstad_flamma_274.py tests/test_docs_storlek.py -q -rs
```

Övriga fallna kommandon i loggen (för granska-krav):
- `2026-10-30T12:01:45Z exit=2` — `python3 scripts/baslinje.py <sha>` (fel flagga; rätt är `--head <sha>`).
- `2026-10-30T12:20:45Z exit=1` — `python3 scripts/e2e_329.py` (Playwright `goto` timeout `networkidle` — bytt till `load`).
- `2026-10-30T12:21:38Z exit=1` — `python3 scripts/e2e_329.py` (timeout `domcontentloaded`).
- `2026-10-30T12:22:37Z exit=1` — `python3 scripts/e2e_329.py` (`#pilot-grid` inte synlig — selektorn fanns inte i kundflödet).
- `2026-10-30T12:23:14Z exit=1` — `python3 scripts/e2e_329.py` (`wait_for_function startEldstad` timeout; löstes med `wait_until='load'`).
- `2026-10-30T12:27:36Z exit=1` — `lsof -nP -iTCP:8000 -sTCP:LISTEN` (porten var fri -> exit 1 är rätt beteende).

Skärmbilder i `output/e2e_329/` (fyra fall, iPhone 390x844):
```
-rw-r--r-- 1 max staff 43944 Oct 30 13:24 mitt_rum_12x9.png
-rw-r--r-- 1 max staff 43435 Oct 30 13:24 nara_vagg_12x9.png
-rw-r--r-- 1 max staff 42189 Oct 30 13:24 horn_12x9.png
-rw-r--r-- 1 max staff 43423 Oct 30 13:24 liten_skala_10x14.png
```
Visuell kontroll (Read): flamman syns tydligt som vit flamma på den orange rutan i alla fyra fall; A/B/C står som ren text i de skuggade områdena utan vita rutor; läsbara och fria från eldstaden; byggnadens dim-linjer visar `12,0 m` / `9,0 m` / `10,0 m` / `14,0 m` (komma). `horn_12x9` visar bara B eftersom bak- och höger-zonerna ligger inom 1 m från ytterväggen och blir "kända" (ingen bokstav). `liten_skala_10x14` visar A utanför byggnadspolygonen (stick ut åt vänster) eftersom djupet mot väggen är ca 0,2 m — korrekt enligt spec.

## BH — avslut

Nyckelord: granska. Status: OK.

STATUS.md 329 överst (ren svenska med å/ä/ö), `Senast uppdaterad: 2026-10-30 (session 329)`, session 324 flyttad till `docs/status_arkiv.md` (överst):
```
   19649 /Users/max/StartKlart/STATUS.md
```
`test_docs_storlek`:
```
5 passed in 0.10s
```

Commit och push:
```
[main 31d6999] fix(session329): flamma och fria A/B/C i steg 3
 6 files changed, 361 insertions(+), 21 deletions(-)
 create mode 100644 scripts/e2e_329.py
 create mode 100644 tests/test_iphone_steg3_329.py
To https://github.com/MaxWallin/StartKlart.git
   992645a..31d6999  main -> main
```

`spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri:
```
stoppad
exit=1
```
(lsof på port 8000 returnerar exit=1 när ingen lyssnar — porten är fri.)

`granska.py --session 329 --bas 992645a`:
```
SKREV /Users/max/StartKlart/output/granskning/329.md
```

Rapport också skriven till `output/korningar/329/rapport.md`. VPS: ej kontrollerad.

HEAD lokalt: `31d69997a4f67277cda4f655d6bb3c187406027a`
origin/main: `31d69997a4f67277cda4f655d6bb3c187406027a`

## Förslag

1. Flytta `_ELD_FLAMMA_SVG` till en delad modul som både `static/js/ui.js` (Eldstad-kortet) och `static/js/eldstad.js` (overlayn) importerar — i dag står de två path-strängarna på två ställen och ett test (`test_eldstad_flamma_274`) binder det ena. En gemensam källa minskar risken att en framtida ikon-ändring glider isär.
2. `test_iphone_steg3_329::test_zbl_ingen_overlapp_och_inom_polygon` byter mellan fyra `_satt_canvas`-anrop i samma Playwright-session; en liten `beforeEach`/fixture per fall skulle isolera felmeddelandena (idag är det svårt att se vilket fall som föll). Low-impact förbättring när filen ändras nästa gång.
3. `scripts/e2e_329.py` använder `wait_until='load'` + hårdkodat selektorsvep efter en lång serie av misslyckade försök med `networkidle`/`domcontentloaded`/`wait_for_function`. En gemensam hjälparfunktion i `scripts/` (`starta_iphone_sida(pw) -> page`) skulle hindra att nästa skript upprepar samma misstag.
