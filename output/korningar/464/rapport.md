# Session 464 — Avslutsrapport

## TT — baslinje

Status: OK. Nyckelord: BASLINJE.

HEAD lokalt och origin/main lika, specfilen 3738 B enligt spec.

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
01c88e55a63579574cb2ec277ed71ac64157074a
$ bash scripts/k.sh git rev-parse origin/main
01c88e55a63579574cb2ec277ed71ac64157074a
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/464_kartlagg_invandig_rokkanal.md
    3738 /Users/max/StartKlart/output/spec/464_kartlagg_invandig_rokkanal.md
```

Val av "Ny invändig rökkanal":

```
static/index.html:674-681   radio name="rokkanal" value="invandig" onchange="eldUpdateRokkanal()"
static/js/eldstad.js:357    function eldUpdateRokkanal()
static/js/eldstad.js:399    skSection.style.display = (val === 'befintlig') ? 'none' : ''
static/js/eldstad.js:385    if (aktiv && visaFasad) ... iStep4 fasadSkiss hanteras i steg 4 (eldp4f)
static/js/eldstad.js:382    eldKundflodeHamt(function(aktiv) { ... })
startklart/rules/kommunkrav.py:450  _TABY_ELDSTAD.fasad_rokkanal_typer = ['invandig','utanpaliggande']
startklart/rules/fasad.py:65-68     fasadritning_niva returnerar 'kravs' for 'invandig' i 0160
```

KUNDFLODE styr:

- `static/js/wizard.js:57-66` `eldStegmatareSynka`: 5 steg om KUNDFLODE=1 (lägger fasad-dotten), 4 annars.
- `static/js/eldstad.js:2856-2875` `eldKundflodeApplyFalt`: doljer `eld-montor-orgnr-wrap`, `eld-montor-kontakt-wrap`, `eld-montor-epost-wrap`, `eld-montor-rensa-wrap`, `eld-ovrigt-wrap` i KUNDFLODE=1.
- `startklart/routes/eldstad.py:714-726`: server tar bort `montor_namn/telefon/epost/orgnr` nar KUNDFLODE=1.
- `static/js/eldstad.js:2814-2818` `_KUNDFLODE_OANVANDA`: Taby (0160) har `konstruktion=false`, `forbranningsluft=false`, `rokror=false`, dvs falten visas.
- `static/index.html:1029-1051` `eldp4f`: fasadsteget renderas endast nar `femStegVisas && fasadPanelAktivt` (wizard.js:87-92).

## TU — genomgang steg for steg

Status: OK. Nyckelord: tabell.

Full tabell och observationer i `/Users/max/StartKlart/output/spec/464_kartlaggning_resultat.md`. Skarmbilder for fallet Taby LAHALL 12:9 + Contura i8 Cosi + "Ny invandig rokkanal":

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/e2e_464/
K0_dator_steg2_invandig.png
K0_dator_steg2_invandig_contura_i8.png
K1_dator_steg1_initial.png
K1_dator_steg2_invandig.png
K1_dator_steg2_invandig_contura_i8.png
K1_dator_steg4_fasad.png
K1_iphone_steg2_invandig_contura_i8.png
```

Playwright kunde inte ladda Leaflet (unpkg.com saknas i `config/playwright_mcp.json` allowedOrigins); kartklick och fastighetssokning reproducerades inte. Istallet mockades Leaflet via `window.L = {...}`, wizardens interna state (`eldData`, `eldSelectedBldg`) satts och `eldSteg1Nasta()` anropades sa steg 2 naddes utan att skrota den riktiga stegnaven.

Nyckelfakta ur bilder:

