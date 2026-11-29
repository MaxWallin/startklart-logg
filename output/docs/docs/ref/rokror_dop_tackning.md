# Rökrörsdiameter — täckning ur DoP, anvisning och stos (session 204)

## Jøtul via documents.jotulgroup.com (session 232)

Max gav länken `https://documents.jotulgroup.com/documents/B30059881/documents/3151900968/MANUAL_F_100_ECO.2_P00_UK_FR_ES_IT_NL_DE_EN16510.pdf` som ingång. Produktsidorna på `www.jotul.com` innehåller inbäddade direktlänkar till PDF:er på `documents.jotulgroup.com` (scrapades i session 232 från `/products/wood-stoves/<slug>`); 10 unika PDF:er hämtades och cachades under `inbox/dop/jotul/jotulgroup_<sha256[:16]>.pdf`. Varje anrop loggades i `output/korningar/232/anrop.txt` (10 rader, alla status 200). `inbox/dop/jotul/jotulgroup_dokument.csv` (19 rader: `varumarke,serie,url,hittad_via,sha256`) hanteras av `scripts/hamta_jotulgroup_232.py` (nytt skript) och läses av `scripts/hamta_rokror_nobb.py --session 232` tillsammans med `nobb_dokument.csv`.

`scripts/hamta_rokror_nobb.py` utökades i session 232:
- `_ALLOWED_HOSTS` har `documents.jotulgroup.com`.
- `_RE_ROKROR` tar nu `Diameter of the fl ue gas outlet` (engelsk ligatur) och accepterar `*` eller `/\d+` efter mm-värdet (`Røykrørsdimensjon 150* mm`, `… 150/125 mm`).
- `_RE_VAR` har `re.IGNORECASE` och accepterar `/F XXX` som fortsättning (för rubriker som `JØTUL F 200 V2/F 205 V2`).
- `_norm_modell` normaliserar `ECO.N` och `ECON` till `ECO N` (så `F 100 ECO.2 LL` ≈ `F 100 ECO 2 LL`).
- `_matcha_med_variant` jämför skiftlägesoberoende.

**Täckning efter session 232 (ingen inläsning, dry-run):** 40 Jøtul-rader utan rökrörsdiameter → 37 FORSLAG, 2 OSAKER (F 164, F 166), 1 SAKNAS (I 320 FRL). Alla FORSLAG är inom 80–250 mm (ingen `utanfor_80_250`): 4 × 125 mm (F 105-serien, 2 × F 105 B + 2 × F 105 LL har 125; de 4 F 105 R-rader har 125 ur `Røykrørsdimensjon 125 mm` på sida 7), 2 × 144 mm (F 200 V2 + F 205 V2 ur `Røykrørsdimensjon 144 mm` på sida 5), 31 × 150 mm.

| Serie (B-id) | PDF (sha256[:12]) | FORSLAG | OSAKER | SAKNAS |
|---|---|---:|---:|---:|
| F 100 ECO (B30059881) | 07005cde7fcc (UK/EN, Max) | 4 | 0 | 0 |
| F 105 (B30050005) | c9ae4c23b46f (NO/DK) | 8 | 0 | 0 |
| F 130 (B30049160) | c75d6a7d7b52 (NO/DK/SE/FI) | 4 | 0 | 0 |
| F 160 (B30044116) | bf21bd16fb44 (NORDIC F 165/F 167) | 3 | 2 | 0 |
| F 170 Zensoric (B30062948) | 6bc1647de058 (NO) | 5 | 0 | 0 |
| F 200 V2 (B30067015) | 8659ce202815 (EN16510) | 4 | 0 | 0 |
| F 405 (B30067510) | c52c385eca51 (NO/DK/SE/FI) | 1 | 0 | 0 |
| F 500 ECO (B30058691) | 83afead03041 (NO/DK/SE/FI) | 2 | 0 | 0 |
| F 520 (B30049347) | 1fcae3adce40 (Norden) | 2 | 0 | 0 |
| F 620 (B21063456) | e5cd76685aa1 (NO) | 4 | 0 | 0 |
| I 320 FRL | — ingen MANUAL på documents.jotulgroup.com | 0 | 0 | 1 |

