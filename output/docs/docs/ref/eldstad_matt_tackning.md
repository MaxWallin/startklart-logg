# Eldstadens mått — täckning i registret

Status 2026-10-18 (session 188). Underlag: 269 verifierade eldstäder
(samma urval som listan i steg 2 — `typ='eldstad'` och
`status='verifierad'` och inte `specs ? 'dold'`). Skriptet
`scripts/eldstad_matt_tackning.py` är läs-bara och hämtar siffrorna
direkt ur Neon.

## Täckning per specs-nyckel

Sortering efter andel. Räknat som nycklar med värde `IS NOT NULL` och
inte tom sträng.

| Nyckel | N | Andel | Exempel |
|---|---:|---:|---|
| varumarke | 269 | 100.0 % | Jøtul |
| kalla_falt | 269 | 100.0 % | {"typ": "dop", "modell": "dop", ...} |
| verkningsgrad | 269 | 100.0 % | 0.81 |
| rokgas_temp_c | 269 | 100.0 % | 313 |
| dop_nummer | 269 | 100.0 % | CPR-F130-20102025 |
| en_standarder | 269 | 100.0 % | ["EN 16510-2-1:2022"] |
| effekt_kw | 269 | 100.0 % | 5.5 |
| rokgas_temp_stos_c | 269 | 100.0 % | 313 |
| benamning | 264 | 98.1 % | F 136 |
| vikt_kg | 197 | 73.2 % | 120.0 |
| flaggor | 178 | 66.2 % | [] |
| stos_ytterdiameter_mm | 130 | 48.3 % | 150 |
| manuella_andringar | 108 | 40.1 % | {"vikt_kg_datum": ...} |
| modell_kalla | 100 | 37.2 % | multimodell_dop |
| modell_dop_original | 100 | 37.2 % | F 134, F 136, F 135, F 137 |
| modell_pdf | 87 | 32.3 % | 690 |
| rokgas_temp_nominell_c | 77 | 28.6 % | 267 |
| vikt_kg_kalla | 68 | 25.3 % | {"typ": "produktsida", ...} |
| en_standarder_stod | 12 | 4.5 % | ["EN 16510-1:2022"] |
| anslutning_alternativ | 6 | 2.2 % | [{"ytterdiameter_mm": 125}] |
| serie | 5 | 1.9 % | MyCube |
| soknamn | 2 | 0.7 % | ["Fornax M", "Fornax L"] |

Kolumnen `en_standard` (inte i specs) är satt på 100 % av raderna.
269 av 269 produkter har ett DoP-dokument i tabellen `dokument` (100 %).

## Rimlighet och källa för mått relevanta för kund/montör

| Nyckel | Enhet | N | Min | Median | Max | Utanför rimligt | Källa (specs.kalla_falt) |
|---|---|---:|---:|---:|---:|---|---|
| effekt_kw | kW | 269 | 4 | 5 | 10 | 0 av 269 (rimligt 2-20) | dop=269 |
| verkningsgrad | — | 269 | 0.75 | 0.81 | 0.86 | 0 av 269 (rimligt 0.60-0.95) | dop=269 |
| rokgas_temp_c | °C | 269 | 200 | 314 | 389 | 0 av 269 (rimligt 150-450) | stos=269 |
| vikt_kg | kg | 197 | 65 | 130 | 470 | 0 av 197 (rimligt 30-3000) | katalog=68, aterforsaljare=5 |
| stos_ytterdiameter_mm | mm | 130 | 125 | 150 | 200 | 0 av 130 (rimligt 100-220) | (ingen kalla_falt) |
| rokror_diameter_mm | mm | 0 | — | — | — | — | dop=77 (men värdet lagras ej i specs) |
| avstand_bak_brannbart_cm | cm | 0 | — | — | — | — | (ingen) |
| avstand_sida_brannbart_cm | cm | 0 | — | — | — | — | (ingen) |

CO-utsläpp, partiklar, OGC, NOx, vedlängd, svanenmärkt och Ekodesign
finns inte som specs-nycklar i registret. Avstånd till brännbart och
anslutning topp/bak lagras inte systematiskt (`anslutning_alternativ`
2.2 %). Ingen produkt har värden utanför det rimliga intervallet för de
nycklar som har data.

## Förslag: mått att visa i steg 2 efter modellval

Kriterier: minst 90 % täckning, inga värden utanför rimligt intervall,
värdet kommer ur prestandadeklarationen. Visa raderna i den här
ordningen under modellen; dölj raden om värdet saknas.

1. **Nominell effekt {effekt_kw} kW** — enligt prestandadeklarationen.
2. **Verkningsgrad {verkningsgrad * 100 avrundat} %** — enligt
   prestandadeklarationen.
3. **Rökgastemperatur {rokgas_temp_c} °C** — enligt prestandadeklarationen.
4. **Standard {en_standard}** (t.ex. EN 16510-2-1:2022) — enligt
   prestandadeklarationen.
5. **Prestandadeklaration {dop_nummer}** — ur dokumentet.

Vikt visas inte som förifyllt mått (73 % täckning är under tröskeln);
dagens flöde låter fältet vara redigerbart när registret saknar värdet.
Om en rad saknas skrivs `uppgift saknas` i grå text, eller så döljs
raden helt. Nedan kallraden `enligt prestandadeklarationen` sätts
alltid efter mått 1-4; mått 5 har ingen kallrad.

Ingen kodändring görs i den här sessionen. Implementationen görs vid
en senare session när etiketter och visning är beslutade.