- `K1_dator_steg2_invandig_contura_i8.png` faktaruta: Nominell effekt 7 kW, Verkningsgrad 77 %, Rokgastemperatur 389 grader, Rokrorsdiameter 150 mm (tillverkarens uppgift), Provad enligt EN 13229:2001, Prestandadeklaration Ci8 Cosi-CPR-220901. "Typ av eldstad" dold (registret har varde + KUNDFLODE=1). Entrepren\u00f6r visar enbart "Foretagsnamn".
- `K0_dator_steg2_invandig_contura_i8.png`: stegmatare 4 steg (ingen Fasad-dot). Fasadritning-uppladdning (`eld-fasad-upload-sec`) visas under rokkanal med `Valj filer | Ingen fil har valts`. Entrepren\u00f6r har Foretagsnamn + Org.nr + Kontaktperson + Telefon + E-post + Rensa + \u00d6vrigt.
- `K1_dator_steg4_fasad.png`: takform (Sadeltak/Pulpettak/Valmat/Platt tak), Vagghojd 2,7 m (standard), Taklutning 27 grader (standard), Nockhojd beraknad, Reglage skorsten over tak, Visa detaljer for branschstandard, Jag har en egen fasadritning.
- `K1_iphone_steg2_invandig_contura_i8.png`: mobilvy 390x844 med samma innehall.

Observationer (fler i resultatfilen):

- Skorstensfalt `sk_ytter_diameter_mm`, `sk_max_rokgas_temp_c`, `sk_material`, `sk_ce_markt` samlas men syns varken i genererade PDF:er eller i e-tjanstfalt — bara i `startklart/rules/produktdata.py:78-108` for validering.
- Faktarutans siffror (effekt, verkningsgrad, rokgas, rokror) anvands i inget kommunfalt eller i nagon handling-PDF (kontrollplan_eldstad.py laser endast beteckning + regelregister, kundguide-layouten innehaller inget `tillverkare/modell/effekt`-flode).
- `eld-foton` sparas men bifogas aldrig handlingspaketet.
- Tabys e-tjanstfalt `tilluftsintag` (TAB-BYGG-PBL_487) finns i `startklart/data/byggr/0160.json:96-99` men frågas aldrig i UI (jmf. `static/js/eldstad.js:3589` kommentar `Tilluft grannhus — avstandsbaserat`).
- Flera varden som redan finns i Lantmateriet (antal vaningar, byggnadstyp via andamal, takform/-hojd via byggnad/topo50) frågas kunden.

## TV — forslag, avslut

Status: OK. Nyckelord: granska.

Resultatfilen har 10 numrerade forslag + ny stegordning. Topp tre:

1. Dolj skorstenens manuell-falt som inte anvands (ytter, max temp, material, CE).
2. Fyll vagghojd/takform/nockhojd fran Lantmateriet.
3. Flytta "Konstruktion eldstad placeras p\u00e5" fran steg 2 till steg 3.

Avslut:

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.12s
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   15521 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
$ bash scripts/k.sh git add STATUS.md docs/status_arkiv.md
$ bash scripts/k.sh git commit -m "docs: kartlaggning invandig rokkanal (session 464)"
[main 3c9cd0e] docs: kartlaggning invandig rokkanal (session 464)
 2 files changed, 22 insertions(+), 14 deletions(-)
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   01c88e5..3c9cd0e  main -> main
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh python3 scripts/granska.py --session 464 --bas 01c88e55a63579574cb2ec277ed71ac64157074a
SKREV /Users/max/StartKlart/output/granskning/464.md
```

## Forslag

- Lagg till `http://127.0.0.1:8000` samt `https://unpkg.com` (Leaflet CDN) i `config/playwright_mcp.json` `allowedOrigins` — kartflodet gar inte att e2e-testa via Playwright MCP utan dem. Sparfall pga kartklickens roll for placeringen av eldstad och fasadritning.
- Forslag 1 (dolj oanvanda skorstensfalt) har mycket lag risk och hog pedagogisk vinst; rimlig forsta reduktion for en kommande session.

## HEAD

- HEAD lokalt: `3c9cd0e52b34c809c592cb82bd84af531fff7821`
- origin/main: `3c9cd0e52b34c809c592cb82bd84af531fff7821`
- VPS: ej kontrollerad.
