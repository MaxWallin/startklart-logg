# Avslutsrapport session 485 — DoP Premodul och Schiedel (dry-run)

Spec: `output/spec/485_dop_premodul_schiedel.md` (3245 B — exakt).
HEAD vid start: `93cbba42f794b3f73adcefe46280f5ebd9d5d15d`.

## WW — kartlaggning
Status: OK

Register (14 skorstensrader, `SELECT ... WHERE typ='skorsten'`):
```
Premodul 130 — 130-CPR-230201 — EN 1856-1:2009 — rokror=130 — T450,T600
Premodul 150 — 150-CPR-130626 — EN 1856-1:2009 — rokror=150 — T450,T600
Premodul 200 — 200-CPR-251001 — EN 1856-1:2009 — rokror=200 — T450,T600
Schiedel PERMETER SMOOTH 130/150/160/180/200 — 030/b-DOP-2024-03-25 — EN 1856-1 — T600,T450
Schiedel PERMETER SMOOTH AIR 120/130/150/160/180/200 — 034/b-DOP-2024-03-25 — EN 1856-1 — T400,T450,T600
```

DoP-filer: tabell `dokument` (produkt_id FK, doktyp in dop/manual/monteringsanvisning/ce, sha256, storage_key=`dop/{sha256}.pdf`, giltig_fran). R2-bucket `startklart-dop` i EU, `admin_dop`-flodet laddar + gransskar (se `docs/ref/produktregister_dop.md:7-62`). Migrations `001-003` definierar schemat: unik `(varumarke, modell, typ, en_standard)`; `varumarke` skilt fran `tillverkare`. HEAD + register-DoP kommer alltsa fran produkt-tabellens `specs` (dop_nummer, rokror_diameter_mm, temperaturklasser) och `dokument`-tabellens sha256.

Premodul `https://www.premodul.com/se/ladda-ner`:
```
4 Prestandadeklarations-lankar:
  - T450/T600 Ø130/Ø130 AIR -> dop_premodul_130_std_air_t450_t600_se.pdf
  - T450/T600 Ø150/Ø150 TL  -> dop_premodul_150_std_tl_t450_t600_se.pdf
  - Flexibelt anslutningsror -> dop_premodul_150_flex_se.pdf (EN 1856-2, insatsror)
  - T450/T600 Ø200/Ø200 AIR -> dop_premodul_200_std_air_t450_t600_se.pdf
```

Schiedel `https://www.schiedel.com/se/produkter/skorstenar/stalskorstenar/permeter?snippet-id=3608`:
```
3 PDF:er i /downloads/sv-SE/Prestandadeklaration/:
  - DoP PERMETER SMOOTH_2026_08_01.pdf
  - dop-permeter25-316L SE.pdf  (PERMETER 25, ny produktlinje)
  - dop-kappe58.pdf            (ISOKERN Kappa58 blockskorsten, utanfor Permeter)
Ingen SMOOTH AIR-DoP pa den anvisade URL:en.
```

robots.txt kontrollerade:
```
premodul.com: Disallow /*.pdf?properties=* (raka .pdf tillatna)
schiedel.com: endast /*/static/js/language-banner.js disallow
```

## WX — hamtning och utlasning
Status: OK

Hamtskript `scripts/data/hamta_skorstens_dop_485.py` (requests, UA `StartKlart/1.0`, delay 1 s). Nedladdning:
```
[premodul] GET .../dop_premodul_130_std_air_t450_t600_se.pdf
  OK sha=ef98d813..5a3a storlek=41128
[premodul] GET .../dop_premodul_150_std_tl_t450_t600_se.pdf
  OK sha=1b512cf8..743e storlek=41199
[premodul] GET .../dop_premodul_150_flex_se.pdf
  OK sha=4d73bd52..a6c1 storlek=632424
[premodul] GET .../dop_premodul_200_std_air_t450_t600_se.pdf
  OK sha=afa81386..11be storlek=41234
[schiedel] GET .../DoP%20PERMETER%20SMOOTH_2026_08_01.pdf
  OK sha=3411b2de..26ee storlek=524944
[schiedel] GET .../dop-permeter25-316L%20SE.pdf
  OK sha=29c05368..a3f0 storlek=332225
[schiedel] GET .../dop-kappe58.pdf
  OK sha=cd5deb46..c822 storlek=131539
```

