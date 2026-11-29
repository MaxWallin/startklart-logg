# Session 542b — Kundmejlet: standardtext utan meddelande + bara PDF i _las_dokument

Spec: `output/spec/542b_mejl_standardtext.md` (2777 B). Granskning 542 (Claude 2026-11-15 13:15): BILAGOR och amne godkanda, men standardtext utan meddelande blev `Hej ,` / `, StartKlart`; testet 542 anvande 86-byte fixturer i stallet for riktigt generate.

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock).

HEAD vid start lokalt = origin/main = `b6b187946d325965ab8270dc570304f09765e717`.

## AGE — rattning

Status: OK. Nyckelord: Vanliga halsningar.

Specfilens storlek:
```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/542b_mejl_standardtext.md
    2777 /Users/max/StartKlart/output/spec/542b_mejl_standardtext.md
```

### Spec-krav 1 — kundvagen utan meddelande: standardtext `Hej!` + `Vanliga halsningar\nStartKlart`

`startklart/mejl/byggare.py`: ny `MEDDELANDE_MALL_KUNDLAGE` (rad 41-51) och hjalpare `_fyll_mall_kundlage` (rad 83-84). `_text_del` (rad 218-224) och `_html_del` (rad 283-290) valjer kundlage-mallen nar `kundlage=True` och `meddelande=None`. Ingen tom placehallare lamnas: ingen `Hej ,` och ingen rad som borjar med `, `.

```
$ sed -n '41,51p' startklart/mejl/byggare.py
MEDDELANDE_MALL_KUNDLAGE = (
    'Hej!\n\n'
    'H\u00e4r kommer underlaget till din anm\u00e4lan om eldstad tillsammans med '
    'en steg-f\u00f6r-steg-guide. Du l\u00e4mnar in anm\u00e4lan sj\u00e4lv i '
    '{kommunnamn} kommuns e-tj\u00e4nst med BankID. Det tar ungef\u00e4r '
    '10\u201315 minuter.\n\n'
    'H\u00f6r av dig om du undrar \u00f6ver n\u00e5got.\n\n'
    'V\u00e4nliga h\u00e4lsningar\n'
    'StartKlart'
)
```

### Spec-krav 2 — `_las_dokument` raknar bara .pdf-filer

`startklart/routes/mejl.py:672-704`: filtret `if not fname.lower().endswith('.pdf')` ersatter den tidigare sorteringen pa `.pdf`-ending. `fasadritning_meta.json` och liknande sidofiler plockas aldrig upp i `dokument['fasad']`.

```
$ sed -n '672,704p' startklart/routes/mejl.py
def _las_dokument(run_dir):
    """Return (dokument, zip_path). Bara .pdf raknas som handlingar;
    sidofiler som fasadritning_meta.json hoppas over."""
    dokument = {}
    mappning = {
        'kundguide.pdf': 'kundguide',
        'etjanst_underlag.pdf': 'etjanst_underlag',
        'situationsplan': 'situationsplan',
        'planritning_inomhus': 'planritning',
        'kontrollplan_eldstad': 'kontrollplan',
        'prestandadeklaration_eldstad': 'dop_eldstad',
        'prestandadeklaration_skorsten': 'dop_skorsten',
        'konstruktionshandling': 'konstruktionshandling',
        'fasadritning': 'fasad',
    }
    for fname in sorted(os.listdir(run_dir)):
        if not fname.lower().endswith('.pdf'):
            continue
        fpath = os.path.join(run_dir, fname)
        if not os.path.isfile(fpath):
            continue
        matched = False
        for prefix, key in mappning.items():
            if fname.startswith(prefix) or fname == prefix:
                if key in ('fasad',):
                    dokument.setdefault(key, []).append(fpath)
                elif key not in dokument:
                    dokument[key] = fpath
                matched = True
                break
        if not matched and 'fasadritning' in fname.lower():
            dokument.setdefault('fasad', []).append(fpath)
    return dokument, _hitta_zip(run_dir)
```

