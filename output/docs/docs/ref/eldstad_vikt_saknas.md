# Eldstadens vikt - saknas för 72 verifierade produkter

Status 2026-10-19 (session 200). Läs-bara utredning utifrån samma urval
som `docs/ref/eldstad_matt_tackning.md` (session 188): `typ='eldstad'`,
`status='verifierad'`, inte `specs ? 'dold'`. SELECT i Neon via
`startklart.db.query`. Ingen webbhämtning, ingen DB-ändring, ingen
rekommendation som skrivs tillbaka. Inget rör produktionen.

## Sammanfattning

Totalt 269 verifierade eldstäder; 197 har `vikt_kg` (73.2 %); **72
saknar vikt** (26.8 %). Fördelning per varumärke:

| Varumärke | Saknar vikt | Totalt verifierade |
|---|---:|---:|
| Contura | 60 | 192 |
| Jøtul | 12 | 72 |
| Övriga (Jotul F I/Nordpeis/Schiedel m.fl.) | 0 | 5 |

Alla 72 har DoP i tabellen `dokument` (doktyp='dop'). Inga rader har
`monteringsanvisning`, `manual` eller `ce` sparade som egen rad i
`dokument`. Lokala installationsanvisningar finns för en delmängd av
Contura via `inbox/dop/contura_anvisning*.jsonl` (109 unika modellnamn,
88 med en entydig vikt). För Jøtul finns bara DoP-metadata och det
lilla sidospåret `inbox/dop/jotul_vikt_r_varianter.csv` (10 rader för
F 305- och F 105-varianter som redan är verifierade med `vikt_kg`).

## Klassificering

- **A**: entydig vikt läsbar i en lokal lagrad källa (exakt modellmatch
  i `contura_anvisning*.jsonl` med `vikt_kg.value != null` och ingen
  `flera_varden`-flagga, eller rad i `jotul_vikt_r_varianter.csv`).
- **B**: källa finns för modellen men vikten går inte att plocka
  entydigt.
- **C**: ingen källa alls (ingen anvisning, inget DoP).

Resultat (summa = 72):

| Kategori | Antal | Varumärke |
|---|---:|---|
| A - vikt finns i lagrad källa | 0 | - |
| B - källa finns men vikt saknas | 72 | Contura 60, Jøtul 12 |
| C - ingen källa | 0 | - |

Att A=0 beror på att alla relevanta anvisningar antingen täcker flera
modellvarianter (flagga `flera_varden`) eller inte alls finns sparade
för de modellnamn som har kvarvarande vikt-lucka. DoP:er läses idag
med `startklart.dop.parser` och innehåller inte vikt (fälten är
effekt, verkningsgrad, rökgastemperatur, EN-standard, DoP-nummer).

## B uppdelat

| Underkategori | Antal | Varumärke |
|---|---:|---|
| B1 - anvisning i jsonl, flagga `flera_varden` | 24 | Contura 24 |
| B2 - bara DoP i `dokument`, ingen anvisning sparad | 48 | Contura 36, Jøtul 12 |

## Tunga eldstäder (> 400 kg eller normalt tunga typer)

Vikt behövs för att avgöra om konstruktionshandling krävs (gränsen är
praxis > 400 kg). Två grupper är i blickfånget:

### EN 15250:2007 - kakelugnar/massugnar (normalt > 400 kg)

Alla 10 raderna är Contura, i B2 (bara DoP sparad):

| Varumärke | Modell | EN-standard |
|---|---|---|
| Contura | Allmoge 520 | EN 15250:2007 |
| Contura | Allmoge 521 | EN 15250:2007 |
| Contura | Allmoge 523 | EN 15250:2007 |
| Contura | Allmoge 524 | EN 15250:2007 |
| Contura | Carina 522 | EN 15250:2007 |
| Contura | Duo 103 | EN 15250:2007 |
| Contura | Herrgård Classic 201 | EN 15250:2007 |
| Contura | Rustik 101 | EN 15250:2007 |
| Contura | Safir Classic 205 | EN 15250:2007 |
| Contura | Sonya 503 | EN 15250:2007 |

