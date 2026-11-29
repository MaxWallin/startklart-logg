# Kvalitetspass 444 — andringar per kategori

En rad per andring. Nyckelord: kallkontroll.

## spar-drift
- sammanfattning: produktion uppdaterad 12d20b3 → 8aaf848 (deploy 428 → 446)
- beslut: lagt till 2026-11-07 deploy 446
- oppna fragor: markerat CLAUDE.md < 12 000 byte + skills klart (440)
- sessioner: lagt till 438/440 och 446
- lardomar: lagt till 2026-11-07 bevakaren tar bara numeriska mappar
- Senast granskad tillagd

## spar-produkt
- sammanfattning: produktion uppdaterad 428/12d20b3 → 446/8aaf848 (deploy 2026-11-07)
- sessioner: lagt till 436, 443, 445, 446
- filer: `static/eldstad.js` → `static/js/eldstad.js`, `static/rivning.js` → `static/js/rivning.js`
- Senast granskad tillagd

## spar-fakta
- sammanfattning: lagt till 436/443/445 (rivningens lagrum), span 1-4 klara
- beslut: lagt till 2026-11-06 21:35 och 2026-11-07 om regelexperten + rivningslagtexterna
- sessioner: lagt till 436, 443
- lardom: oandrad
- Senast granskad tillagd

## spar-affar
- sammanfattning: oandrad
- sessioner: lagt till 446
- Senast granskad tillagd

## flode-eldstad
- sessioner: lagt till 446
- oppna fragor: slog ihop 'e2e_prod.py fyll fältet befintlig_skorsten_hojd_over_tak_m' och 'Rivningsvillkoren stammer inte med PBF 6:1' togs bort (klart via 436/443)
- filer: `static/eldstad.js` → `static/js/eldstad.js`
- Senast granskad tillagd

## flode-rivning
- sammanfattning: utvidgad — 436 lagrum, 443 resolver-bedomning, 445 avgiftsmeningen tillbaka
- beslut: lagt till 2026-11-07 09:30 (tri-state, 45 §, 44 §)
- oppna fragor: tagit bort 'Deploy 437 efter 436' (klart via 446) och 'Rivningsvillkoren stammer inte med PBF 6:1' (klart via 436/443); lagt till byggnadsarea-forifyllning (443 smafel)
- sessioner: lagt till 436, 443, 445, 446
- lardomar: lagt till 2026-11-07 en spec kan ta bort text av misstag
- filer: `static/rivning.js` → `static/js/rivning.js`; lagt till `startklart/actions/resolver.py`
- Senast granskad tillagd

## regel-pbl-pbf
- sammanfattning: lagt till 436/443 (lagtexten + resolvern)
- beslut: lagt till 2026-11-07 rivningens bedomning
- oppna fragor: tagit bort 'Rivningsvillkoren stammer inte' (klart via 436/443)
- sessioner: lagt till 436, 443
- lardomar: oandrad
- filer: `startklart/resolver.py` → `startklart/actions/resolver.py`
- Senast granskad tillagd

## regel-bbr-bfs
- Senast granskad tillagd (inga pastaenden rorde sig)

## regel-nvi-3000
- filer: `skorsten_genomforing.json` → `data/regler/skorsten_genomforing.json`
- Senast granskad tillagd

## regel-kontrollplan
- lardomar: lagt till 2026-11-06 Skorstensfejartekniker-raden hamnade i Kontrollmetod (424 FEL)
- sessioner: oandrade
- Senast granskad tillagd

## regel-produktregister-dop
- filer: tagit bort `startklart/produktregister.py` (finns inte); lagt till `migrations/001_produktregister.sql`, `002_dop_standard.sql`, `003_varumarke.sql`
- Senast granskad tillagd

## kommun-taby-0160
- sessioner: lagt till 446 (e2e)
- regler: `docs/ref/kommuner_byggr.md:17` → `docs/ref/kommuner_byggr.md` (radreferens inte verifierbar)
- Senast granskad tillagd
- kategorier.json: foralder spar-affar → spar-fakta

## kommun-norrtalje-0188
- regler: radreferenser tagits bort
- Senast granskad tillagd
- kategorier.json: foralder spar-affar → spar-fakta

## kommun-vallentuna-0115
- regler: radreferenser tagits bort
- Senast granskad tillagd
- kategorier.json: foralder spar-affar → spar-fakta

## kommun-osteraker-0117
- regler: radreferenser tagits bort
- Senast granskad tillagd
- kategorier.json: foralder spar-affar → spar-fakta

