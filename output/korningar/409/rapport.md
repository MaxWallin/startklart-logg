# AVSLUTSRAPPORT — Session 409

## LP — baslinje

```
$ git switch main
Already on 'main'
$ git pull --ff-only
Already up to date.
$ git rev-parse HEAD
7353fdfd92d467227be22f7accfd5bd3ab283d50
$ git rev-parse origin/main
7353fdfd92d467227be22f7accfd5bd3ab283d50
```

BASLINJE. Status: OK.

## LQ — mätning av alla ritningar (före)

`output/e2e_409/mat_skala.py` använder `pymupdf.get_drawings`. Före rättning för Lahall 12,4×8,7:

```
{
  "fasadritning": {
    "sidformat": "A4",
    "papper_w_mm": 297.0,
    "axes_langsida_mm": 124.0,
    "axes_gavel_mm": 87.0,
    "forvantad_langsida_mm_1_100": 124.0,
    "forvantad_gavel_mm_1_100": 87.0,
    "marklinjer_mm": {
      "201": [37.4, 116.6, 79.3],
      "340": [34.2, 119.8, 85.6],
      "380": [37.4, 116.6, 79.3]
    }
  }
}
```

Långsida-vägg ritas 79,3 mm (väntat 124,0 för 1:100). Bekräftar specifikationens 79,3 / 48,2 mm-prognos.

Grep i tests/ efter `set_xlim`, `axes`, `langsida_mm`, `gavel_mm`, `mm`:

```
tests/test_fasadritning_y4.py:57: assert meta['langsida_mm'] == 120.0     (korrekt 1:100 for 12 m)
tests/test_fasadritning_y4.py:58: assert meta['gavel_mm'] == 80.0         (korrekt 1:100 for 8 m)
tests/test_fasadritning_y4.py:59: assert meta['sidformat'] == 'A4'        (pappersval, ej skala)
tests/test_fasadritning_y4.py:96-97: A4 landscape mediabox                (pappersval, ej skala)
tests/test_fasadritning_y4.py:110: sidformat == 'A3' for 30x12            (pappersval, ej skala)
tests/test_fasadritning_z5.py:49: nocklinje_mm_langsida == 46.4           (nock*10 = korrekt 1:100)
tests/test_fasad_forhandsvisning.py:72-73: jamfor meta med sig sjalv      (ej en lasning)
tests/test_fasadritning_ab134.py:28-29,34: planskiss_langsida_mm ~62      (planskissen 1:200)
```

Inga tester läser den felaktiga skalan (axes-bredd, xlim, koordinater i mm som bygger på hoptryckningen). Fortsätter med LR.

skala. Status: OK.

## LR — rättning

`startklart/generators/fasadritning.py`:

- `_rita_vy_langsida`: `ax.set_xlim(0, langd)` i stället för `(-3.5, langd + 3.5)`.
- `_rita_vy_gavel`: `ax.set_xlim(0, bredd)` i stället för `(-3.5, bredd + 3.5)`.
- `_valj_papper`: ny konstant `_MARG_OVERHEAD_MM = 90.0`. Försöker först med marginal; annars fall-tillbaka utan marginal (bevarar att 30×12 landar på A3).
- `rita_fasadritning`: ny placering `_MARG_L=20.0`, `_MARG_R=35.0`, `_MARG_GAP=42.0`; beräknar `x1_mm`/`gap_mm` utifrån `free_mm` (full marginal om `free_mm >= desired`, proportionell annars).
- `_rita_matt_vy`: NVI-text flyttad från `x_tb + 1.0` till `x_tb + 0.3` så den får plats på A4 utan att klippas.

Efter rättning:

```
$ python3 output/e2e_409/mat_skala.py  (sammandrag)
sidformat: A3
axes_langsida_mm: 124.0
marklinjer_mm: { "447": [76.0, 200.0, 124.0], ... }   # 12.4 m vagg = 124.0 mm (exakt 1:100)

$ python3 -c "..." pappersval
12x8:   A4   120.0  80.0   (test_y3a bevarad)
30x12:  A3   300.0  120.0  (test_y4e bevarad)
12.4x8: A4   124.0  80.0   (test_ab134 bevarad)
```

1:100. Status: OK.

## LS — tester

Ny `tests/test_skala_ritningar_409.py` (10 tester): PyMuPDF-mätning att vägg-topplinje i mm = langd*10 / bredd*10 (±0,3) för sadeltak (12,4×8,7 och 15×10), pulpettak (12×8), valmat (15×10), platt (15×10); vagg 27,5 mm + nock 49,2 mm för Lahall; skalstock 5 rutor 10×2,5 mm, totalbredd 50 mm; ingen text utanför papperet; vy-rubriker + titelruta överlappar inte; Lahall landar på A3 med `langsida_mm=124.0`, `gavel_mm=87.0`.

Lokal server startad. Pytest:

```
$ python3 -m pytest tests/test_skala_ritningar_409.py -q
10 passed, 5 warnings in 5.09s

$ python3 -m pytest [21 fasad-testfiler + test_skala_ritningar_409.py] -q --tb=line
184 passed, 6 warnings in 167.12s (0:02:47)

$ python3 -m pytest tests/test_frontend_kontrakt.py tests/test_docs_storlek.py -q
14 passed in 2.40s
```

