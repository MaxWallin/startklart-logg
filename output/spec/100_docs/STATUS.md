# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-10-07 (session 99)

> Arkiv: [docs/status_arkiv_75_97b.md](docs/status_arkiv_75_97b.md) (session 75–97b), [docs/status_arkiv.md](docs/status_arkiv.md) (äldre)

## Nästa

1. **Pilotstart** med två firmor, en i Täby och en i Norrtälje. Piloten är gratis och StartKlart är inte ombud.
2. **Skarp körning i produktion** finns för Täby (session 96) och Norrtälje (session 99). Saknas för Vallentuna, Danderyd och Österåker.
3. **Utgåvans nummer** saknas för 43 rader från Jøtul (parsern läser inte formatet), 7 rader från Contura (i8 B, i8 Cosi, i8 Cosi Low, i8 FS, i8 FS L, i8 FS R, i8 W) och 2 rader som delar `C810-CPR-251015` (810 och 810 Classic).
4. **Vägar i situationsplanen** från NVDB (Trafikverket), om de behövs. OpenStreetMap får inte användas.

## Kända rester

- Nedladdningslänken (reservvägen när mejlet blir större än 4,8 MB) är aldrig testad skarpt.
- `/villkor` är ett utkast som en jurist bör läsa.
- Vikt saknas för 73 verifierade eldstäder. De räknas som tunga, så konstruktionshandling begärs. 13 föreslagna vikter är osäkra eller fel (session 77).
- Tidslinjens fjärde punkt i kundguiden heter 'Slutbesked ansökan'. 'Sotarens kontroll' kan vara tydligare.
- När övergångstiden från EN 13229 till EN 16510 slutar i EU är inte bekräftat.
- Första fastighetssökningen i en kommun efter en deploy kan ta över en minut (session 99, Norrtälje).
- På servern ligger `docker-compose.yml`, `docker-compose.override.yml` och `gallra_cron.sh` utanför git.
- Hooken läser gamla rapportrader om en session fortsätter i samma fönster. Nytt fönster per prompt.

## ✅ Session 99 (2026-10-07) — Deploy av 136265a, 66 dop_nummer till Contura, skarp Norrtälje-körning

- Q1: HEAD lokalt och origin = `136265a`. Diff `3714356..136265a` för `migrations/`, `requirements.txt`, `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `startklart/config.py`: tomt — ingen ny migration, ingen ny env-variabel. Pytest: **1640 passed, 49 skipped**.
- Q2: Lokal kontroll med `scripts/e2e_prod_99.py q2` (MEJL_AKTIV=1). 0160 LAHÄLL 12:9, Contura i8, invändig, JPEG `output/e2e_98b/webb_0160/fasad_hus.jpg` som fasadritning. Kortet `Skicka till kunden` synligt, märket `5 handlingar klara`, BILAGOR `6 filer • 1,6 MB` före och `6 filer • 1,7 MB` efter förhandsvisning. Zip = 6 medlemmar (kundguide + 1_Situationsplan + 2_Planritning + 3_Fasadritning + 4_Prestandadeklaration_eldstad + 5_Kontrollplan). Inget utskick.
- Q3: VPS före deploy: HEAD = `3714356`, container `startklart-web-1` upp i 4 timmar.
- Q4: `git pull` + `docker compose up -d --build` på VPS. HEAD efter = `136265a`. `/health` 200 första försöket.
- Q5: `/health` = `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`. `migrate.py --dry-run` = `Inga okorda migrationer.` Env-namn (ej värden): `CF_ACCOUNT_ID`, `CF_EMAIL_TOKEN`, `LM_CLIENT_ID`, `LM_CLIENT_SECRET`, `MEJL_AKTIV`, `MEJL_FRAN`, `MEJL_TRANSPORT`, `NEON_DATABASE_URL`, `R2_*`, `STORAGE_BACKEND`, `DOP_JSONL_PATH`, `DOP_PDF_DIR`. Fyra Inter-filer + OFL.txt i containern. `PIL 11.3.0`, `pypdf 6.19.0`. Varumärken: `Contura`, `Jøtul`, `Schiedel`. `/api/mejl/status` = `aktiv: true`. Inga `ERROR`/`Traceback` i senaste 120 loggrader.
- Q6: Kopia `output/e2e_97b/dop_nummer_forslag.csv` → `output/e2e_prod_99/dop_nummer_granskad.csv`. Dry-run utan flaggor gav identisk CSV: 66 FORSLAG, alla Contura. SELECT före: 0 av 66 hade `specs.dop_nummer`. `backfill_dop_nummer.py --apply --bekrafta 66` → `Klart: 66 rader uppdaterade.` SELECT efter: 66 av 66 har nummer; Contura i8 EN 16510-2-2:2022 = `Ci8-CPR-251015`. `kontrollera_integritet.py`: `RESULTAT: OK` (17 kontroller).
- Q7: `scripts/e2e_prod_99.py q7` mot `https://startklart.ai`. 0188 MARUM 8:32, Contura i8, invändig, inga uppladdade filer. Kund `Anna Andersson` → `info@startklart.ai`, firma `Testfirma`. Ett utskick. Resultatsidan: `4 handlingar klara`, Observera `Fasadritning saknas — minst 2 fasadritningar (skala 1:100) som visar skorstenens placering och utformning` följt av `Valfritt: Prestandadeklaration skorsten saknas`. DoP-rad: `Contura i8 · EN 16510 · 2025-10-15`. BILAGOR `5 filer • 1,2 MB` före och efter. Svar: `kopia_status=skickad`, 5 bilagor, `message_id=<bI3LkoCSMGKtabJPCU1W3tJ6iH1eeDAemIxj@startklart.ai>`, inga varningar. mejl_utskick senaste rad: `status=skickad`, 5 bilagor, `in***@startklart.ai`, `run_id=eldstad_norrtalje_marum_8_32_8defd7b7`. Zip = 5 medlemmar (1 257 509 B).
- Q8: STATUS.md + CLAUDE.md uppdaterade, commit + push + VPS pull (ingen ombyggnad), `spegla_docs.py` kört.

