# 512c — Skorstenslistan ofiltrerad + NVI-DoP i handlingarna

Omkörning av 512b (API-timeout avbröt rapport och commit). Ändringar i arbetskatalogen från 512b granskade mot specen: alla filter på eldstad är borta i server och JS, `status='verifierad'` och `NOT (specs ? 'dold')` är kvar; `sk_produkt_id` är ett nytt valfritt payloadfält som används bara för att välja rätt skorstens-DoP; `has_dop` är informativt. Montörsflödet fungerar utan `sk_produkt_id`.

## NVI-rader i Neon

| id (8) | modell | status | diam mm | dop_nummer | dold | has_dop |
|--------|--------|--------|---------|------------|------|---------|
| 08888f65 | Bastu 3000 | kandidat | None | (saknas) | False | False |
| 5ee195b4 | NVI 2000 T450 | kandidat | None | DOPSE-T450-CPR-265403 | False | False |
| 539c9621 | NVI 2000 T450 Combi | kandidat | None | DOPSE-T450-CPR-265403 (DELAD) | False | False |
| 43cf4789 | NVI 2000 T600 | kandidat | None | (saknas) | False | False |
| 5d2268ef | NVI 3000 T450 | verifierad | 125 | DOPSE-T450-CPR-265403 | False | True |
| d9236cd2 | NVI 3000 T450 Combi | verifierad | 125 | DOPSE-T450-CPR-265403 | False | True |

Kandidater (status != 'verifierad') filtreras bort i `/api/produkter/skorsten/modeller` och når aldrig fronten.

## Varför syns inte NVI 3000 som ny skorsten (före 512b)

Inga filter på eldstad fanns kvar i backend efter session 500 (se `test_api_signatur_har_inga_eldstadsparametrar` + `test_api_sql_filtrerar_bara_pa_typ_status_och_varumarke`). JS i `static/js/eldstad.js` `skVaruChange`/`skLaddaVarumarken` filtrerar inte heller. NVI 3000 T450 + Combi visas i listan oavsett vald eldstad (API och UI identiska för 125 mm, 150 mm, Contura i8). Problemet i produktionen var att när skorstenen valts skickades den aldrig som produkt-id till backend, så zip:en fick ingen skorstens-DoP från R2. 512b införde `sk_produkt_id` i formulär-payloaden så att backend kan välja DoP:en direkt ur `dokument`-tabellen.

## Kodväg för skorstens-DoP i zip:en

- Formulärfält `eld-sk-produkt-id` sätts i `skModChange` (`static/js/eldstad.js:3692`) och rensas i `skRensa` (`static/js/eldstad.js:3749`).
- Båda generate-flödena skickar `sk_produkt_id` till backend (`static/js/eldstad.js:1959, 2746`).
- Backend `api_generate_eldstad` tar `sk_produkt_id` (`startklart/routes/eldstad.py:497`) och, när rökkanal ≠ befintlig, slår upp produkten och hämtar DoP via `dokument.storage_key` från R2 (`startklart/routes/eldstad.py:696-740`).
- DoP-bytes läggs sedan i zip:en i den gemensamma koden för handlingspaket.

## Testresultat

| Svit | KUNDFLODE | Passed | Failed | Not |
|------|-----------|--------|--------|-----|
| test_skorstenar_ofiltrerade_500 + test_skorstenslista_ofiltrerad_512 | 1 | 21 | 0 | serverkoppling krävs |
| test_frontend_kontrakt + test_docs_storlek + test_kundflode* + test_handlingar_spinner_kundflode_186 | 1 | 38 | 0 | |
| test_skorsten_nock_475 | 1 | 3 | 0 | KUNDFLODE=1 enligt commit 475 |
| test_skorsten_sida_484 + test_rattning_425 + test_frontend_klick + test_nummerfalt_347 + test_frontend_eldstad_behavior + test_steg1_353 | 0 (montörsläge) | 67 | 0 | |

## E2E lokalt (localhost) — alla pilotkommuner × båda NVI 3000-modeller × båda lägen

Kommando: `LAGE=montor|kundflode E2E_OUT_ROOT=output/korningar/512c/e2e python3 scripts/e2e_512b_nvi_dop.py`.

| läge | ANTAL | MED_DOP | SHA_LIKA |
|------|-------|---------|----------|
| montor | 10 | 10 | 10 |
| kundflode | 10 | 10 | 10 |

Alla kombinationer: filen `*_Prestandadeklaration_skorsten.pdf` finns i zip:en, sha256 = `dokument.sha256`, synlig i kundguidens uppladdningstabell (`guide_har=True`) och inget "Prestandadeklaration skorsten saknas" på resultatsidan (`resultat_har=True`). Resultat-JSON: `output/korningar/512c/e2e/resultat_montor.json`, `resultat_kundflode.json`.

Nyckelord: ofiltrerad.