**Fem stickprov med källrad ordagrant:**
1. **Jøtul F 100 ECO 2 LL** — UK-manual Max — `Diameter of the fl ue gas outlet 150/125 mm` (sida 5) — dokumentvariant `F 100 ECO.2 LL`
2. **Jøtul F 105 B** — NO/DK-manual — `Røykrørsdimensjon 125 mm` (sida 7) — dokumentvariant `F 105 B`
3. **Jøtul F 134** — Nordic F 130-manual — `d Røykrørsdimensjon 150* mm` (sida 6) — dokumentvariant `F 134`
4. **Jøtul F 171 Zensoric** — NO-manual — `d Røykrørsdimensjon 150 mm` (sida 6) — dokumentvariant `F 171 Zensoric` (på sida 1, versaler)
5. **Jøtul F 200 V2** — EN16510-manual (NO) — `d Røykrørsdimensjon 144 mm` (sida 5) — dokumentvariant `F 200 V2` (ur `JØTUL F 200 V2/F 205 V2` på sida 1)

**OSAKER-rader** (serie i dokumentet men inte den exakta varianten): F 164 (F 160-manualen listar F 162/F 163/F 165/F 167 i rubriktexten; F 164 nämns inte) och F 166 (samma skäl). **SAKNAS**: I 320 FRL — `documents.jotulgroup.com` har bara `DoC_FS_320_EN16510.pdf`, `DoP_FS_320_P00_EN16510_NO.pdf`, `FDV_FS_320.pdf`, `INST_MEASURE_FS_320_FRL_NO_P02.pdf`, `Spare_parts_J_tul_FS_320_FRL.pdf`, `ECO_TABLE_I_320_FS_320_EN16510.pdf` och `DATASHEET_ENERGY_LABEL_I_320_FS_320_10068301-P00_EN16510.pdf` i mappen `B21064806` — ingen fullständig MANUAL finns där. Jøtul publicerar MANUAL_I 320 FRL_P05 på `jotul.de` och `jotul.se` men dessa värdar står utanför tillåtna origins och berörs inte.

**Förslag — session efter 232 (kräver Max `Godkänns`):**
- Skrivning av `specs.rokror_diameter_mm` för de 37 FORSLAG-raderna (`kalla_falt.rokror_diameter_mm = 'jotulgroup_manual'`): 4 × 125 (F 105 B/LL/SL + motsvarande ×2), 2 × 144 (F 200 V2 + F 205 V2 ×2), 31 × 150; `rokror_diameter_mm_kalla` fylls med URL + sida ur `inbox/dop/rokror_232.csv`.
- Komplettering för de 2 OSAKER (F 164, F 166) kräver att F 164/F 166 nämns uttryckligen i Jøtuls egna PDF — i dag ligger de bara med i Energy Label-dokumentet (`ENERGY_LABEL_F_160_P03_EN16510_10052922.pdf`). Avvakta tills Jøtul publicerar en manual som listar dem explicit.
- I 320 FRL (1 rad): hämta MANUAL ur en tillåten källa (ingen är i dag tillgänglig under documents.jotulgroup.com, jotul.com eller intl.jotul.com); alternativt lägg till `jotul.de`/`jotul.se` i allowed origins efter Max OK.

## Jøtul via nobb.no-sök (session 218)

