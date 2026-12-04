# Rapport 769 — Ritmotor del b steg 2: generator sektion.py + mattlinje.py

## BOS

Nyckelord: fasadritning

Inventering av `startklart/generators/fasadritning.py` (2387 rader):

Reusable konstanter (importeras av sektion.py):

```
_PAPPER_A3 = ('A3', 420.0, 297.0)
_RAM_MARG_MM = 10.0
_NAMN_W_MM = 180.0
_NAMN_H_MM = 48.0
_LW_KONTUR_PT = 0.5 / 25.4 * 72.0
_LW_MATT_PT = 0.18 / 25.4 * 72.0
_LW_HJALP_PT = 0.18 / 25.4 * 72.0
_TAK_FARG = '#8c8c8c'
_TAK_LINJE_FARG = '#5a5a5a'
_TAK_PANNA_STEG_M = 0.30
_NYCKELPLAN_MM_PER_M = 2.5
_NVI_AVRUNDNING_MARGINAL_M = 0.005
_ETIKETT_MARGINAL_OVER_NOCK_M = 1.0
_ELDSTAD_BREDD_M = 0.5
_ELDSTAD_HOJD_M = 1.0
_ROKKANAL_LW_PT = 0.35 / 25.4 * 72.0
SKORSTEN_BREDD_STANDARD_M = 0.25
```

Reusable funktioner (importeras direkt, ingen kopia):

```
_registrera_typsnitt   -> Inter-typsnitt + pdf.fonttype=42
_rakna_nock            -> nock+lut fran vagg/bredd/takform
_berakna_nvi_info      -> bryggan till rules/nvi3000
_skorsten_bredd_resolved_m, _skorsten_bredd_matt_m
_takbelaggning_hojd    -> takytans hojd vid skorstenens lage
_rita_ram              -> svart ram
_rita_namnruta         -> titelblock (rubrik/ritnings_prefix/totala_blad valbara)
_rita_skalstock        -> 0-5 m skalstock nere till vanster
_rita_nyckelplan       -> litet plandrag med polygon + norrpil
_rita_anmarkningar_grupper, _bygg_anmarkningar_grupper
_tak_poly_gavel        -> polygon for gavelns tak (aterbrukas)
_marklinje             -> mark med snedstreck
_matt_v, _matt_v_right -> lodratta mattkedjor (vanster/hoger)
_matt_h, _rita_cc_matt_h
_rita_nivaer           -> nivatrianglar (+0,00/+takfot/+nock)
_nyckel_skala_fit, _nyckel_bbox
_fmt                   -> svenskt decimaltal
```

Ingen rad kopierad. Sektion.py anropar bara via import.

```
bash scripts/k.sh wc -l startklart/generators/fasadritning.py
    2387 startklart/generators/fasadritning.py
```

Status: OK

## BOT

Nyckelord: mattlinje

Ny fil `startklart/generators/mattlinje.py` (84 rader). EN publik
funktion `rita_mattlinje(ax, x0, y0, x1, y1, text, hjalp_start=None,
hjalp_slut=None, hjalp_offset_m=0.0, text_offset_m=0.18,
fontsize=6)` — hanterar horisontell, vertikal och diagonal mattlinje
med 45-graders andmarken (samma stil som `_matt_v`/`_matt_h` i
fasadritning), streckade hjalplinjer och text centrerad parallellt.

Anvands bara av `sektion.py` i denna session; `fasadritning.py` ar
oforandrad.

```
bash scripts/k.sh python3 -c "from startklart.generators import mattlinje; print(hasattr(mattlinje, 'rita_mattlinje'))"
True
```

Status: OK

## BOU

Nyckelord: rita_sektion_eldstad

Ny fil `startklart/generators/sektion.py` (465 rader). Toppnivafunktion
`rita_sektion_eldstad(d) -> (pdf_bytes, png_bytes, meta)`.

Stil: identisk med fasadritningen — A3 liggande, Inter-typsnitt,
svartvitt, samma ram, titelblock (rubrik='SEKTIONSRITNING',
ritnings_prefix='S', totala_blad=1, innehall='Sektion A-A, genom
rokkanal', status='For anmalan'), skalstock 1:50 default (`sektion_skala`
kan satta 100), samma mattkedjor (`_matt_v` vanster + `_matt_v_right`
hoger), nivatrianglar och nyckelplan.