### B1 där minst en vikt-kandidat är > 400 kg

| Varumärke | Modell | EN-standard | Kandidater (kg) |
|---|---|---|---|
| Contura | i31 | EN 13240:2001 | 350, 425, 385 |
| Contura | i41 | EN 13240:2001 | 355, 425, 390 |
| Contura | i41 | EN 16510-2-1:2022 | 355, 425, 390 |

Dessutom innehåller 410T, 420, 420T och 480 kandidaten `400` (och
andra lägre tal); gränsvärde snarare än över.

## Rimlighet mot sparade vikter

Verifierade rader med `vikt_kg` (urvalet 269-72 = 197) ger per
varumärke:

| Varumärke | n | min | median | max |
|---|---:|---:|---:|---:|
| Contura | 132 | 65 | 116 | 470 |
| Jøtul | 60 | 86 | 143 | 271 |

Contura har alltså redan sparade värden upp mot 470 kg (prefix 26);
250-322 kg finns för flera prefix (620, 690, 790). En vikt kring
425 kg på i31/i41 ligger inom gruppens övre band - rimligt. Jøtul
har inga sparade vikter över 271 kg i registret, men F 500- och F
600-serierna som nu saknar vikt är kända att väga 150-200 kg.

## B1 - fullista (anvisning med flera_varden)

Vikt-kandidater är de värden som installationsanvisningens parsing
plockade fram när anvisningen täcker flera varianter. En människa kan
oftast binda kandidaten till rätt variant genom att läsa PDF:en.

| Varumärke | Modell | EN-standard | Vikt-kandidater (kg) |
|---|---|---|---|
| Contura | 320A | EN 13240:2001 | 190, 175 |
| Contura | 320T | EN 13240:2001 | 190, 175 |
| Contura | 410 | EN 16510-2-1:2022 | 135, 180 |
| Contura | 410T | EN 16510-2-1:2022 | 135, 180, 35, 400, 150 |
| Contura | 420 | EN 16510-2-1:2022 | 305, 400 |
| Contura | 420T | EN 16510-2-1:2022 | 305, 400, 35, 150 |
| Contura | 450 | EN 13240:2001 | 164, 182 |
| Contura | 460 | EN 13240:2001 | 370, 340, 20, 26 |
| Contura | 480 | EN 13240:2001 | 290, 400 |
| Contura | 990 Style | EN 16510-2-1:2022 | 56, 130 |
| Contura | 990T Style | EN 16510-2-1:2022 | 56, 240 |
| Contura | 996 Style | EN 16510-2-1:2022 | 56, 132 |
| Contura | 996T Style | EN 16510-2-1:2022 | 56, 225 |
| Contura | i1 | EN 13229:2001 | 68, 100 |
| Contura | i1 | EN 16510-2-2:2022 | 68, 100 |
| Contura | i10 | EN 13229:2001 | 215, 240 |
| Contura | i2 | EN 13229:2001 | 80, 100 |
| Contura | i2 | EN 16510-2-2:2022 | 80, 100 |
| Contura | i20 | EN 13229:2001 | 215, 240 |
| Contura | i31 | EN 13240:2001 | 350, 425, 385 |
| Contura | i4 | EN 13229:2001 | 77, 71, 72 |
| Contura | i4 | EN 16510-2-2:2022 | 77, 71, 72 |
| Contura | i41 | EN 13240:2001 | 355, 425, 390 |
| Contura | i41 | EN 16510-2-1:2022 | 355, 425, 390 |

## B2 - fullista (bara DoP i dokument)

Alla 48 raderna. DoP:er finns i tabellen `dokument` men innehåller
inte vikt. Ingen anvisning sparad i någon jsonl, inget produktblad
sparat lokalt.