Playwright-sökning (`scripts/sok_nobb_playwright.py`, headless Chromium `channel=chrome`) startades mot `https://www.nobb.no/` för de 40 SAKNAS-raderna efter session 217 (serierna F 100 ECO, F 105, F 134–137, F 164–167, F 170 Zensoric, F 200 V2/F 205 V2, F 405, F 500 ECO, F 520, F 620, I 320 FRL). Första sidladdningen gav status 200; efter Truendo-cookiebannern (`AKSEPTER ALT`) omdirigerades browsern till `https://www.nobb.no/verify` där Cloudflare Turnstile visade rutan `Verifiser at du er et menneske`.

Enligt specen (`Blockeras sökningen (captcha, inloggning, 403): STOPP i KL, redovisa, försök inte kringgå`) avbröts sökningen omedelbart. `output/korningar/218/sidor.txt` har en rad (homepage, status 200). `villkor.png` visar Cloudflare-rutan `Verifiserer …` under cookie-acceptet; `sok_traff.png` visar den fulla checkboxen `Verifiser at du er et menneske`. Ingen rad lades till `inbox/dop/jotul/nobb_dokument.csv` (fortfarande 13 rader, oförändrat sedan session 215).

**`inbox/dop/rokror_218.csv`** innehåller de 40 SAKNAS-raderna oförändrade (0 FORSLAG, 0 OSAKER, 40 SAKNAS). Täckningen är densamma som i session 215/217 (32 FORSLAG + 0 OSAKER + 40 SAKNAS av 72 Jøtul utan rokror).

**Konsekvens:** Playwright-vägen in i nobb.no-produktsöket är stängd av Cloudflare Turnstile. Alternativ som kräver separat beslut av Max: (a) hämta via tillverkarens egna sidor (`jotul.com`, `intl.jotul.com`) där anvisningarna finns utan captcha; (b) manuell nobb-sökning av Max och klistra in GUID:erna i `inbox/dop/jotul/nobb_dokument.csv`; (c) utreda om nobb.no erbjuder ett API eller en betjänad export för installatörer. Dessa 40 rader får inget värde i steg B innan en källa finns.


Inläst i registret 2026-10-19 (session 210): 48 Contura, 150 mm; ytterdiametern används bara som ledtext (Max 2026-10-19).
Inläst i registret 2026-10-20 (session 214): 8 Jøtul F 305, 150 mm (NOBB-anvisning)
Inläst i registret 2026-10-20 (session 225): 24 Jøtul ur rokror_217.csv (22 × 150 mm, F 602 ECO 125 mm)
Inläst i registret 2026-10-21 (session 234): 29 Jøtul ur rokror_232.csv (21 × 150 mm, F 105-serien 125 mm); undantagna F 100 ECO.2 (150/125) och F 200/205 V2 (144 = stosens innerdiameter)
Inlast i registret 2026-10-27 (session 296): 11 Jotul 150 mm enligt tillverkarens mejlsvar (inbox/dop/jotul_svar_2026-10-27.md); F 100 ECO.2 valfritt 125/150, 150 forifyllt.
Inlast i registret 2026-11-04 (session 386): 124 Contura 150 mm (48 lyfta fran endast ytterdiameter + 76 med stos 150), kalla Contura 2026-11-04 (Max)
Inlast 2026-11-04 (session 392): 37 Contura 150 mm, stos enligt anvisning (session 391), Max fraga 10
Inlast 2026-11-11 (session 490b): DoP Premodul 3 + Schiedel Permeter Smooth 5 + Permeter 25 7 (Bet.5 kandidat) + NVI 3000 2; Smooth AIR 120-200 kandidat (ingen DoP), Max 2026-11-11
Andrat 2026-11-11 (session 490c): Permeter 25 Bet.1-4/6/7 kandidat (rokror_diameter_mm saknas, DoP anger DN 80-300), Max B-490c
Andrat 2026-11-11 (session 490d): NVI 3000 T450 + Combi kandidat (DoP anger ingen innerdiameter), Max B-490d
Andrat 2026-11-11 (session 490f): NVI 3000 T450 + Combi innerdiameter 125 mm ur RISEFR 120-0264, verifierad igen, Max 2026-11-11
Inlast 2026-11-12 (session 507): NVI 2000 T450, T450 Combi, T600, Bastu 3000 som kandidat (DoP ur visaren, ingen innerdiameter), Max 2026-11-12
Andrat 2026-11-13 (session 518): NVI 3000 T450 -> NVI 3000, NVI 3000 T450 Combi -> NVI 3000 Combi (DoP-rubrikerna), Max 2026-11-13