Manifester: `output/dop/premodul/manifest.csv` (4 rader) + `output/dop/schiedel/manifest.csv` (3 rader).

Utlasning per fil (pypdf) — raknade falt:
```
Premodul 130/130 AIR (sida 1):
  dop_nummer=130-CPR-230201 CE-utf=2023 signerad=13 april 2026 NB=0402
  en_standard=EN 1856-1:2009 temperaturklasser=['T450','T600']
  tryckklass=N1 kondens=D korrosion=Vm G=50/75/100
Premodul 150/150 TL (sida 1):
  dop_nummer=150-CPR-130626 CE-utf=2013 signerad=13 april 2026 NB=0402
  en_standard=EN 1856-1:2009 temperaturklasser=['T450','T600']
  tryckklass=N1 kondens=D korrosion=Vm G=50/100
Premodul 200/200 AIR (sida 1):
  dop_nummer=200-CPR-251001 CE-utf=2025 signerad=13 april 2026 NB=0402
  en_standard=EN 1856-1:2009 temperaturklasser=['T450','T600']
  tryckklass=N1 kondens=D korrosion=Vm G=50/100
Schiedel PERMETER SMOOTH (3 sidor, DoP pa sida 1):
  dop_nummer=030/b-DOP-2024-03-25 tillverkare=Schiedel s.r.o.
  auktoriserad_rep=Schiedel Skorstenssystem AB (Landvetter)
  signerad=Landvetter 01.08.2026 Thomas Winemar NB=0036
  en_standard=EN 1856-1:2009 inner_material=444
  5 beteckningar for DN (130-200):
    Bet.1: T600-N1-D-V2-L99050-G75 (25 mm isolering)
    Bet.2: T450-N1-D-V2-L99050-G60 (25 mm isolering)
    Bet.3: T450-N1-D-V2-L99050-G50 (25 mm isolering)
    Bet.4: T600-N1-D-V2-L99050-G25 (50 mm isolering) [ny]
    Bet.5: T600-N1-D-V2-L99050-G75 (50 mm isolering) [ny]
Schiedel PERMETER25-316L (3 sidor, DoP pa sida 1):
  dop_nummer=009-DOP-2018-06-04 (No. — engelskt format)
  inner_material=316L NB=0036 en_standard=EN 1856-1:2009
  7 beteckningar (DN 80-700, T200-T600, V2/V3, G eller O00)
Schiedel ISOKERN Kappa58 (1 sida):
  dop_nummer=DK 004DoP18092023 en_standard=EN 12446:2011-06
  blockskorsten (ytter mantel for ISOKERN) — utanfor Permeter-scope
Premodul Flexibelt anslutningsror (1 sida):
  dop_nummer=Flex-CPR-131009-SE-1 en_standard=EN 1856-2:2010
  insatsror (G, N1, Vm-L50 2x010, T600) — ej systemskorsten
```

OCR: inga PDF:er saknade textlager, pypdf extraherade all text.

## WY — dry-run-lista, avslut
Status: OK

Dry-run `scripts/data/dryrun_485.py` las 7 PDF:er, matchade mot register:
```
register-skorstenar: 14
skrev output/dop/dryrun_485.csv med 23 rader
sammanfattning: {'ny': 7, 'oforandrad': 3, 'uppdaterad': 5, 'konflikt': 6, 'utanfor_scope': 2, 'osaker': 0}
skrev output/dop/dryrun_485.md
```

Falt per rad: `atgard, anledning, varumarke, modell, typ, en_standard, rokror_diameter_mm, temperaturklasser, tryckklass, kondens, korrosion, dop_nummer, tillverkare_dop, auktoriserad_rep, notified_body, ce_ar, signering_datum, signering_ort, inner_material, typbeteckning, kalla_pdf, kalla_sida, sha256, bef_id, diffar`.