### Spec-krav 3 — nya tester i `tests/test_mejl_kund_542.py`

Fyra nya tester:
- `test_h_utan_meddelande_standardtext_kundlage`: standardtextens `Hej!`, `Vanliga halsningar\nStartKlart`, inga tomma platshallare (`Hej ,`, `^, `, ` ,$`, `, StartKlart`).
- `test_i_med_meddelande_ersatter_standardtext`: egen `meddelande` ersatter standardtexten; ingen lackage av `Hej!` eller `Vanliga halsningar` i den varianten.
- `test_j_las_dokument_hoppar_over_icke_pdf`: `fasadritning_meta.json` hamnar aldrig i `dokument['fasad']`.
- `test_k_riktigt_generate_lokal_server`: integrationstest mot `http://localhost:8000` med KUNDFLODE=1 + MEJL_TRANSPORT=mock. Haller fastighetssokning `LAHALL 12:9` i kommun 0160, hamtar `produkt_id` for Contura i8 + NVI 3000 via `/api/produkter/*/modeller`, POST `/api/generate/eldstad` med `takform=sadeltak`, `vagghojd_m=2.5`, `taklutning_grader=27`, `befintlig_skorsten_hojd_over_tak_m=1.5`, sedan POST `/api/mejl/kund/skicka`. Laser senaste `output/mock_mejl/kund_*.eml`, verifierar PDF-bilagor > 5 kB var (inkl. `3_Fasadritning.pdf`), BILAGOR-texten == bifogade filer, och skriver `output/e2e_542b/mejl_utan_meddelande.txt`. Ingen monkeypatch av generate.

### Mejltexten ordagrant ur `output/e2e_542b/mejl_utan_meddelande.txt`

```
From: StartKlart <handlingar@startklart.ai>
To: kund@example.se
Reply-To: info@startklart.ai
Subject: Handlingar för anmälan
Bilagor: 7 st
  - kundguide.pdf (50778 bytes)
  - 1_Situationsplan.pdf (15285 bytes)
  - 2_Planritning.pdf (20638 bytes)
  - 3_Fasadritning.pdf (28596 bytes)
  - 4_Prestandadeklaration_eldstad.pdf (537334 bytes)
  - 5_Prestandadeklaration_skorsten.pdf (114247 bytes)
  - 6_Kontrollplan.pdf (44339 bytes)

--- Text (plain) ---
Hej!

Här kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i Täby kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.

Hör av dig om du undrar över något.

Vänliga hälsningar
StartKlart

Öppna kundguide.pdf först och följ stegen där.

Öppna e-tjänsten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i fältet Situationsplan
2_Planritning.pdf: laddas upp i fältet Planritning
3_Fasadritning.pdf: laddas upp i fältet Fasadritning
4_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Övriga filtyper
5_Prestandadeklaration_skorsten.pdf: laddas upp i fältet Övriga filtyper
6_Kontrollplan.pdf: laddas upp i fältet Övriga filtyper
kundguide.pdf: steg-för-steg-guiden, laddas inte upp

FRÅGOR?
StartKlart
info@startklart.ai

Skickat via StartKlart.
Så hanterar vi dina uppgifter: https://startklart.ai/integritet
```

Alla bilagor ar riktiga PDF:er over 5 kB (minsta: `1_Situationsplan.pdf` = 15 285 bytes).

### Testkorning (spec: 541 + 542 + 541_playwright + alla befintliga mejltester + test_cacheversion_519, lokal server KUNDFLODE=1 + MEJL_TRANSPORT=mock)

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
SERVER OK