## Rättning (session 217)

Granskningen av `rokror_215.csv` visade två brister som `scripts/hamta_rokror_nobb.py` nu rättar:

1. **Innehållsförteckningsrad som källrad.** De 10 raderna F 370/371/373/377/378 Advance (inkl. HT) hade `kalla_rad = '11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm'`. Pdfplumber extraherar TOC- och brödtextkolumn på samma textrad eftersom texten ligger på samma y-koordinat i tvåkolumnslayouten. `_extrahera` trimmar nu `kalla_rad = line[m.start():].strip()` så den börjar vid regex-träffen. Resultat (session 217): `Røykrørsdimensjon: Ø 150 mm`. Regexen (`_RE_ROKROR`) kräver mm-värde efter nyckelordet, så en ren TOC-rad ger ingen träff och därmed aldrig FORSLAG.
2. **Variantkontroll.** `_extrahera` bygger nu `variant_fynd: dict[variant, (sida, rad)]` genom att iterera raderna på de första 10 sidorna och plocka ut varje `Jøtul <variant>`. Nya helpern `_matcha_med_variant` returnerar FORSLAG endast om varianten (exakt eller som prefix) står i `variant_fynd` och visar sidan + raden. Finns dokumentet men inte varianten → OSAKER med flaggan `variant_ej_i_dokument`. Session 215:s FORSLAG kvarstår (varianter verifierade på sida 1–2 i respektive dokument), men nu syns källan.

**Variantfynd per FORSLAG (ur `rokror_217.csv`, 24 rader; F 305 utgick eftersom de blev inlästa i session 214):**

| Modell | Dok (serie) | Variant hittad | Sida | Rad i dokumentet |
|---|---|---|---:|---|
| F 162 (×2) | F 162 | F 162 | 1 | `Jøtul F 162 Jøtul F 162 C Jøtul F 163 Jøtul F 163 C` |
| F 163 (×2) | F 163 | F 163 | 1 | `Jøtul F 162 Jøtul F 162 C Jøtul F 163 Jøtul F 163 C` |
| F 163 C | F 163 | F 163 C | 1 | `Jøtul F 162 Jøtul F 162 C Jøtul F 163 Jøtul F 163 C` |
| F 230 | F 230 | F 230 | 1 | `Jøtul F 230` |
| F 232 | F 232 | F 232 | 1 | `Jøtul F 232 Jøtul F 233 Jøtul F 234 Jøtul F 235` |
| F 233 | F 233 | F 233 | 1 | `Jøtul F 232 Jøtul F 233 Jøtul F 234 Jøtul F 235` |
| F 370 Advance | F 370 | F 370 Advance | 1 | `Jøtul F 370 Advance` |
| F 371 Advance | F 371 | F 371 Advance | 2 | `Ildstedets modelvarianter Jøtul F 371 Advance, Jøtul F 371 Advance HT` |
| F 371 Advance HT | F 371 | F 371 Advance HT | 2 | `Ildstedets modelvarianter Jøtul F 371 Advance, Jøtul F 371 Advance HT` |
| F 373 Advance | F 373 | F 373 Advance | 2 | `Eldstadens modellvarianter Jøtul F 373 Advance,` |
| F 377 Advance | F 377 | F 377 Advance | 2 | `Tulisijan mallitunnisteet Jøtul F 377 Advance, Jøtul F 377 Advance HT` |
| F 377 Advance HT | F 377 | F 377 Advance HT | 2 | `Tulisijan mallitunnisteet Jøtul F 377 Advance, Jøtul F 377 Advance HT` |
| F 378 Advance | F 378 | F 378 Advance | 2 | `Jøtul F 378 Advance, Jøtul F 378 Advance HT` |
| F 378 Advance HT | F 378 | F 378 Advance HT | 2 | `Jøtul F 378 Advance, Jøtul F 378 Advance HT` |
| F 400 ECO (×2) | F 400 | F 400 (prefix) | 2 | `Ildstedets modellvarianter Jøtul F 400` |
| F 400 ECO SE (×2) | F 400 | F 400 (prefix) | 2 | `Ildstedets modellvarianter Jøtul F 400` |
| F 602 ECO (×2) | F 602 | F 602 (prefix) | 2 | `Ildstedets modellvarianter Jøtul F 602` |
| F373 Advance | F 373 | F 373 Advance | 2 | `Eldstadens modellvarianter Jøtul F 373 Advance,` |
| F377 Advance | F 377 | F 377 Advance | 2 | `Tulisijan mallitunnisteet Jøtul F 377 Advance, Jøtul F 377 Advance HT` |

