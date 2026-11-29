# AVSLUTSRAPPORT — Session 366 (Kartläggning: pilar, steg 3 på dator, planritningens rester)

Rapportrad: FW, FX.

## FW — kartläggning

Fem punkter kartlagda via grep + läsning + Playwright-mätning mot lokal server (KUNDFLODE=1) + Python-beräkning för samma 365-placering. Nyckelord: KARTLAGGNING.

Baslinje:
```
Already on 'main'
Already up to date.
6f8be85a5e02e0ed554f43584f1a877a9c3457e2
6f8be85a5e02e0ed554f43584f1a877a9c3457e2
BASLINJE anvander HEAD 6f8be85a5e02e0ed554f43584f1a877a9c3457e2
BASLINJE OK
```

**Punkt 1 — pil till innervägg (när framför/bakom/vänster/höger är vald):**
`eldTvaNarmastaVaggar` / `_tva_narmasta_m` iterar bara segment i `eldInnerCoords`/inre polygonen — innerväggens läge finns aldrig i mät-ringen. `_eldRitaInnervaggarUrSvar` (static/js/eldstad.js:1645-1686) + `_rita_innervagg` (startklart/generators/planritning_inomhus.py:257-284) ritar innerväggsstrecket oberoende av pilen. **Rotorsak:** pilen känner inte till innerväggens position.

Berörda funktioner:
```
static/js/eldstad.js:1472 eldTvaNarmastaVaggar
static/js/eldstad.js:1442 _eldRektTillSegment
static/js/eldstad.js:1427 _eldHornpunkter
static/js/eldstad.js:1532 _eldRitaPilarTvaNarmasta
static/js/eldstad.js:1500 _eldRitaPilVagg
static/js/eldstad.js:1645 _eldRitaInnervaggarUrSvar
startklart/rules/placering_zoner.py:160 tva_narmasta_m
startklart/generators/planritning_inomhus.py:432 _tva_narmasta_m-anrop
startklart/generators/planritning_inomhus.py:454-459 _rita_innervagg-anrop
```

**Punkt 2 — pil = rad:**
Observerat 365 steg3_dra_iphone: av4=`{bakom:0.055, vanster:0.285}`, pilar=`['0,0 m','0,0 m']`, rad=`bakom 5 cm; vänster 28 cm`. Observerat pres_steg3: pil `0,6 m`, rad `bakom 66 cm`.

Beräkning för hörn-snäppad placering i Lahall (output/kartlaggning_366/berakning_punkt2.py):
```
cx,cy=(1.000, 12.500) rg-auto=180.0
tre_avstand (sidomitt): bak=0.450 vanster=0.600 hoger=11.900
tva_narmasta (horn):    bak=0.450 vanster=0.600 (lika i rakt läge)
pil=0,4 m / 0,6 m     kand-cm=45 / 60
pil_text_m(0.665) = 0,6 m
round(0.665*100) = 66
round(0.055*100) = 6
round(0.285*100) = 28
```

**Rotorsak:** två olika mätmetoder + två olika avrundningar.
- Pil använder hörn + floor nedåt till dm (`_eldPilText`, `pil_text_m`).
- Rad använder sidomitt + round till cm (`_eldByggKandText`).

**Punkt 3 — steg 3 på dator:**

Mätning mot lokal server (output/kartlaggning_366/steg3_*_info.txt):
```
dator 1440 dsf 2 : cv_native 560x400 cv_rect 560x400  ov_rect 630x400 wrap_rect 632x402  flam.left=39.6%  mobil=false
dator 1280 dsf 1 : cv_native 560x400 cv_rect 560x400  ov_rect 630x400 wrap_rect 632x402  flam.left=39.6%  mobil=false
iPhone 390       : cv_native 560x400 cv_rect 390x278  ov_rect 390x278 wrap_rect 390x280  flam.left=39.6%  mobil=true
```

**Rotorsak:** `#eld-canvas { width: 100% }` finns bara i `@media (max-width: 767.98px)` (static/css/main.css:399). På dator renderas canvas native 560 px, `.floorplan-wrap` sträcker sig till kolumnens bredd (632 px), overlay (`position:absolute; width:100%`) fyller hela wrap. `_eldOverlayAdd` sätter `left: canvasX/cv.width*100 + '%'` — % tolkas av overlayn som % av overlayns bredd (= wrap, 630 px), inte canvasens visade pixlar (560 px) → ~27 px offset för flam/A i canvas-koord. Avser INTE devicePixelRatio (fel oberoende av dsf 1 eller 2) eller SVG viewBox (canvas har ingen).

**Punkt 4 — planritningens PDF rester:**

Alla tre felen ligger i `startklart/generators/planritning_inomhus.py`.
- `_rumslabel_pos` (332-376): kräver bara `inner.contains(Point)` — ingen minimimarginal till yttervägg → rumsnamn över yttervägg vid notch.
- `_rita_innervagg` (257-284): klipper 1,5 m-linjen mot inre polygonen med `LineString.intersection`; vid hörnnära placering är hela segmentet utanför → `seg.is_empty` + silent return.
- `_rita_pil_vagg` (224-254): `off = max(0.18, L * 0.08)` → label landar på eldstaden vid korta pilar.