$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_d1.py tests/test_mejl_d2.py tests/test_mejl_d5.py tests/test_mejl_facit.py tests/test_mejl_h4.py tests/test_mejl_h5.py tests/test_mejl_vs_guide_x2.py tests/test_zip_i_guide_och_mejl.py tests/test_bilagor_rakn_k4.py tests/test_mejl_v2v3.py tests/test_handlingspaket_bort.py tests/test_mejl_text_plain.py tests/test_mejl_ui.py tests/test_mejl_d3.py tests/test_mejl_d4.py tests/test_mejl_g4.py tests/test_mejl_h8.py tests/test_mejl_j3.py tests/test_mejl_l6.py tests/test_observera_vs_mejl.py tests/test_cacheversion_519.py
================== 341 passed, 1 warning in 258.38s (0:04:18) ==================
```

0 failed, 0 skipped (session 542 hade 17 skipped — Playwright-tester mot localhost; de kors nu med servern uppe). Ingen *ny* skipped introducerad.

Jamfort med spec-forvantat: `0 failed, inga nya skipped`. Forvantat 0 failed — fick 0 failed. Forvantat inga nya skipped — fick 0 skipped (bade de tidigare och nya korde eftersom servern var uppe). OK.

### Commit + push

```
$ git log --oneline -3
bd3da51 docs: uppdatera CLAUDE.md och STATUS.md
10fdd11 542b: kundmejlets standardtext utan meddelande + bara PDF i _las_dokument
b6b1879 docs: uppdatera CLAUDE.md och STATUS.md
```

## AGF — dokument

Status: OK. Nyckelord: STATUS.

En rad under `## Session 542 ...` i STATUS.md:
```
$ grep -n '\*\*542b\*\*' STATUS.md
82:- **542b**: standardtext utan meddelande + bara PDF i `_las_dokument`. Ny `MEDDELANDE_MALL_KUNDLAGE` ('Hej!' + 'Vanliga halsningar\nStartKlart') i kundlage. `_las_dokument` hoppar icke-PDF. Tester + `output/e2e_542b/mejl_utan_meddelande.txt`. Commit `10fdd11`.
```

Storlek:
```
$ bash scripts/k.sh wc -c STATUS.md
   19941 STATUS.md
```
Under 20000 B (19 941 < 20 000). Forvantat < 20000 — fick 19941. OK.

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.12s
```

## AGG — avslut

Status: OK. Nyckelord: granska.

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

`scripts/granska.py --session 542b --bas b6b187946d325965ab8270dc570304f09765e717` kors sist (efter att denna fil skrivits).

granska

## Forslag

1. `arende.json` som `routes/eldstad.py:919` skriver saknar `fastighet`-faltet. Det gor att amnet pa riktigt kundmejl idag (produktion) blir `Handlingar for anmalan` utan fastighet, medan session 542 bara testade mot en mockad run_dir med `fastighet` i arende.json. Natasta session bor: `fastighet = _full_beteckning(trakt, block, enhet, _kommunnamn)` -> arende.json sa att mejlets amne far `— LAH\u00c4LL 12:9` aven i produktion.
2. Den gamla `_MEDDELANDE_MALL` i `routes/mejl.py:32-39` (med `{fornamn}/{montor}/{firma}`) returneras fortfarande av `/api/mejl/status` i kundflodet. Frontenden visar aldrig det faltet i kundflodet, men mallen ar nu dubbellagrad (routes/mejl.py + byggare.py). Ren upp: lat routes/mejl.py lasa mallen fran `byggare.py` eller returnera en tomstrang i kundflodet, sa att det bara finns en kalla.
3. Regel for `_las_dokument`: nu filtreras pa `.pdf`. Om vi senare behover tilldela bildformat (PNG/JPG) som ritningar bor filtret bredas i ett kontrollerat steg; i dag namner inga tester PNG/JPG men `_plan_zip_entries` kan fortfarande hantera annan extension om dokument[key] fylls pa annat vis.

## HEAD

HEAD lokalt = origin/main = `bd3da51ff859da76cab6600b185b57eca9c879e5`. VPS ej kontrollerad.