**Fem stickprov med källrad ordagrant (varav två ur F 370-serien):**

1. **Jøtul F 162** — `Røykrørsdimensjon: Ø150 mm/ Ø150 mm/` (sida 7)
2. **Jøtul F 230** — `Røykrørsdimensjon: Ø 150 mm` (sida 4)
3. **Jøtul F 370 Advance** — `Røykrørsdimensjon: Ø 150 mm` (sida 5)
4. **Jøtul F 371 Advance HT** — `Røykrørsdimensjon: Ø 150 mm` (sida 5)
5. **Jøtul F 602 ECO** — `Røykrørsdimensjon: Ø 125 mm/123 cm2 tverrsnitt` (sida 8)

Körning gjord med `python3 scripts/hamta_rokror_nobb.py --inga-nat` mot befintlig PDF-cache under `inbox/dop/nobb/` (sex PDF:er); flaggan tvingar `_hamta_pdf` att läsa enbart ur cache (ingen `requests.get`-trafik, inga robots-anrop).

## Jøtul resten (session 215)

Manifestet `inbox/dop/jotul/nobb_dokument.csv` utökas med 11 nya NOBB-URL:er (serier F 162, F 163, F 230, F 232, F 233, F 370, F 371, F 373, F 377, F 378, F 400, F 602; de två sista har en rad var; F 162/F 163 pekar på samma PDF, F 230/F 232/F 233 pekar på samma PDF, F 370–F 378 pekar på F 370 Advance-manualen). Kolumnerna är nu `varumarke, serie, nobb_url, kalla_url, hittad_via`. Rokror-utdraget sker i `scripts/hamta_rokror_nobb.py` (dry-run only); utfilen är `inbox/dop/rokror_215.csv`.

**Täckning efter session 215 (ingen inläsning):**

| Serie | DB-rader utan rokror | FORSLAG | OSAKER | SAKNAS |
|-------|---------------------:|--------:|-------:|-------:|
| F 100 ECO | 4 | 0 | 0 | 4 |
| F 105 | 8 | 0 | 0 | 8 |
| F 130 (F 134–137) | 4 | 0 | 0 | 4 |
| F 162 / F 163 | 10 | 5 | 0 | 5 |
| F 170 (Zensoric) | 5 | 0 | 0 | 5 |
| F 200 V2 / F 205 V2 | 4 | 0 | 0 | 4 |
| F 230 / F 232 / F 233 | 3 | 3 | 0 | 0 |
| F 305 (session 212) | 8 | 8 | 0 | 0 |
| F 370 Advance | 10 | 10 | 0 | 0 |
| F 400 ECO / F 405 | 5 | 4 | 0 | 1 |
| F 500 ECO | 2 | 0 | 0 | 2 |
| F 520 | 2 | 0 | 0 | 2 |
| F 602 ECO | 2 | 2 | 0 | 0 |
| F 620 | 4 | 0 | 0 | 4 |
| I 320 FRL | 1 | 0 | 0 | 1 |
| **Totalt** | **72** | **32** | **0** | **40** |