**Punkt 5 — natt-grenar 2026-10-27..29:**
```
natt/2026-10-27 → 5183a388c89a24e47022c2827fcc342cb0306b91  origin: samma  merged in main: ja
natt/2026-10-28 → b19a2107ff9252738379521e48119315414f6b37  origin: samma  merged in main: ja
natt/2026-10-29 → d21df4d4ffca02da39c558132fd7358f1017aa1d  origin: samma  merged in main: ja

git log --oneline main..natt/2026-10-27  → (tomt)
git log --oneline main..natt/2026-10-28  → (tomt)
git log --oneline main..natt/2026-10-29  → (tomt)
```

Alla finns både lokalt och på origin med samma SHA, helt i main.

**Resultat:** `output/spec/366_kartlaggning_resultat.md` (22 918 B) med tabell per punkt (fil | rad | typ a/b/c | vad), orsak och fem byggsessionsförslag: 367 Pil=rad (måste först); 368 Pil till innervägg (beroende av 367); 369 Steg 3 dator CSS (parallellt); 370 Planritningens PDF (beroende av 367); 371 Radera natt-grenar.

Nyckelord: KARTLAGGNING.

Status: OK.

## FX — avslut

STATUS.md 366 överst, session 363 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-03 (session 366)`. STATUS.md 18 920 B (< 20 000 B). Nyckelord: granska.

test_docs_storlek:
```
.....                                                                    [100%]
5 passed in 0.10s
```

Commit + push:
```
[main 21db387] docs(session366): kartlaggning pilar och steg 3
 2 files changed, 16 insertions(+), 8 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   6f8be85..21db387  main -> main
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

server.sh status:
```
stoppad
```

gallra_lokalt.py --radera:
```
Antal: 0
Raderade: 0
```

granska.py --session 366 --bas 6f8be85a5e02e0ed554f43584f1a877a9c3457e2:
```
SKREV /Users/max/StartKlart/output/granskning/366.md
```

Fallna kommandon ur `output/granskning/366.md`:
- 2026-11-03T07:16:41Z (exit=141, `git log --oneline natt/2026-10-27..main` — SIGPIPE pga `| head -3`, utdata gick igenom, grenen är helt i main)
- 2026-11-03T07:23:37Z (exit=2, `grep -l -E ... tests/` utan `-r` — läsförsök, syntaxfel, korrigerat med Grep-verktyget direkt efteråt)
- 2026-11-03T07:26:19Z + 07:26:22Z (exit=1, `python3 output/kartlaggning_366/berakning_punkt2.py` — modulsökväg saknades utan `PYTHONPATH`; tredje körningen med `env PYTHONPATH=/Users/max/StartKlart` gick igenom)
- 2026-11-03T07:32:18Z (exit=1, `git add STATUS.md docs/status_arkiv.md output/spec/366_kartlaggning_resultat.md` — `output/` är gitignored som förväntat; kommandot kördes om utan output-filen och lyckades)
- 2026-11-03T07:32:35Z (exit=1, `lsof -ti :8000` — ingen output när porten är ledig, exit 1 är förväntat)

VPS: ej kontrollerad.

Status: OK.

## HEAD lokalt och origin/main

- HEAD lokalt: `21db3877ca1164c8dbf72f5596c84510a2e25ff3`
- origin/main: `21db3877ca1164c8dbf72f5596c84510a2e25ff3`
- VPS: ej kontrollerad.

## Förslag

1. Sessionerna 367-370 (byggsessioner) som föreslås i resultatfilen har en strikt ordning: 367 (pil=rad) måste komma först för att andras tester ska stå på en gemensam mätmetod. Lägg specifikationerna i kön i den ordningen med 367 → 368 → 370 (369 helt oberoende, kan köras parallellt). Nytta: minimerar risken för test-churn; risk: ingen om ordningen hålls.
2. `_eldOverlayAdd` + `_eldOverlayAddFlamma` kan rättas i JS *utan* CSS-ändring genom att läsa `cv.getBoundingClientRect()` + `ov.getBoundingClientRect()` och sätta `left` i pixlar i stället för procent av overlayn. Nytta: en-radare som fungerar oberoende av `.floorplan-wrap`-bredd; risk: måste räkna om vid resize/zoom, lite mer boilerplate.
3. `pil_text_m` + `_eldPilText` använder `floor(d*10+1e-9)/10` som gör att 0,66 m visas som 0,6 m. Specen 366 skriver att 0,66 ska bli 0,7 — det kräver att både JS- och Python-funktionen byter till `round(d*10)/10`. Fånga övergången i test_steg3_355.py:272 (`test_avrunding_nedat_till_decimeter`) + test_planritning_pilar_355.py:67 (`test_pil_text_avrundar_nedat`) så båda uppdateras samtidigt. Nytta: enda plats där avrundningen fryses; risk: ingen om bada byts.