## kommun-danderyd-0162
- filer: `playwright_origins_bas.txt` → `config/playwright_origins_bas.txt`
- Senast granskad tillagd
- kategorier.json: foralder spar-affar → spar-fakta

## delprojekt-sneddragning
- sammanfattning: rattad fran "for befintlig skorsten" till "for ALL ny skorsten tills facit" (Max 2026-11-06 21:35), separat befintlig-beslut 13:15
- beslut: lagt till 2026-11-06 13:15 och 2026-11-06 21:35 med beslutslogg som kalla
- sessioner: lagt till 410, 411, 414, 416, 424
- lardomar: tagit bort "0,66 m fran vagg"-rad (hor inte till kategorin); lagt till 2026-11-06 testregel
- Senast granskad tillagd

## delprojekt-befintlig-skorsten
- sammanfattning: lagt till deploy 446 bekraftelse
- beslut: kallor flyttade till beslutslogg.md
- sessioner: lagt till 446; 425 omformulerat
- filer: `static/eldstad.js` → `static/js/eldstad.js`
- Senast granskad tillagd

## delprojekt-fasadritning
- filer: `data/byggr/<kod>.json` och `startklart/data/byggr/*.json` → `startklart/data/byggr/` (utan wildcard)
- Senast granskad tillagd

## delprojekt-planritning
- filer: `static/eldstad.js` → `static/js/eldstad.js`
- Senast granskad tillagd

## delprojekt-situationsplan
- sammanfattning: uppdaterad — avstand till allman vag borttaget av 436/443
- beslut: lagt till 2026-11-07
- sessioner: lagt till 436
- filer: `startklart/lantmateriet.py` → `startklart/api/lantmateriet.py`, `static/eldstad.js` → `static/js/eldstad.js`
- Senast granskad tillagd

## delprojekt-kundflode-bankid
- sammanfattning: lagt till deploy 446
- sessioner: lagt till 428, 446
- filer: `static/eldstad.js` → `static/js/eldstad.js`, `static/rivning.js` → `static/js/rivning.js`
- Senast granskad tillagd

## delprojekt-pilot
- sessioner: lagt till 446
- Senast granskad tillagd

## delprojekt-pilotkod
- filer: `e2e_prod.py`, `pw_prod.py` → `scripts/e2e_prod.py`, `scripts/pw_prod.py`
- Senast granskad tillagd

## delprojekt-regelgaranti
- sammanfattning: utvidgad — 21:35 gäller ALL ny skorsten, `data/regler/_sparrar/undantag.json` fullt sokvag
- beslut: lagt till 2026-11-06 21:35 (sparr 3 alt 2 för ALL ny skorsten)
- sessioner: lagt till 443
- Senast granskad tillagd

## delprojekt-ko-och-natt
- sammanfattning: lagt till 2026-11-07 om numeriska mappar
- lardomar: lagt till 2026-11-07 bevakaren tar bara numeriska mappar
- Senast granskad tillagd

## delprojekt-deploy-och-hosting
- sammanfattning: produktion 12d20b3 → 8aaf848, deploy 428 → 446; forklarat att docker-compose ligger pa VPS
- beslut: lagt till 2026-11-07 deploy 446
- oppna fragor: 'Deploy 437 efter 436' klart (via 446)
- sessioner: lagt till 446 med detaljer
- filer: `migrate.py` → `scripts/migrate.py`; `docker-compose.yml` och `startklart/config.py` fast med full sokvag (`/opt/startklart/...` resp `startklart/config/__init__.py`)
- Senast granskad tillagd

## delprojekt-oberoende-av-macen
- sessioner: oandrade
- Senast granskad tillagd

## delprojekt-testmiljo
- sammanfattning: lagt till 2026-11-07 Chrome-preflight foll efter sviten vid 446
- sessioner: lagt till 446
- filer: `e2e_prod.py` → `scripts/e2e_prod.py`
- Senast granskad tillagd

## delprojekt-startklart-os
- sammanfattning: utvidgad med session 444 kvalitetspass
- sessioner: lagt till 444
- lardomar: lagt till 2026-11-07 om stickprovet
- filer: `kategorier.json` → `docs/os/kategorier.json`; `<id>.md` → placeholder; lagt till `tests/test_os_kvalitet_444.py`
- Senast granskad tillagd

## delprojekt-fas2-ombud
- filer: `startklart/config.py` → `startklart/config/__init__.py`
- Senast granskad tillagd

## kategorier.json
- byggd_av: 'session 442' → 'session 442, kvalitetspass 444'
- foralder for kommunerna (taby, norrtalje, vallentuna, osteraker, danderyd): spar-affar → spar-fakta (kommunkrav ar Fakta)