Alla FORSLAG är inom 80–250 mm (ingen `utanfor_80_250`, ingen `serie_konflikt`). F 602 ECO ger 125 mm, resten 150 mm.

**Fem stickprov med källrad (ordagrant ur PDF):**

1. **Jøtul F 162** — NOBB `124094df-29ce-4bbe-bc72-fa25dcc9456c` — `Røykrørsdimensjon: Ø150 mm/ Ø150 mm/` (sida 7) — dokumentvariant `F 162`
2. **Jøtul F 230** — NOBB `ff90fffa-5143-4037-9964-283a2eb1c728` — `Røykrørsdimensjon: Ø 150 mm` (sida 4) — dokumentvariant `F 230`
3. **Jøtul F 371 Advance** — NOBB `90c96ed1-6230-4997-9054-91b1fc69da8d` — `Røykrørsdimensjon: Ø 150 mm` (sida 5) — dokumentvariant `F 371 Advance`
4. **Jøtul F 400 ECO** — NOBB `0ebd6f4a-5480-431c-8acd-a8721bd9830b` — `Røykrørsdimensjon: Ø150 mm/177 cm2 tverrsnitt` (sida 4) — dokumentvariant `F 400`
5. **Jøtul F 602 ECO** — NOBB `c4226d17-c838-4411-9e1a-ca59debafc24` — `Røykrørsdimensjon: Ø 125 mm/123 cm2 tverrsnitt` (sida 8) — dokumentvariant `F 602`

**Förslag — session efter 215 (kräver Max `Godkänns`):**
- Skrivning av `specs.rokror_diameter_mm` för de 32 FORSLAG-raderna (`kalla_falt.rokror_diameter_mm = 'nobb_anvisning'`), samma mönster som session 210; 30 rader till 150 mm och 2 rader (F 602 ECO) till 125 mm.
- Komplettera manifestet med anvisningar för resterande 40 rader (F 100, F 105, F 130, F 164–167, F 170 Zensoric, F 200 V2, F 405, F 500, F 520, F 620, I 320 FRL). Flera av dem har egen NOBB-GUID men saknas i söktjänstens träfflista — kräver djupare sökning (Playwright-sidbesök på nobb.no) eller fetch från jotul.com/intl.jotul.com.

## Jøtul via NOBB (session 212)

Jøtul-DoP:er saknar rökrörsdiameter. Monterings- och bruksanvisningar ligger öppet på NOBB:s CDN (`cdn.byggtjeneste.no/nobb/<GUID>`) och innehåller raden `Røykrørsdimensjon: Ø <N> mm` under avsnitt `2.0 Tekniske data`.

**Hämtning (session 212):** manifest `inbox/dop/jotul/nobb_dokument.csv` har 1 rad för F 305-serien (GUID `19e865ca-1a65-4fc1-b2b6-d685c364017d`). PDF cachas i `inbox/dop/nobb/`. Skript: `scripts/hamta_rokror_nobb.py` (dry-run only; rör aldrig DB). Fem stickprov ur dokumentet — samtliga på sida 8:

1. **Jøtul F 305 B** — `Røykrørsdimensjon: Ø 150 mm` — dokumentmodell `F 305 B`
2. **Jøtul F 305 LL** — `Røykrørsdimensjon: Ø 150 mm` — dokumentmodell `F 305 LL`
3. **Jøtul F 305 SL** — `Røykrørsdimensjon: Ø 150 mm` — dokumentmodell `F 305 SL`
4. **Jøtul F 305 R B** — `Røykrørsdimensjon: Ø 150 mm` — dokumentmodell `F 305 R B`
5. **Jøtul F 305 R SL** — `Røykrørsdimensjon: Ø 150 mm` — dokumentmodell `F 305 R SL`