Fordelning:
- **oforandrad (3):** Premodul 130/150/200 — dop_nummer + T-klasser + rokror matchar register exakt.
- **uppdatera:en_standard (5):** Schiedel PERMETER SMOOTH 130/150/160/180/200 — register `'EN 1856-1'` vs ny PDF `'EN 1856-1:2009'`. Dop-nr `030/b-DOP-2024-03-25` oforandrat men signering ar nu `01.08.2026` (Landvetter), PDF har 5 beteckningar (bet. 4-5 med 50 mm isolering + G25/G75 — nya alternativ).
- **ny (7):** Schiedel PERMETER 25-316L — ny produktlinje (316L inner, DN 80-700), dop_nummer `009-DOP-2018-06-04`, 7 beteckningar. Ej i register.
- **konflikt (6):** Schiedel PERMETER SMOOTH AIR 120-200 — registerrader har DoP `034/b-DOP-2024-03-25` men ingen SMOOTH AIR-DoP pa den anvisade URL:en (`?snippet-id=3608` listar bara SMOOTH, PERMETER 25 och ISOKERN). Kalla ohamtad.
- **utanfor_scope (2):** Premodul flex-anslutningsror (EN 1856-2 insatsror) + Schiedel ISOKERN Kappa58 (blockskorsten).

Registerrader med `bef_id` kopplade dar motsvarighet finns. Inget skrivs till Neon.

Commit + push:
```
7eed67b 485: dry-run av Premodul- och Schiedel-skorstens-DoP (ingen DB-skrivning)
27381d3 485: dry-run — fanga PERMETER 25 DoP-nr (No. vs Nr.) och Bet. 5 (O00)
```

STATUS.md: 19818 B (< 20000). Nytt 485-stycke overst. Session 482 flyttad till `docs/status_arkiv.md` overst.

`scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`scripts/granska.py --session 485 --bas 93cbba42f794b3f73adcefe46280f5ebd9d5d15d`:
```
SKREV /Users/max/StartKlart/output/granskning/485.md
```
Granskningen har 2 fallna kommandon i loggen (fore commit): `ls scripts/data/` (mappen fanns inte an) och ett `python3 -c` dar jag angav fel filnamn i forsta forsoket. Inga produktionskommandon, inga pytest-korningar (sviten forbjuden).

granska

## Forslag

1. **Uppdatera de 5 Schiedel SMOOTH-raderna till `en_standard='EN 1856-1:2009'`** — den enda skillnaden mellan register och den nya DoP:en. Samtidigt kan `kalla_falt.en_standard`-radraden och `dokument.sha256` pekas om till `3411b2de..26ee` (2026-08-01-utgavan) om Max godtar.
2. **Hamta PERMETER SMOOTH AIR DoP separat** — DoP 034/b-DOP-2024-03-25 (sex registerrader) ligger inte pa `?snippet-id=3608`. Skicka med ratt URL i spec 486, alternativt lat ett skript falla tillbaka pa huvudsidan `/se/for-professionella/downloads`.
3. **PERMETER 25-316L** — bred produktlinje (DN 80-700, 7 beteckningar). Besluta scope innan registrering: vilka DN-storlekar + vilken beteckning (1/2/3/4/6/7, inte 5 som ar T200 = engangsrok) som Max vill saljas via pilotflodet.
4. **Bet. 4 och 5 i nya PERMETER SMOOTH 2026-08-01** ar nya alternativ (50 mm isolering + G25/G75 — kortare avstand till brannbart). Besluta om befintliga SMOOTH-rader ska uppdateras eller om de nya varianterna ska bli separata soknamn.
5. **Premodul: DoP-nr oforandrade men signeringsdatum 2026-04-13 ar nytt.** Ingen fakta-andring, men om `dokument.sha256` for Premodul-DoP:erna var lagrade mot aldre PDF-byte ar de nu reviderade. Jamfor sha256 fore apply.

## HEAD
```
HEAD lokalt:    27381d3d8ad87eb9ea3e87cc6bd97fca6eb84b91
origin/main:    27381d3d8ad87eb9ea3e87cc6bd97fca6eb84b91
VPS:            ej kontrollerad
```