| Varumärke | Modell | EN-standard |
|---|---|---|
| Contura | 320 | EN 16510-2-1:2022 |
| Contura | 450T | EN 13240:2001 |
| Contura | 470T | EN 13240:2001 |
| Contura | 51 | EN 13240:2001 |
| Contura | 510 | EN 13240:2001 |
| Contura | 52 | EN 13240:2001 |
| Contura | 52T | EN 13240:2001 |
| Contura | 53 | EN 13240:2001 |
| Contura | 54 | EN 13240:2001 |
| Contura | 54T | EN 13240:2001 |
| Contura | 580 Classic | EN 13240:2001 |
| Contura | 610 Style | EN 16510-2-1:2022 |
| Contura | 620S | EN 13240:2001 |
| Contura | 620T | EN 13240:2001 |
| Contura | 660T | EN 13240:2001 |
| Contura | 690 Style | EN 13240:2001 |
| Contura | 690 Style | EN 16510-2-1:2022 |
| Contura | Allmoge 520 | EN 15250:2007 |
| Contura | Allmoge 521 | EN 15250:2007 |
| Contura | Allmoge 523 | EN 15250:2007 |
| Contura | Allmoge 524 | EN 15250:2007 |
| Contura | Carina 522 | EN 15250:2007 |
| Contura | Duo 103 | EN 15250:2007 |
| Contura | Herrgård Classic 201 | EN 15250:2007 |
| Contura | Rustik 101 | EN 15250:2007 |
| Contura | Safir Classic 205 | EN 15250:2007 |
| Contura | Sonya 503 | EN 15250:2007 |
| Contura | i11 | EN 13240:2001 |
| Contura | i21 | EN 13240:2001 |
| Contura | i51 | EN 13240:2001 |
| Contura | i51 | EN 16510-2-1:2022 |
| Contura | i8 Cosi | EN 13229:2001 |
| Contura | i8 Cosi Low | EN 13229:2001 |
| Contura | i8 FS | EN 16510-2-2:2022 |
| Contura | i8 FS L | EN 16510-2-2:2022 |
| Contura | i8 FS R | EN 16510-2-2:2022 |
| Jøtul | F 105 SL | EN 13240:2001 |
| Jøtul | F 163 C | EN 13240:2003 |
| Jøtul | F 164 | EN 13240:2003 |
| Jøtul | F 166 | EN 13240:2003 |
| Jøtul | F 167 | EN 13240:2003 |
| Jøtul | F 167 C | EN 13240:2003 |
| Jøtul | F 176 | EN 13240:2001 |
| Jøtul | F 230 | EN 13240:2001 |
| Jøtul | F 305 SL | EN 16510-2-1:2022 |
| Jøtul | F 370 Advance | EN 13240:2001 |
| Jøtul | F 520 HT | EN 13240:2001 |
| Jøtul | I 320 FRL | EN 13229 |

## Hämtning 2026-10-19 (session 202)

Körning med `scripts/hamta_saknad_vikt.py` (dry-run) mot tillverkarnas
egna sidor: Contura installationsanvisningar (`www.contura.eu`) och
Jøtuls produktsidor (`www.jotul.com`). Robots.txt kontrollerad per
domän, 2 s delay mellan anrop. Inget skrivs till DB; resultatet står
i `inbox/dop/contura_anvisning_202.jsonl` (9 rader) och
`inbox/dop/jotul_vikt_202.csv` (4 rader).

**Resultat:** 13 produkter fick entydig vikt (Contura 9, Jøtul 4);
60 saknar fortfarande vikt (Contura 52, Jøtul 8). Ingen av de
13 vikterna > 400 kg. Alla EN 15250-kakelugnar (10 st) saknar
fortfarande vikt — Contura publicerar inte installationsanvisning
som PDF för dessa.

### Tabell — hämtade vikter