**Känd rest:** Inget krav på åtgärd i session 99.

**Tester:** 1640 passed, 49 skipped (lokalt, före deploy).

---

## ✅ Session 98b (2026-10-07) — Bild som fasadritning, resultatsidans uppladdade handlingar, hook mot frågor, spegling

- M1: Baslinje. HEAD lokalt och origin = `0f43b80`. Pytest: 1613 passed, 48 skipped.
- M2: `_bild_till_pdf_bytes` i `routes/eldstad.py` konverterar uppladdade PNG/JPEG fasadritningar till A4-PDF med 10 mm marginal; EXIF-rotation via `ImageOps.exif_transpose`; nerskalning till max 2000 px på längsta sidan. Filer sparas som `fasadritning_N.pdf` oavsett om kunden laddade upp bild eller PDF. 3 nya tester (`tests/test_fasad_bild_pdf.py`).
- M3: Fältet `foton` i `/api/generate/eldstad` valideras nu med `validera_uppladdning(..., ['png','jpeg'])` innan EXIF-strip och disk-skrivning. PDF som foto → 400. 2 nya tester.
- M4: `static/js/eldstad.js` renderar uppladdade fasadritningar som genererade handlingar: `Fasadritning` när en, `Fasadritning 1`/`Fasadritning 2` när flera, grön bock + PDF-knapp. Playwright-test läser radernas text från DOM.
- M5: `saknade_handlingar()` i `startklart/mejl/upload.py` returnerar nu rader i samma ordning som mejlets `saknas`-rader. För 0117 invändig: `Fasadritning saknas` kommer före `Prestandadeklaration skorsten saknas`. 16 nya tester (5 kommuner × 3 rökkanaltyper + 0117-regression).
- M6: Nytt avsnitt `## Sessionens slut` i CLAUDE.md. Stop-hooken kontrollerar att avslutsrapporten och senare assistent-turer inte har rader som slutar med `?` utanför kodblock. Nytt skript `scripts/spegla_docs.py` kopierar fast lista till `output/docs/` + `git_log.txt`.
- M7: Webbflöde för 0160 LAHÄLL 12:9 med 4000×3000 JPEG + PDF som fasadritningar → resultatsida visar `Fasadritning 1`/`Fasadritning 2`, zip har båda, fasad_1.pdf är A4 1 sida. Curl för 5 kommuner → 5/5 OK. 0117 börjar med `Fasadritning saknas`.
- M8: Pytest full svit: 1688 passed, 1 skipped. pilotklart 5/5. sok_personnummer: inga träffar. kontrollera_integritet: OK.
- M9: Kod + push, docs + push, spegling. Ingen deploy.

**Tester:** 1688 passed, 1 skipped. +28 nya tester.

---

## ✅ Session 98 (2026-10-07) — Filvalidering, pilotklart zip-koll, Observera-ordning

- L1: Baslinje. HEAD lokalt och origin = `4ee0d93`. Pytest: 1577 passed, 48 skipped (46 s).
- L2: `startklart/rules/uppladdning.py:validera_uppladdning` kallas för alla fyra filfält (dop_eldstad, dop_skorsten, fasadritning, konstruktionshandling) i `routes/eldstad.py` INNAN disk skrivs. Krav: ≥1000 bytes, PDF börjar med `%PDF` + öppnas av pypdf + ≥1 sida + ej krypterad; PNG/JPEG via Pillow + magisk header. 400 med svenskt meddelande utan att skapa ny mapp. Extension kommer från innehåll — PNG uppladdad som `.pdf` sparas som `.png`. 16 nya tester i `tests/test_uppladdning.py`.
- L3: `scripts/pilotklart.py:valider_zip` kontrollerar nu varje zip-medlem (≥1000 bytes + giltig PDF) samt att `zip_count` i svar matchar antal medlemmar. 2 nya tester.
- L4: `startklart/rules/observera.py:sortera_observera` placerar krävda-rader först, `Valfritt:`-rader sedan, övriga sist. Stabil ordning inom varje grupp. Fixar session 97b-regressionen (Valfritt låg före Fasadritning i 0160/0162/0188). 18 nya tester (3 enhetstester + 5 kommuner × 3 rökkanaltyper).
- L5: `scripts/e2e_98_webb.py` kör 0160 LAHÄLL 12:9, Contura i8, invändig: först 46-byte fasadritning → `Fel: Fasadritning: filen är för liten eller tom. Välj en annan fil.`; sedan giltig 1-sidig PDF → resultatsidan visar `5 handlingar klara`, `Valfritt: Prestandadeklaration skorsten saknas`, 6 zip-medlemmar. curl-flöde för 5 kommuner via `E2E_OUT_ROOT=output/e2e_98 python3 scripts/e2e_97_curl.py`: alla 5 OK, Observera-ordningen i spec-ordning.
- L6: Pytest full svit med server igång: 1660 passed, 1 skipped (175 s). `pilotklart.py`: 5/5 PASS. `sok_personnummer.py`: inga träffar. `kontrollera_integritet.py`: RESULTAT: OK.
- L7: Commit `1db28a5` + push till `origin/main` OK. STATUS.md + CLAUDE.md i separat commit. Ingen deploy.

**Tester:** 1660 passed, 1 skipped. +36 nya tester (uppladdning 16, observera_ordning 18, pilotklart zip 2).

---