0 failed, 0 skipped.

Fallet kommando under utvecklingen: första körningen av tests/test_skala_ritningar_409.py föll med 2 fel (test_sadeltak_12_4_x_8_7_1_100 letade efter max i stället för 124-träff; test_skalstock_5_m_50_mm letade i horisontella linjer men skalstocken ritas som rektanglar). Tester omskrivna så båda passerar. Alla 10 passerar i slutet.

Docker-granskning: `docs/` och `data/regler/` — enligt `.dockerignore` är inget av dem exkluderade; Dockerfile kopierar hela repot med `COPY . /app`. Inget behöver ändras.

overlapp. Status: OK.

## LT — bilder och avslut

Fyra PNG:er 150 dpi ur fasadritningens riktiga PDF via `rita_fasadritning` för Lahall 12,4×8,7 m:

```
$ ls -la output/e2e_409/*.png
80378   fasadritning_fore.png
81269   fasadritning_mitt.png
81269   fasadritning_nara_nock.png
81228   fasadritning_nara_takfot.png
```

Alla A3, `langsida_mm=124`, `gavel_mm=87`. Beskrivning av `fasadritning_mitt.png`:

- Två fasadvyer: `Fasad mot söder (långsida) (A)` t.v. och `Fasad mot öster (gavel) (B)` t.h.
- Långsidan är en rektangel med vägg 27,5 mm (= 2,75 m), ridge-linje högst upp vid 49,2 mm (= Nock 4,92 m), horisontell husbredd 124,0 mm (= 12,4 m). Skorsten mitt på taket med text 'Skorsten', toppen vid 5,92 m.
- Gaveln är triangulär (sadeltak) med bas 87,0 mm (= 8,7 m), topp vid Nock 4,92 m och vägg 27,5 mm. Streckad takbelsginingslinje från skorstenens ena sida ut till höger.
- Till höger om varje vy: mått 'Vägg 2,75 m', 'Nock 4,92 m' + 'Skorstenens topp 5,92 m' + 'Skorsten över nock 1,00 m'. Gaveln har dessutom 'Skorsten över takbeläggning 1,00 m' + NVI-text i grå liten text: 'Krav enligt NVI 3000 (fall 1): minst 1,00 m över taktäckningen, minst 0,4 m över nock'.
- NVI-texten ligger väldigt nära 'Skorsten över takbeläggning'-texten (3 mm gap, båda roterade 90°) — OK men tight. Ingen textklippning utanför papperet.
- Nederst: planskiss 1:200 (centrerad), norrpil + liten svart ruta för skorsten, A/B-markering för vy-riktningar, 'Planskiss 1:200'-etikett.
- Nere t.v.: skalstocken 0–5 m (5 rutor á 10 mm = totalt 50 mm, 'Skala 1:100 (0–5 m)').
- Nere t.h.: titelruta med 'Fasadritning', 'Täby kommun', 'Lahäll 12:9', 'Skala 1:100 (A3)', datum, text om StartKlart.

`fasadritning_fore.png` visar den gamla hoptryckningen — långsidans vägg är ca 79 mm bred mot den 124 mm bred efter rättning (jmf mot samma 50 mm skalstock = synbart hoptryckt).

Mätning i after-bilderna: husets bredd på långsidan (124 mm) är 2,48× skalstocken (50 mm). 124/50 × 5 m = 12,4 m, rätt.

STATUS.md session 409 överst, session 406 flyttad till `docs/status_arkiv.md`. STATUS.md 18 686 B (< 20 000 B).

```
$ git log -1 --format='%H %s'
27ec624c548a8037c36c8c9696933a8855cf3ee3 docs: uppdatera CLAUDE.md och STATUS.md

$ git push origin main
   7353fdf..27ec624  main -> main

$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh stop
(server stoppad)

$ lsof -nP -iTCP:8000
port 8000 fri
```

granska. Status: OK.

## Förslag

1. Infora en liten skalakontroll i existerande fasadtester (t.ex. `test_fasadritning_y4.py`) som sanity-checkar att vagg-linjen i PDF:en = `langd*10 ± 0,3`. Det hade fangat sessions 131–136:s skalbug innan den natt produktion. Nytta: forhindrar att samma bug smyger in igen. Risk: tester blir langsammare pa grund av PyMuPDF-renderingen.
2. Mata planritning_inomhus-skalan ocksa — matningsscriptet visade att storsta horisontella linjen i planritningen for 12,4 m hus ar 40,6 mm (ej 124). Kan vara en Matplotlib-aspect-equal-effekt men vart att folja upp. Nytta: upptacker potentiell dold skalbug. Risk: ingen.
3. Lagga till en avslutshook som kontrollerar att STATUS.md bytes-storleken inte vaxer ofodad under sessionen (just nu 18 686 / 20 000). Nytta: tidig varning innan test_docs_storlek faller. Risk: minimal.

## HEAD

- Lokalt: `27ec624c548a8037c36c8c9696933a8855cf3ee3`
- origin/main: `27ec624c548a8037c36c8c9696933a8855cf3ee3`
- VPS: ej kontrollerad