**Täckning efter session 212 (ingen inläsning):**

| Varumärke | Antal utan rokror | FORSLAG | OSAKER | SAKNAS |
|-----------|------------------:|--------:|-------:|-------:|
| Jøtul     |                72 |       8 |      0 |     64 |

Alla 8 FORSLAG är 150 mm (inom 80–250 mm, inga serie-konflikter).

**Schiedel-utredningen:** de 5 Schiedel-rader som listades i `rokror_204.csv` är alla fristående eldstäder (`typ=eldstad`): Fornax, Mimas 150, Proteus, Sargas 1, Sargas 3 (LAS). Schiedels egna skorstens-/rökkanalsprodukter (PERMETER SMOOTH-serien) är `typ=skorsten` och ligger utanför rokror_204.csv (deras rörstorlek framgår av modellnamnet). För eldstäderna krävs separat utredning — DoP:erna anger inte diametern och tillverkaren levererar inte en monteringsanvisning på NOBB på samma sätt som Jøtul.

**Förslag — session efter 212 (kräver Max `Godkänns`):**
- Skrivning av `specs.rokror_diameter_mm = 150` för de 8 F 305-raderna, samma mönster som session 210 (torrkörning med `--apply --bekrafta 8`, kommentar `kalla_falt.rokror_diameter_mm = 'nobb_anvisning'`, URL + sida i `rokror_diameter_mm_kalla`).
- Komplettera `inbox/dop/jotul/nobb_dokument.csv` med fler Jøtul-serier (F 100, F 162, F 200, F 400, F 500, F 600) genom att manuellt söka produkterna på nobb.no (verify-cookie krävs — kan inte automatiseras i detta skript utan Playwright-sidbesök).



**Sammanfattning:** inga av de 270 verifierade eldstädernas DoP-dokument innehåller rökrörs- eller rökgasstutsens diameter. Värdet går istället att hämta ur Contura-anvisningarna (`inbox/dop/contura_anvisning.jsonl`) och ur `stos_ytterdiameter_mm` på produktraden. Totalt 130 av 270 (48 %) kan förifyllas; alla värden ligger inom 80–250 mm; inga Jøtul- eller Schiedel-produkter har någon källa.

Källdata: `inbox/dop/rokror_204.csv` (en rad per verifierad eldstad med DoP).

## Täckning per varumärke

| Varumärke | Antal | DoP | Anvisning | Stos-ytter | Ingen källa |
|-----------|------:|----:|----------:|-----------:|------------:|
| Contura   |  193  |  0  |    48     |     82     |     63      |
| Jøtul     |   72  |  0  |     0     |      0     |     72      |
| Schiedel  |    5  |  0  |     0     |      0     |      5      |
| **Totalt**| **270**| **0** | **48** | **82**     | **140**     |

## Fördelning av föreslaget värde

- 150 mm — 124 produkter
- 125 mm — 4 produkter
- 200 mm — 2 produkter
- (saknas) — 140 produkter

Alla föreslagna värden ligger inom 80–250 mm. Ingen samma-serie-med-olika-värden-flagga (`specs.serie` finns bara på 5 produkter och ger inga konflikter).

## Flaggor

- `ytter_ar_inte_rorets_innerdiameter` — 82 produkter där förslaget enbart baseras på `stos_ytterdiameter_mm` (yttermått på stosen, inte rörets inre). För dessa krävs manuell koll före steg B.
- `anslutning_alternativ` — 6 produkter (ur `specs.anslutning_alternativ`) där anvisningen beskriver både utvändig och invändig anslutning; förifyllning ska respektera båda alternativen.

## Att DoP:erna saknar diametern