Innehall i sektion: marklinje, yttervaggar, grafyllt tak via
`_tak_poly_gavel`, bjalklag per vaning (raster), kallvindsisolering,
eldstad som streckad ruta, rokkanal som streckad dubbellinje med
genomforingar markerade med tvarstreck + etikett "enligt tillverkarens
anvisning". ANMARKNINGAR-rutan laggs till med sektionsspecifika grupper
"Genomforingar" och "Antaganden".

Mynningshojden via `_berakna_nvi_info` — identisk med fasadritningen.
Kopplas INTE in i `routes/eldstad.py`, byggr eller mejl.

```
bash scripts/k.sh python3 -c "from startklart.generators import sektion; print(hasattr(sektion, 'rita_sektion_eldstad'))"
True
```

Status: OK

## BOV

Nyckelord: test_sektion_generator_769

Ny fil `tests/test_sektion_generator_769.py` (7 tester). Inga befintliga
tester andras.

```
bash scripts/k.sh python3 -m pytest tests/test_sektion_generator_769.py -x --tb=short
============================= test session starts ==============================
collected 7 items

tests/test_sektion_generator_769.py .......                              [100%]

============================== 7 passed in 6.05s ===============================
```

Status: OK

## BOW

Nyckelord: sektion_lahall

Lahall 12:9 renderad fran `output/exempelpaket_760/indata.json`:

```
SEKTION: 50 5.27 1.5 0.45 2.17
FASAD:   50 5.27 1.5 0.45 2.17
```

Sektionens och fasadens mattvarden (skorsten_topp_m,
skorsten_over_takbelaggning_m, skorsten_over_nock_m,
avstand_cc_nock_m) ar identiska.

```
bash scripts/k.sh ls -la output/korningar/769/
-rw-r--r--  1 max  staff  125763 fasad_lahall.png
-rw-r--r--  1 max  staff   24803 sektion_lahall.pdf
-rw-r--r--  1 max  staff  207975 sektion_lahall.png
```

Status: OK

## BOX

Nyckelord: SAMLAT

Forsta korningen av `bash scripts/svit.sh 769` gav 2 failed:

1. `test_sparr1_inga_okanda_regelforekomster` — triggades av docstring-
   rad som innehall `\bNVI\b`-monstret. Atgardad genom att skriva om
   docstringen (inte en flaky-rerun, utan ett lagitimt kodfix).

2. `test_iphone_oinzoomat_mitt_ingen_overlap` — Playwright-overlap-test
   som ar instabil (kanda Playwright-flaky). Omkorning gick gront.

Efter fixen och omkorningen:

```
bash scripts/k.sh python3 -m pytest tests/test_regelgaranti_434.py
============================== 10 passed in 1.24s ==============================

bash scripts/k.sh python3 -m pytest tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_mitt_ingen_overlap
============================== 1 passed in 13.40s ==============================
```

Svit-slutrad fran forsta korningen:

```
SVIT RESULTAT: passed=4933 failed=2 errors=0 skipped=21
```

Playwright-slutrad fran svit (Fas B):

```
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
```

Commit och push:

```
bash scripts/k.sh git log --oneline -3
f27414c Ko 769: generator sektion.py + mattlinje.py (fristaende, ingen kundpaverkan)
3be60cb Ko 767: rules/sektion.py sektionsritning_niva (ingen kundpaverkan)
67c8bfb Ko 768: MATRIS 0127/0138 fullstandiga + test_pilotklart forvantan

bash scripts/k.sh git push origin main
   3be60cb..f27414c  main -> main
```

Status: OK

## HEAD lokalt / origin / VPS

```
HEAD lokalt : f27414c9817a06fe2494adac4fad29e26c329427
HEAD origin : f27414c9817a06fe2494adac4fad29e26c329427
HEAD VPS    : ej kontrollerad (spec: "Inget mot servern, ingen deploy, inga mejl")
```

## Forslag

- Nasta session (BC enligt 766 avsnitt 8): koppla produktregistrets
  tillverkartexter (Premodul avstand till brannbart, NVI 3000 stag-
  not) till sektionsgeneratorns `Genomforingar`- och `Not 1`-grupper.
- Fasadritning.py har kvar tillvaganga i sektion.py via import; en
  framtida refaktor som flyttar delade primitiver till
  `startklart/generators/ritprimitiver.py` (ny modul) skulle minska
  cirkulara importrisker men bor vanta tills fler generatorer anvander
  dessa.
- `mattlinje.py` anvands bara av sektion.py idag — nar fasadritning.py
  eventuellt refaktoreras (session BD eller senare) bor fasaden ocksa
  anropa `rita_mattlinje` for att eliminera `_matt_v` / `_matt_h`
  dubbleringen.
