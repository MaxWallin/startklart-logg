# AVSLUTSRAPPORT session 281

Contura: invandigt rokrorsmatt for de 48 med bara utvandigt stosmatt. Lasning, ingen skrivning, ingen deploy.

## UK — baslinje

Spec-fil: 3498 bytes. Nyckelord: BASLINJE.

```
    3498 /Users/max/StartKlart/output/spec/281_contura_invandigt_rokror.md
```

Git-state (lokal HEAD = origin/main, arbetskatalog ren):

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
c223c67e89e67baf36c756e1ca4c14272e7dd377
c223c67e89e67baf36c756e1ca4c14272e7dd377
```

Baslinjeskriptet:

```
BASLINJE OK
```

SELECT mot Neon ger 48 Contura-produkter med `rokror_diameter_mm` + flagga `endast_ytterdiameter`:

```
ANTAL: 48
CSV: /Users/max/StartKlart/output/korningar/281/select_48.csv
410 150 None
420 150 None
510 Style 150 None
520 Style 150 None
520H Style 150 None
```

Jamfort mot `inbox/dop/rokror_204.csv`:

```
      271 /Users/max/StartKlart/inbox/dop/rokror_204.csv
```

```
48
```

Ingen avvikelse i antal: SELECT 48, csv-raderna med `anvisning (contura jsonl)` 48.

Status: OK.

## UL — lasning och klassning

Nyckelord: rokror_281.csv.

### Hamtning av IAV PDF

Robots.txt pa `www.contura.eu` tillater `/download/`:

```
User-agent: *
Disallow: /imagedescription.action2
Disallow: /checkoutimages.action2
```

Hamtning av 48 IAV-URL:er till `inbox/dop/contura_iav_281/` (2 s mellan anrop, `requests` med certifi, bara GET, TLS pa). Alla 48 bekraftade `%PDF`:

```
HAMTAD: iav_contura_410_410t_global.pdf 11062091
HAMTAD: iav_contura_420_420t_global.pdf 14674795
HAMTAD: iav_contura_510_style_global.pdf 4196033
HAMTAD: iav_contura_520_style_global.pdf 4603522
HAMTAD: iav_contura_520h_style_global.pdf 5307421
HAMTAD: iav_contura_520t_style_global.pdf 4474954
HAMTAD: iav_C910_Style_se.pdf 5540296
HAMTAD: iav_C996_Style_se.pdf 6053823
HAMTAD: iav_Contura_i7_se.pdf 4969371
HAMTAD: iav_Contura_i8_se.pdf 5624552
OK: 48 FEL: 0 MAP: /Users/max/StartKlart/output/korningar/281/iav_map.json
```

### Klassning

```
TACKNING: {'C': 48}
CSV: /Users/max/StartKlart/inbox/dop/rokror_281.csv
UTDRAG: /Users/max/StartKlart/output/korningar/281/utdrag_rader.txt
```

Mojliga klasser (A=invandigt matt uttryckligen, B=figur ID/OD med lasbart ID, C=bara stosens utvandiga matt, D=motstridigt, E=ingen anvisning): alla 48 ar **C**. 0 A, 0 B, 0 D, 0 E. Ingen gissning (forslag bara for A/B).

### Varfor alla ar C

Pypdf-extraktion visar att samtliga 48 IAV-dokument har textraden "Anslutningsstosens diameter ar/mater 150 mm utvandigt" (eller motsvarande "Utv. Ø 150"). Figurer har `OD 150` + teckenforklaringen `ID (innerdiameter)` utan sifferangivelse. Inget "passar rokror med ID N" eller "invandig diameter N" hittades. Rekommendationen `Ø130 till Ø150 mm` avser skorstenens rokkanal, inte rokror.

### Rimlighet

- 0 varden utanfor 100-200 mm.
- 0 produkter avviker fran nuvarande 150 (eftersom inget invandigt matt faststallts).
- 0 motstridiga rader mellan sprakversioner (SE/NO/DE/FR/EN - alla ger "OD 150").
- `anmarkning`-kolumnen i rokror_281.csv ar tom pa alla 48 rader.

### 10 stickprov (alla klass C)

```
420 | C | inbox/dop/contura_iav_281/iav_contura_420_420t_global.pdf#3 | • Anslutningsstosens diameter ar 150 mm utvandigt.
810W Style | C | inbox/dop/contura_iav_281/iav_contura_810w_style_se.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
690AG Style | C | inbox/dop/contura_iav_281/iav_contura_690ag_style_global.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
556T Style | C | inbox/dop/contura_iav_281/iav_contura_556t_style_global.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
896 Style | C | inbox/dop/contura_iav_281/iav_contura_896_style_se.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
i50 | C | inbox/dop/contura_iav_281/iav_Contura_i50_utg_se.pdf#14 | Anslutningsstosen ar Ø 150 mm utvandigt.
956T Style | C | inbox/dop/contura_iav_281/iav_C956T_Style_se.pdf#3 | • Anslutningsstosens diameter ar 150 mm utvandigt.
620T Style | C | inbox/dop/contura_iav_281/iav_contura_620t_style_global.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
510 Style | C | inbox/dop/contura_iav_281/iav_contura_510_style_global.pdf#3 | • Anslutningsstosens diameter mater 150 mm utvandigt.
996 Style | C | inbox/dop/contura_iav_281/iav_C996_Style_se.pdf#3 | • Anslutningsstosens diameter ar 150 mm utvandigt.
```

### Skrivna filer

- `inbox/dop/rokror_281.csv` (49 rader inkl. rubrik; produkt_id, modell, nuvarande_mm, klass, invandigt_mm, kalla, kalla_rad, anmarkning).
- `docs/ref/rokror_contura_invandigt.md` (sammanfattning, metod, tackning, stickprov, forslag till steg B).

Status: OK.

## UM — avslut

Nyckelord: granska.

Hela sviten kordes INTE i session 281 (ingen produktkod-andring; nya scripts under `scripts/` har inga tester denna gang - de ar skriptartefakter som bara anropas en gang i session 281). `test_docs_storlek` kord separat for att verifiera CLAUDE.md / STATUS.md inom gransen:

```
.....                                                                    [100%]
5 passed in 0.08s
```

Commit och push:

```
[main a9f5b4a] docs(session281): contura invandigt rokrorsmatt, provlista (ej inlast)
 6 files changed, 395 insertions(+), 17 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   c223c67..a9f5b4a  main -> main