- Jøtul: DoP:en är en formell CE-prestandadeklaration med rökgastemperatur och rökmängd — ingen diameter.
- Contura: DoP:en innehåller temperatur i anslutningsstos men inte diametern.
- Schiedel: 5 skorstensinsatser; DoP:erna anger inga rörstorlekar.

Brett scan över alla 270 DoP:er efter nyckelord (`rökrörsdiameter`, `rörkanaldiameter`, `anslutningsdiameter`, `flue pipe diam`, `Ø NN mm`, m.fl.) med samtidig förekomst av `mm` på raden gav **noll träffar**.

## Tio stickprov

1. **Contura 410** — anvisning — 150 mm — "• Anslutningsstosens diameter är 150 mm utvändigt." — conf 0,9
2. **Contura 420** — anvisning — 150 mm — "• Anslutningsstosens diameter är 150 mm utvändigt." — conf 0,9
3. **Contura 510 Style** — anvisning — 150 mm — "• Anslutningsstosens diameter mäter 150 mm utvändigt." — conf 0,9
4. **Contura 520 Style** — anvisning — 150 mm — "• Anslutningsstosens diameter mäter 150 mm utvändigt." — conf 0,9
5. **Contura 210** — stos-ytter — 125 mm — `stos_ytterdiameter_mm=125` — proxy
6. **Contura 310** — stos-ytter — 150 mm — `stos_ytterdiameter_mm=150` — proxy
7. **Contura 320A** — stos-ytter — 150 mm — `stos_ytterdiameter_mm=150` — proxy
8. **Contura 35** — stos-ytter — 150 mm — `stos_ytterdiameter_mm=150` — proxy
9. **Contura 110** — ingen källa — — (saknas)
10. **Jøtul F 100 ECO 2 LL** — ingen källa — — (saknas)

## Förslag — Steg B (skrivning till Neon, kräver Max `Godkänns`)

- Skriv **inte** till `specs.rokror_diameter_mm` baserat på `stos_ytterdiameter_mm` ensamt. Yttermåttet på stosen är inte rörets innerdiameter.
- Skriv `specs.rokror_diameter_mm` endast för de 48 Contura-produkter där `contura_anvisning.jsonl` har `rokror_diameter_mm.value` (med `kalla_falt.rokror_diameter_mm = 'anvisning'`). Alla är 150 mm.
- Behåll `stos_ytterdiameter_mm` på de 130 produkter där det redan finns — det används redan som hint i steg 2.
- Flagga Jøtul (72) + Schiedel (5) för manuell komplettering: diametern måste hämtas ur monteringsanvisning eller produktdatablad, inte DoP:en.

Specs-nyckel: `rokror_diameter_mm` (int, mm). Spåras i `kalla_falt`.

Rader som skulle skrivas i steg B listas i `inbox/dop/rokror_204.csv` där `kalla = 'anvisning (contura jsonl)'`.

## Förslag — Steg C (frontend)

- Prio 1: om `mod.rokror_diameter_mm` finns → förifyll värdet och visa `Rökrörsdiameter <N> mm (tillverkarens uppgift)` + Justera. Avrundning till segmentknapp: 100/150/200 om värdet är lika; annars `Annat` med värdet.
- Prio 2: om bara `mod.stos_ytterdiameter_mm` finns → visa dagens hint `Anvisningen anger Ø<N> mm utvändigt — ange invändigt mått enligt installationsanvisningen` (ingen förifyllning utöver dagens default 150).
- Prio 3: dagens default 150 kvarstår.
- `anslutning_alternativ` (6 produkter): visa båda alternativen (utvändigt/invändigt) och låt användaren välja.

Segmentknappen förväljs enligt denna avrundningsregel:
- 100 mm → knapp `100`
- 125 mm → knapp `Annat` med värdet 125
- 150 mm → knapp `150`
- 200 mm → knapp `200`
- övriga → knapp `Annat` med värdet
