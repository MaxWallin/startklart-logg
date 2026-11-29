# Contura - invandigt rokrorsmatt (session 281)

## Sammanfattning

Av de 48 Contura-produkterna med `rokror_diameter_mm = 150` och flaggan
`endast_ytterdiameter` kunde **0** faststallas med ett invandigt matt ur
tillverkarens IAV-dokument. Samtliga 48 klassas som **C**: bara stosens
utvandiga matt framgar i anvisningen.

Konsekvens: inget forslag kan tas fram automatiskt till steg B. Faltet
rokror_diameter_mm pa dessa 48 fortsatter att representera stosens
utvandiga matt och ska dolja/fraga kunden enligt beslut i session 273.

## Metod

- Kalla 1: `inbox/dop/contura_anvisning*.jsonl` (indexering fran session 204)
  gav `kalla_url` for alla 48 produkter (48 unika URL:er).
- Kalla 2: Nerladdning fran `www.contura.eu` till
  `inbox/dop/contura_iav_281/` (48 PDF, 2 s mellan anrop,
  robots.txt kollad, bara GET, TLS pa).
- Textextraktion: `pypdf.PdfReader`, sida for sida.
- Nyckelord i rader: `rokror|stos|anslut|diameter|invandig|innerdiameter|
  passar rokror|ID|OD|Ø`.
- Klassning:
  - **A**: invandigt matt uttryckligen angivet (`ID 150`, `invandig diameter`, `passar rokror`).
  - **B**: figur med ID/OD dar ID gar att lasa entydigt.
  - **C**: bara stosens utvandiga matt.
  - **D**: motstridiga varden mellan rader eller sprakversioner.
  - **E**: ingen anvisning hittad.

## Tackning

| Klass | Antal | Andel |
|-------|-------|-------|
| A | 0 | 0 % |
| B | 0 | 0 % |
| C | 48 | 100 % |
| D | 0 | 0 % |
| E | 0 | 0 % |

## Varfor alla blev C

I samtliga 48 IAV-dokument star texten "Anslutningsstosens diameter ar/mater
150 mm utvandigt" (eller motsvarande "Ø 150 mm utvandigt"). Figurer anger
`OD 150` tillsammans med en teckenforklaring `ID (innerdiameter)` och `OD
(ytterdiameter)` - teckenforklaringen namnger ID men ger inget siffervarde.
Rokror med en viss innerdiameter namns inte alls i IAV-dokumenten; det
narmaste ar en rekommendation om skorstenens dimension ("Ø 130 till Ø 150
mm" eller "Ø 125 till Ø 150 mm" for i7). Den rekommendationen avser rokkanal,
inte rokror-innerdiameter.

## Flaggor och rimlighet

- Inget varde utanfor 100-200 mm.
- Ingen produkt skiljer sig fran det nuvarande vardet 150, eftersom inget
  invandigt varde kunde faststallas.
- Alla rader i `rokror_281.csv` har `invandigt_mm` tomt.

## Stickprov (10 rader, alla klass C)

| Modell | Kalla | Rad |
|--------|-------|-----|
| 420 | iav_contura_420_420t_global.pdf s3 | Anslutningsstosens diameter ar 150 mm utvandigt. |
| 810W Style | iav_contura_810w_style_se.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| 690AG Style | iav_contura_690ag_style_global.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| 556T Style | iav_contura_556t_style_global.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| 896 Style | iav_contura_896_style_se.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| i50 | iav_Contura_i50_utg_se.pdf s14 | Anslutningsstosen ar Ø 150 mm utvandigt. |
| 956T Style | iav_C956T_Style_se.pdf s3 | Anslutningsstosens diameter ar 150 mm utvandigt. |
| 620T Style | iav_contura_620t_style_global.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| 510 Style | iav_contura_510_style_global.pdf s3 | Anslutningsstosens diameter mater 150 mm utvandigt. |
| 996 Style | iav_C996_Style_se.pdf s3 | Anslutningsstosens diameter ar 150 mm utvandigt. |

## Forslag till steg B (ingen skrivning i session 281)

Inga rader ur rokror_281.csv ger ett entydigt invandigt matt - inget sakert
forslag kan skrivas till databasen. For att `kontrollera_integritet` ska
visa 0 FEL for de 48 kraven istallet ett av foljande steg B, allt enligt
Max beslut i chatten:

1. **Rensa falt + flagga**: UPDATE produkt SET specs = specs - 'rokror_diameter_mm' - 'flaggor' pa de 48. Konsekvens: faltet dolt tomt i registret, kunden tillfragas direkt (session 273). Verifiering: kontrollen `rokror_diameter_mm med flagga endast_ytterdiameter` ger 0 traffar; `rokror_281_cleared.csv` i inbox dokumenterar atgarden.
2. **Behall varde, byt flagga**: UPDATE specs: lagg till `endast_ytterdiameter_stos: true` som eget nyckelord, ta bort flaggan `endast_ytterdiameter`. Konsekvens: kontrollen slutar flagga, men varde 150 kvar - kraver anpassning i `kontrollera_integritet.py` (rad 277-288).
3. **Ny matning**: fraga Contura (max@contura.eu). Inte en skrivning i databasen - en pamminnelse. Lagg sparken i `docs/ref/sources.md` eller motsvarande.

Rekommenderas: alternativ 1. Det motsvarar beslutet i session 273 om att
dolja faltet och fraga kunden, det losgor kontrollen fran ett matt som inte
star i anvisningen, och det kraver ingen produktkodandring. Patchfilen
`inbox/dop/rokror_281_clear.sql` kan genereras separat (ej i session 281).

## Loggfil och artefakter

- Nerladdningar: `inbox/dop/contura_iav_281/*.pdf` (48 st, 198 MB totalt).
- URL-karta: `output/korningar/281/iav_map.json`.
- Hamtade rader: `output/korningar/281/utdrag_rader.txt`.
- SELECT-resultat: `output/korningar/281/select_48.csv`.
- Slutprodukt: `inbox/dop/rokror_281.csv` (48 rader + rubrik).