a9f5b4a980dfb047ffcfee71c82059e614892d80
a9f5b4a980dfb047ffcfee71c82059e614892d80
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
stoppad
```

`gallra_lokalt.py --radera`:

```
Antal: 28
Raderade: 28
```

### FALLNA KOMMANDON (ur granska.py)

- 2026-10-26T05:45:23Z exit=2: `grep -rn rokrorsdiameter_mm\|rokrorsdiameter /Users/max/StartKlart/startklart/db/` - felaktig path (`startklart/db/` finns inte, det ar fil `startklart/db.py`). Ingen produktkodandring; sokningen gjordes om med ratt sokmonster via Grep-verktyget. Oskadligt.
- 2026-10-26T05:45:37Z exit=1: `python3 scripts/session281_select.py` - forsta forsoket importerade `load_env` ur `startklart.config`; funktionen finns inte, config.py laddar `.env` vid import. Fixad till `dotenv.load_dotenv()` + `setdefault` for dummy-credentials. Andra korningen OK (ANTAL: 48).
- 2026-10-26T06:10:57Z exit=1: `lsof -iTCP:8000 -sTCP:LISTEN` - exit 1 nar inget lyssnar. Normal signal om att servern inte korde; port 8000 fri bekraftades med `server.sh status` -> `stoppad`.

granska.py --session 281 --bas c223c67 --inga-arkiv:

```
SKREV /Users/max/StartKlart/output/granskning/281.md
```

Loggfiler bekraftade: `/Users/max/StartKlart/logs/k.log` (ingen arkivlogg lastes; `--inga-arkiv` angivet enligt spec).

VPS: ej kontrollerad (specen forbjuder serverkommandon).

Status: OK.

## HEAD lokalt / origin / VPS

- HEAD lokalt: `a9f5b4a980dfb047ffcfee71c82059e614892d80`
- origin/main: `a9f5b4a980dfb047ffcfee71c82059e614892d80`
- VPS: ej kontrollerad.

## Forslag

1. **Steg B som patch-skript** (`scripts/patch_rokror_281.py --torrkorning / --apply`): rensa `rokror_diameter_mm` + flagga pa de 48 Contura; dokumentera atgarden i `inbox/dop/rokror_281_cleared.csv`. Nytta: `kontrollera_integritet` ger 0 FEL utan att gissa invandigt matt. Risk: faltet blir tomt och kunden fragas direkt (session 273-beslutet galler). Kraver Max `--apply`.
2. **E-post till Contura**: `max@contura.eu` fragar om det finns en officiell lista over invandigt matt/rokror-ID per modell. Nytta: kalla fran tillverkaren, undvika gissning. Risk: svarstid okand. Lagg bevakning i `docs/ref/sources.md`.
3. **Fasadritning-fallet och rokror-fallet gar att forena** med ett generiskt "varde-saknas"-handtag i `kontrollera_integritet.py` (nyckel `kundfaltet=true` istallet for flagga `endast_ytterdiameter`). Nytta: en enhetlig modell for "falt kunden fyller sjalv". Risk: migration kravs for ca 50 produkter + anpassning i `kontroll_rokror_ej_ytterdiameter`.
