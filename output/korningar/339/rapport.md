# AVSLUTSRAPPORT session 339 — Uven 3 och inre linjen

## CH — utredning Uven 3

Baslinje: `git switch main` + `git pull --ff-only` → `Already up to date.` HEAD = origin/main = `78abbf6`. `baslinje.py` → `BASLINJE OK`. `output/ko/338/KLAR` finns.

```
BASLINJE anvander HEAD 78abbf6b929aa08aae8f5f38ec55eeb1c9f603bd
BASLINJE OK
```

Projektets fastighetssok (samma som route `/fastighet/search`): `startklart/routes/fastighet.py:44` kallar `startklart/api/lantmateriet.py:123 LMClient.find_fastighet_by_beteckning(fi_path, trakt, block, enhet)` som jamfor `trakt` (ascii/upper) + `_block_norm(block)` + `_norm_int_str(enhet)` mot kolumnerna i `registerenhetsomradesyta` i Lantmateriets GPKG.

I 0188-registret (data/fi_0188/fastighetsindelning_kn0188.gpkg) har trakt UVEN 4 rader, alla med `block=''`:

```
Totalt rader 66172
Trakt UVEN rader 4
'UVEN' |block= '' |enhet= '1'
'UVEN' |block= '' |enhet= '3'
'UVEN' |block= '' |enhet= '4'
'UVEN' |block= '' |enhet= '2'
```

Tre sok:

```
(a) block=3, enhet="" -> 404 (ej hittad)
(b) block="", enhet=3 -> OK trakt= 'UVEN' block= '' enhet= '3'
(c) som kunden skriver (block=3, enhet=tom) -> 404 (ej hittad)
```

UI-faltens namn (static/index.html:447-462): `Kommun`, `Trakt`, `Block` (`eld-block`, placeholder `t.ex. 1`), `Enhet` (`eld-enhet`, placeholder `t.ex. 1`). Steg 1 har ingen fritexttolkning av en beteckning utan kolon — anvandaren splittrar sjalv Trakt/Block/Enhet och skickar direkt till `/fastighet/search`. Samma falt och samma route for KUNDFLODE=1 (kundflode) och montorsflode.

Ratt tolkning: `Norrtalje Uven 3` ar trakt UVEN med `block=''` och `enhet=3` — samma monster som Danderyd `MENJA :6`. Kunden ser i dag faltet `Block` fore `Enhet` och skriver `3` i Block (det ar den intuitiva ordningen `Trakt Block:Enhet`), vilket ger 404 nar block ar tomt i registret.

Rattning (en ren felhantering, ingen falttext andras): `startklart/routes/fastighet.py:search_fastighet` har en fallback — om forsta forsoket blir 404 och `block` ar ifyllt men `enhet` ar tomt, gors ett andra forsok med `block=''` och `enhet=block`. Da hittas Uven 3 och Menja 6 aven nar siffran skrivs i Block.

Nytt test `tests/test_fastighet_utan_block_339.py` (5 tester): Uven 3 hittas med enhet=3 och med block=3-fallbacken; MENJA :6 hittas med block=6-fallbacken; `block=1 enhet=2` oforandrat; ingen match → 404.

```
.....                                                                    [100%]
5 passed, 1 warning in 1.99s
```

Forslag utover rattningen (ej infort): byta ordningen i steg 1 till `Trakt / Enhet / Block` eller slopa Block helt tills registret kraver det. **Max beslutar.**

Nyckelord: BASLINJE. Status: OK.

## CI — inre linjen

Reproduktion: `scripts/visualisera_inre_339.py` hamtar byggnaden for Uven 3 (storsta on-property-byggnaden ur `data/byggnad_0188/*.gpkg`), en byggnad fran `data/byggnad_0117/*.gpkg` och en L-form. Playwright-chrome (headless) kor `_eldPolygonInat(coords, 0.3)` fran `static/js/eldstad.js` direkt via `page.evaluate`; servern beraknar `inre_poly(poly)` fran `startklart/rules/placering_zoner.py` (`buffer(-0.3, join_style=2, mitre_limit=5.0)`). Matplotlib ritar bada i samma bild.

```
UVEN3 js pts 9 shapely pts 9
0117 js pts 15 shapely pts 15
Lform js pts 7 shapely pts 7
```

