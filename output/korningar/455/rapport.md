# Avslutsrapport session 455 — Kolumnbredd i kontrollplanen

## SQ — baslinje

Status: OK.

```
$ git switch main
Already on 'main'
$ git pull --ff-only
Already up to date.
$ git rev-parse HEAD
7c8402114cd36a9bcd0ad7ba3b9440cdc5afea7e
$ git rev-parse origin/main
7c8402114cd36a9bcd0ad7ba3b9440cdc5afea7e
```

Langsta obrytbara ord per eldstadskolumn (reportlab stringWidth, body 7.5 pt, M for col 1, R for ovriga, rubriker Semibold 8 pt):

```
ELDSTAD _BREDDER (nuvarande): [10, 100, 76, 74, 78, 52, 60, 109] sum=559
  Col 1 (Kontrollen avser, M): 'skorstensfejartekniker' = 80.56 pt -> need >= 86.56
  Col 2 (Kontrollant, R):       'Skorstensfejartekniker' = 79.93 pt -> need >= 85.93  (nu 76 OVERFLOW 3.93)
  Col 3 (Kontrollmetod, R):     'Prestandadeklaration'   = 75.19 pt -> need >= 81.19  (nu 74 OVERFLOW 1.19)
  Col 4 (Kontroll mot, R):      'Besiktningsprotokollet' = 78.80 pt -> need >= 84.80  (nu 78 OVERFLOW 0.80)
  Col 5 (Datum, rubrik):   25.30 pt -> need >= 31.30 (nu 52 OK)
  Col 6 (Signatur, rubrik):32.69 pt -> need >= 38.69 (nu 60 OK)
  Col 7 (Anmärkning, R):        'prestandadeklaration'   = 74.99 pt -> need >= 80.99 (nu 109 OK)

RIVNING _BREDDER: [10, 180, 155, 60, 68, 86] sum=559
  Alla kolumner klarar widest + 6 pt luft redan. Ingen andring behovs.

Nytt eldstad _BREDDER: [10, 87, 87, 82, 85, 52, 60, 96] sum=559
  (luft tagen fran col 1 'Kontrollen avser' och col 7 'Eventuell anmärkning' som far brytas)
```

BASLINJE.

## SR — rattning

Status: OK.

1. `_BREDDER` i `startklart/generators/kontrollplan_eldstad.py:14` andrat fran `[10.0, 100.0, 76.0, 74.0, 78.0, 52.0, 60.0, 109.0]` till `[10.0, 87.0, 87.0, 82.0, 85.0, 52.0, 60.0, 96.0]` (summa 559 oforandrad). Datum 52 + Signatur 60 behalls.
2. `kalltext` i `startklart/regelregister.py:100` strippar nu avslutande `.` pa `citat` och `utgivare` innan join. Diff:

```python
     text = (kalla.get('citat') or regel.get('titel') or '').strip()
     utgivare = (kalla.get('utgivare') or '').strip()
     sk = (regel.get('senast_kontrollerad') or '').strip()
+    if text.endswith('.'):
+        text = text[:-1].rstrip()
+    if utgivare.endswith('.'):
+        utgivare = utgivare[:-1].rstrip()
     delar = [d for d in (text, utgivare) if d]
```

3. `static/index.html` rad 882: ny hjalptext mellan `<a><img ..svg..></a>` och `<div id='eld-fasad-bransch-ref'>`:

```html
<div style='font-size:12px;color:#5b6475;margin-top:4px'>Tryck på bilden för att se den i full storlek.</div>
```

Nyckelord: bredd.

## SS — tester, bilder, avslut

Status: OK.

Nytt `tests/test_kolumnbredd_455.py` (9 tester): varje span i tabellen (eldstad befintlig/invandig/utanpaliggande + rivning) har `x0 >= cell.vanster - 0.5` och `x1 <= cell.hoger - 1.0`; `.,` finns ej i nagon kallrad; HTML innehaller `Tryck på bilden för att se den i full storlek.` mellan `skorstenshojd_branschstandard.svg` och `eld-fasad-bransch-ref`.

Tillatna teständringar:
- `tests/test_rattning_425.py:77`: `'kontrollerad p\u00e5 plats' in t` -> `'NVI' in t`. Radbrytning: rad 8:s `kontrollen_avser` bryts nu i 4 rader (`Skorstenens höjd` / `över tak kontrollerad` / `på plats mot NVI` / `3000`), sa frasen `kontrollerad på plats` finns inte i nagon enskild span.

Testkorning med lokal server:

```
$ python3 -m pytest tests/test_kolumnbredd_455.py tests/test_kalltext_451.py tests/test_kontrollplan_layout_450.py tests/test_kontrollplan_facit_406.py tests/test_rattning_425.py tests/test_skorstenshojd_svg_453.py tests/test_hojdreglage_449.py tests/test_docs_storlek.py tests/test_regelgaranti_434.py --no-header -q
82 passed, 5 warnings in 91.62s (0:01:31)
```