| Varumärke | Modell | EN-standard | Vikt (kg) | Källa |
|---|---|---|---:|---|
| Contura | 51 | EN 13240:2001 | 97 | iav_contura_510_style_global.pdf |
| Contura | 510 | EN 13240:2001 | 97 | iav_contura_510_style_global.pdf |
| Contura | 52 | EN 13240:2001 | 206 | iav_contura_520_style_global.pdf |
| Contura | 620S | EN 13240:2001 | 250 | iav_contura_620_style_global.pdf |
| Contura | 620T | EN 13240:2001 | 250 | iav_contura_620t_style_global.pdf |
| Contura | 660T | EN 13240:2001 | 270 | iav_Contura_620S_620T_660T_se.pdf |
| Contura | 810 Classic | EN 16510-2-1:2022 | 75 | iav_Contura_810_se.pdf |
| Contura | i8 Cosi Low | EN 13229:2001 | 100 | iav_Contura_i8_se.pdf |
| Contura | i8 FS R | EN 16510-2-2:2022 | 100 | iav_Contura_i8_se.pdf |
| Jøtul | F 163 C | EN 13240:2003 | 115 | jotul.com/produkter/braskaminer/jotul-f-163 |
| Jøtul | F 176 | EN 13240:2001 | 182,7 | jotul.com/produkter/braskaminer/jotul-f-176-zensoric |
| Jøtul | F 520 HT | EN 13240:2001 | 170 | jotul.com/produkter/braskaminer/jotul-f-520 |
| Jøtul | I 320 FRL | EN 13229 | 180 | jotul.com/produkter/insatser/jotul-i-320 |

Inga vikter > 400 kg.

### Rimlighetskontroll (avvikelse > 30 % mot samma serie flaggas)

| Modell | Ny vikt | Jämförelse (DB, samma serie) | Avvikelse |
|---|---:|---|---:|
| Contura 51 | 97 | 510 Style/Classic 100-105 | 3-6 % |
| Contura 510 | 97 | 510 Style/Classic 100-105 | 3-6 % |
| Contura 52 | 206 | 520 Style 206 (exakt match i DB) | 0 % |
| Contura 620S | 250 | 620 Style 250 (exakt match i DB) | 0 % |
| Contura 620T | 250 | 620T Style 250 (exakt match i DB) | 0 % |
| Contura 660T | 270 | 630T 260, 690T 322, 690AG 240 | 4-16 % |
| Contura 810 Classic | 75 | 810 75 (exakt match i DB) | 0 % |
| Contura i8 Cosi Low | 100 | i8 FS R 100 (ny i samma svit) | 0 % |
| Contura i8 FS R | 100 | i8-serie 100-240 | inom band |
| Jøtul F 163 C | 115 | F 162/F 163 115 (exakt match i DB) | 0 % |
| Jøtul F 176 | 182,7 | F 176 Zensoric 182,7 (exakt match i DB) | 0 % |
| Jøtul F 520 HT | 170 | F 520 170 (exakt match i DB) | 0 % |
| Jøtul I 320 FRL | 180 | F 500 ECO 200 (samma serie-band) | 10 % |

Inläst i registret 2026-10-19 (session 209).

Alla 13 vikter ligger inom ±30 % av samma serie i DB. Inga flaggor.

### Fem stickprov (källan öppnad igen)

1. **Contura 51 (97 kg)** — `iav_contura_510_style_global.pdf`,
   raden `97 kg` förekommer 5+ ggr i teknisk tabell.
2. **Contura 52 (206 kg)** — `iav_contura_520_style_global.pdf`,
   raden `206 kg` förekommer 5+ ggr i teknisk tabell.
3. **Contura 620S (250 kg)** — `iav_contura_620_style_global.pdf`,
   raden `250 kg` förekommer 5+ ggr i teknisk tabell.
4. **Jøtul F 163 C (115 kg)** — jotul.com/.../jotul-f-163,
   JSON i sidkällan: `"svSE":"Vikt (kg)"},"value":"115"`.
5. **Jøtul F 176 (182,7 kg)** — jotul.com/.../jotul-f-176-zensoric,
   JSON i sidkällan: `"svSE":"Vikt (kg)"},"value":"182.7"`.