Bilderna lastes med Read:
- `output/e2e_339/uven3_inre_fore.png`: svart yttervagg, rod JS-linje gar utanfor ytterväggen vid utbyggnadens tva ovre horn och lagger sig delvis ovanpa den gronskiftande shapely-linjen; shapely-linjen ar prydligt 0,3 m parallell innanfor varje vagg i utbyggnaden.
- `output/e2e_339/lform_inre_fore.png`: tydligast — JS-linjen kollapsar vid den konkava spetsen och lagger sig diagonalt genom polygonen (ocksa en diagonalt stickande rod linje som gar genom hornet 0,0 — 10,10), medan shapely-linjen foljer L-vinkeln rakt och ligger innanfor varje vagg.
- `output/e2e_339/0117_inre_fore.png`: rod och gron linje foljer varandra pa raka langkanter men avviker vid flera korta knäck och mindre insprang; vid flera horn kryper JS-linjen ut mot ytterväggen.
- Efter-bilderna (`uven3_inre_efter.png`, `lform_inre_efter.png`, `0117_inre_efter.png`): bla inre linje (serverns `inner_coords_sweref`) ar parallell med alla vaggar inklusive utbyggnader och konkava horn.
- `output/e2e_339/uven3_steg3.png` (iPhone 390x844): steg 3 for Uven 3 med eldstaden placerad i utbyggnaden visar `Område A: yttervägg 5 cm — Mätt på ritningen` och den streckade inre konturen foljer vaggen i utbyggnadsdelen.

Rattning:
- `startklart/routes/fastighet.py` beraknar `inre_poly(bp)` per on-property-byggnad och lagger `inner_coords_sweref` i svaret.
- `static/js/eldstad.js:eldInitCanvas` satter `eldInnerCoords` fran `bldg.inner_coords_sweref` (minus minx/miny) nar faltet finns, annars faller tillbaka pa `_eldPolygonInat` (ingen beteendeforandring for aldre data).

Nya tester:
- `tests/test_inre_linje_server_339.py` (4 tester, pytest):
```
....                                                                     [100%]
4 passed, 1 warning in 1.99s
```
- `tests/test_inre_linje_ui_339.py` (3 Playwright-tester):
```
...                                                                      [100%]
3 passed in 39.09s
```

Beroerda tester (339-nya + 319 placering_zoner + 319 UI + avstand_yttervagg + steg3_nara_yttervagg + 316 planritning_rum + 316 planritning_rum_ui + 332 ingen_fraga + 332 ingen_fraga_ui + 331 mobilzoom + 329 iphone_steg3 + frontend_kontrakt + docs_storlek):

```
........................................................................ [ 75%]
........................                                                 [100%]
96 passed, 1 warning in 520.87s (0:08:40)
```

Mal 0 failed, 0 skipped — uppnatt.

`Område A: yttervägg X cm` i steg 3 anvander samma inner_coords (fran serverns `inre_poly`) som `kortaste_avstand_m` i `startklart/rules/avstand_yttervagg.py:kortaste_avstand_m` — darfor stammer UI-matt och planritningens matt inom ±1 cm (`test_avstand_ui_lika_som_server_inom_1cm` i UI-sviten verifierar det).

Nyckelord: inner_coords. Status: OK.

## CJ — avslut

STATUS.md 339 overst med rubrik `## Session 339 (2026-10-30) — Uven 3 och inre linjen` och `Senast uppdaterad: 2026-10-30 (session 339)`. Session 336 flyttad till `docs/status_arkiv.md` (overst). `test_docs_storlek` passerar:

```
.....                                                                    [100%]
5 passed in 0.11s
```

Commits:

```
[main e048eb1] fix(session339): Uven 3 fallback och inre linjen fran server
[main 1c9d002] docs: uppdatera CLAUDE.md och STATUS.md
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   78abbf6..1c9d002  main -> main
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri:

```
stoppad
```

`granska.py --session 339 --bas 78abbf6`:

```
SKREV /Users/max/StartKlart/output/granskning/339.md
```

Fallna kommandon enligt `output/granskning/339.md`:
```
2026-10-30T19:08:21Z
2026-10-30T19:08:36Z
2026-10-30T19:08:52Z
2026-10-30T19:13:44Z
2026-10-30T19:14:50Z
```
Orsaker: fil-ej-funnen (static/eldstad.html finns inte, byggkatalog data/lantmateriet/0188/fi/ finns inte, utred-skriptet saknade PYTHONPATH, Playwright-navigeringen prov `domcontentloaded` och sedan `commit` → timeout eftersom `/` tar lang tid; loste med `wait_until='load'` + `timeout=60000`). Rattade i fosljande anrop.

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Forslag

1. Byt faltordning i steg 1 till `Trakt / Enhet / Block` (eller slopa Block tills det kravs) — gor det mindre troligt att kunden skriver siffran i fel falt. **Nytta:** farre 404 vid beteckningar utan block. **Risk:** inlart UI-monster for montorsflodet.
2. Fasa ut `_eldPolygonInat` i `static/js/eldstad.js` nar aldre API-svar inte langre forekommer; funktionen behalls i dag bara som reserv. **Nytta:** mindre fel-prone kod. **Risk:** inget om serverfaltet alltid levereras.
3. Lagg `inner_coords_sweref` ocksa for rivningsflodet (`rivning_karta`) sa ogiltiga eller gropiga byggnader far korrekt inre polygon dar ocksa. **Nytta:** rorelser bakat/framat ger samma matt. **Risk:** ingen fas som automatiskt plockar faltet idag.

HEAD lokalt: `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
origin/main:  `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
VPS: ej kontrollerad.