HELA SVITEN KORS INTE (forbjudet enligt spec).

Bilder i `output/e2e_455/`:

```
       32543  branschstandard_detalj_iphone.png
       44090  kontrollplan_eldstad_befintlig.pdf
      185721  kontrollplan_eldstad_befintlig_sida1.png
```

Tabellrader i `kontrollplan_eldstad_befintlig_sida1.png` (Kontrollant + Kontrollmetod ordagrant):

- Rad 1: `Underlagets bärförmåga och brandmotstånd` | Kontrollant: `Egenkontroll` | Kontrollmetod: `Okulär/Mätning` | `BFS 2024:7 4 kap 3 & 13 §`.
- Rad 2: `Eldstad, rök- och avgaskanalers utformning och avstånd till brännbara byggnadsdelar. Samt mot sotbrand & matr. beständighet` | `Egenkontroll` | `Okulär/Mätning` | `BFS 2024:7 4 kap 8 & 9 §, 4 kap 19 & 20 §`.
- Rad 3: `Skydd mot brandspridning nedåt och antändning av golv, eldstadsplan` | `Egenkontroll` | `Okulär/Mätning` | `BFS 2024:7 4 kap 10 §`.
- Rad 4: `Skorstenens utformning. Rök- och avgaskanaler` | `Egenkontroll` | `Okulär/Mätning` | `BFS 2024:7 4 kap 14, 16, 17 & 18 §; BFS 2024:8 9 kap 4 §`.
- Rad 5: `Skorstenens rensning & inspektion` | `Egenkontroll` | `Okulär/Mätning` | `BFS 2024:7 4 kap 21 §`.
- Rad 6: `Utsläpp av förbränningsgaser till omgivningen` | `Egenkontroll` | `Prestandadeklaration` | `BFS 2024:8 9 kap 3 §` | anmarkning `Se inskickad prestandadeklaration`.
- Rad 7: `Godkänt sakkunnighetsintyg (besiktningsprotokoll) från skorstensfejartekniker eller motsvarande, avseende brandskyddskontroll av eldstad eller rökkanal, inkl. tillträdesanordningar på tak` | `Skorstensfejartekniker` | `Besiktning` | `Besiktningsprotokollet ska insändas` | anmarkning `Se Besiktningsprotokoll`.
- Rad 8: `Skorstenens höjd över tak kontrollerad på plats mot NVI 3000` | `Skorstensfejartekniker` | `Besiktning och mätning` | `NVI 3000 och fasadritning`.

Kallraden: `Källa: Åkersberga Vedspisars kontrollplan enligt Boverkets nya byggregler (BFS 2024:7 och BFS 2024:8) i kraft 2025-07-01, Åkersberga Vedspisar AB (kontrollplansmall), kontrollerad 2026-11-05.` (ingen `.,`).

`branschstandard_detalj_iphone.png` visar branschstandardritningen (SVG) med fall 1-3-korten ovanfor, lathund `Taklutning` + `H` tabell under, `Skorsten utanför fasad, intill högre byggnad`-scen, och hjalptexten `Tryck på bilden för att se den i full storlek.` direkt under bilden.

Commit och push:

```
[main 80311b8] 455: kolumnbredd eldstadens kontrollplan, kallradens punkt, tryck-text
 7 files changed, 194 insertions(+), 12 deletions(-)
 create mode 100644 tests/test_kolumnbredd_455.py

To https://github.com/MaxWallin/StartKlart.git
   7c84021..80311b8  main -> main
```

Spegling + granska:

```
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 455 --bas 7c8402114cd36a9bcd0ad7ba3b9440cdc5afea7e
SKREV /Users/max/StartKlart/output/granskning/455.md
```

Servern stoppad.

Nyckelord: granska.

## Forslag

- Testet `test_kolumnbredd_455.py:_tabell_y_grans` identifierar tabellens y-intervall genom vertikallinjer som matchar inner-kolumngranserna. Om framtida ritning av metarad/syftesruta skulle anvanda line-primitiver i samma x-position kan filtret behoval langsta vertikallinjer (radrytmen) i stallet.
- Kolumnerna Kontrollant 87 pt / Kontrollmetod 82 pt / Kontroll mot 85 pt lamnar 6-7 pt luft runt de langsta orden. Nya langre ord i kontrollpunkterna kraver nya breddmatningar.

## HEAD

- HEAD lokalt: `80311b8756121e99e83ff8a91185a9239298ff0e`
- origin/main: `80311b8756121e99e83ff8a91185a9239298ff0e`
- VPS: ej kontrollerad.