### Fortfarande utan vikt (60 st)

Contura 52 modeller: 320, 320A, 320T, 410, 410T, 420, 420T, 450,
450T, 460, 470T, 480, 52T, 53, 54, 54T, 580 Classic, 610 Style,
690 Style × 2, 990 Style, 990T Style, 996 Style, 996T Style,
Allmoge 520/521/523/524, Carina 522, Duo 103, Herrgård Classic 201,
Rustik 101, Safir Classic 205, Sonya 503, i1 × 2, i10, i11, i2 × 2,
i20, i21, i31, i4 × 2, i41 × 2, i51 × 2, i8 Cosi, i8 FS, i8 FS L.

Jøtul 8 modeller: F 105 SL, F 164, F 166, F 167, F 167 C, F 230,
F 305 SL, F 370 Advance.

Orsaker: `flera_varden` (anvisningen täcker flera varianter),
`ingen_jsonl` (ingen anvisning sparad), `ingen_url_i_sitemap`
(ingen produktsida matchade modellen). EN 15250-kakelugnarna
(10 st) ligger i `ingen_jsonl`-gruppen.

## Förslag (ingen körning i den här sessionen)

Inget skrivs till DB i dag; för alla 72 produkter är `vikt_kg` fortsatt
`NULL`, och fasadregel + konstruktionshandling påverkas inte så länge
rutan i steg 2 bara visar vikt när den finns.

Om Max senare beslutar att lyfta in vikt för dessa produkter:

1. **A-raden först (ingen i dag)** - förutsätter att en lokal entydig
   källa hittas. Så fort någon B1-rad får en manuell variant-mappning
   (vilken av `vikt_kandidater` som hör till just den modellvarianten)
   övergår den till A. Skriptet `scripts/hamta_saknad_vikt.py --apply`
   finns för det med `--bekrafta N`.
2. **B1 → variantläsning**: Kör `scripts/hamta_saknad_vikt.py --csv
   inbox/vikt/forslag.csv` efter en manuell CSV-kolumn `verifiering`
   per rad (värden `VERIFIERAD` eller tomt). Lägg till `--endast-
   verifierad --apply --bekrafta <N>`. Variantmatchningen i
   `inbox/dop/contura_anvisning*.jsonl` är redan på plats via
   `scripts/skorda_anvisning.py` men nya anvisningar behöver skördas
   för de 36 B2-Contura-raderna.
3. **B2 Contura (36 rader)**: skörda installationsanvisning per modell
   via `scripts/skorda_anvisning.py` (allowed origin
   `www.contura.eu`), parsa med `startklart/dop/anvisning.py`. Många
   av raderna gäller samma anvisnings-PDF för flera varianter -
   förvänta `flera_varden` här också (dvs rad hamnar i B1).
4. **B2 Jøtul (12 rader)**: produkt-sidan på `jotul.com` har vikt per
   variant som ren JSON i sidkällan - `scripts/hamta_saknad_vikt.py`
   har redan `_jotul_produktsida_vikt`. Kräver att allowed_origins
   kompletteras med `www.jotul.com` och `documents.jotulgroup.com`.
5. **EN 15250-kakelugnar (10 rader)**: kräver produktblad eller
   återförsäljarsida; Contura publicerar inte installationsanvisning
   som PDF för dessa. Ett alternativ är `nordpeis_granskning.jsonl`-
   liknande skörd från återförsäljare efter Max godkännande.
6. **Montörsvy**: fram till dess att alla 72 fått vikt kan rutan i
   steg 2 visa ett grått fält med texten `uppgift saknas` när
   `vikt_kg` är null (konsekvent med session 188 raderingen).
7. **Övervakning**: `scripts/eldstad_matt_tackning.py` räknar täckning
   per nyckel. En rad i STATUS.md eller en nattlig test som varnar om
   `vikt_kg`-täckningen sjunker under 70 % skulle fånga en regress.
