# 693 Plan: 290 kommuner i formularet med niva 1/0 (las-bar session, inget andras)

## Bakgrund
Max godkann 2026-11-29 steg 4 i output/spec/plan_290_kommuner.md: alla 290 kommuner valbara i eldstadsformularet; 120 niva1-kandidater ur 685 far niva 1, ovriga 170 far niva 0 med varning. Idag ar bara 11 pilotkommuner valbara i `eld-kommun`/`rv-kommun` enligt `static/js/kommuner.js:316-317`. Niva lagras i `startklart/data/kommuner/<kod>.json` som topp-falt `"niva": N` (0-3); `_grund.json` har ingen topp-niva. Ingen produktkod laser `profil.niva()` i dag — bara tester (`tests/test_grundprofil_620.py`, `tests/test_skillnadsprofiler_635.py`). PILOTKOMMUNER-listan kommer ur `_pilotkommuner_fran_profiler()` (profiler med `pilot=true`).

## Siffror ur 685-datat (eldstadsspecifik && >=3 av {situationsplan, planritning, fasadritning, prestandadeklaration, kontrollplan})
- Totalt: 290
- niva1_kandidat: 120
- ej-niva1 (niva 0): 170
- 11 pilotkommuner idag: 7 ar niva1_kandidat (0115, 0117, 0123, 0186, 0188, 2321, 2580); 4 ar inte (0160, 0162, 0163, 2380)
- Nya niva 1 (ej-pilot): 113
- Nya niva 0 (ej-pilot): 166

Varning: om niva-tilldelningen gors strikt pa 685-kriteriet skulle 4 nuvarande pilotkommuner degraderas till niva 0 i profilen. Rekommendation: pilot-profilerna behaller sin nuvarande niva (0160/0162 niva 3; 0163/2380 niva 2). Bara de 279 ovriga kommunerna far niva ur 685-datat.

## Minsta andring

### A. Alla 290 valbara i formularet
Problem: `static/js/kommuner.js:316-317` filtrerar `eld-kommun` och `rv-kommun` till `pilotSorted` via `PILOTKOMMUNER.indexOf(k.kod) !== -1`. Server i `startklart/routes/eldstad.py:672,1702` och `startklart/routes/rivning.py:246` svarar 422 om `kommun_kod not in _PILOTKOMMUNER`.

Andring:
1. `static/js/kommuner.js`: byt `eld-kommun: pilotSorted` till `eld-kommun: sorted` (`rv-kommun` berors inte av eldstadsflodet; lat ligga tills rivning ar aktuellt).
2. `startklart/routes/eldstad.py` rad 672 och 1702: ta bort/mjuka upp `if kommun_kod not in _PILOTKOMMUNER: raise HTTPException(422, _PILOT_TEXT)`. Ersatt med profil-lookup: lat `_handling_niva`/`_bygg_fasad_dict` fortsatta fungera pa _grund for kommuner utan profil (fallback finns via `_merge_avvikelser`).

### B. Satt niva 1 for 113 kommuner, niva 0 for 166 kommuner (datadrivet)
Problem: `profil.py` kraver obligatoriska nycklar (`kod`, `namn`, `pilot`, `eldstad`, `byggr`, `_meta`) och att filen finns. `_grund.json` ger grunden om vi gor merge, men `las_profil()` kraver att filen existerar.

Andring (datafil, inte handskrivet):
1. Ny datafil: `startklart/data/kommuner/niva_279.json` med `{kod: niva}` for de 279 icke-pilot-kommunerna. Genereras ur `output/kartlaggning_685/*.json` med samma niva1_kandidat-kriterium som `scripts/skordare_290/_290_rapport_lib.py:52-65`. Skript: `scripts/bygg_niva_279.py` (las-skript, skriver bara datafilen).
2. Alternativ (renare): skapa en minimal profil per kommun (`<kod>.json`) med `{"kod": "<kod>", "namn": "...", "pilot": false, "niva": 0|1, "eldstad": {}, "byggr": "_grund.json", "_meta": {"datum": "...", "kalla": "693 niva ur 685-kriterium"}}`. Da fungerar `las_profil()` som idag och niva lagras per kommun. Men kommuner utan skarp kartlaggning far tomma avvikelser och arver _grund.

Rekommendation: Alternativ 2 (en profil per kommun) — undviker en parallell datastruktur, `profil.niva()` fungerar redan som API.

### C. Varningstext per niva i formular och PDF-forsattsblad
Problem: inget nuvarande UI-element visar niva-varning; inget "forsattsblad" i eldstadens PDF-stack. Fasadritningen har ett forstasida-blad (`startklart/generators/fasadritning.py`), men hela paketet har inget samlat forsattsblad.

Andring:
1. `static/js/eldstad.js` efter kommunval (ca rad 85, dar PILOTKOMMUNER-kontrollen idag sitter): hamta `profil.niva(kod)` via en ny GET-endpoint `/api/actions/kommunkrav/<kod>` (finns redan — utoka returen med `niva`). Rendera en platshallare i DOM:
   - niva 0: `VARNING_NIVA_0 = "<Max valjer>"`
   - niva 1: `VARNING_NIVA_1 = "<Max valjer>"`
   - niva 2-3: ingen varning (enligt plan_290_kommuner.md steg 4)
2. Kundguide (`startklart/generators/kundguide_layout.py` far EJ andras av Claude Code — Max andrar) och mejltexten `startklart/mejl/upload.py`: niva-varning laggs i en separat text-modul `startklart/mejl/niva_varning.py` med `varning_for(niva) -> str`, som `upload.py` kan konkatenera i mejl/guide-texten (undviker att rora layouten).
3. PDF-forsattsblad: lagg till en ny sida forst i zip-paketet eller i Kontrollplan-PDF:n — enklast: ingen separat PDF; varningen upp i mejlet och resultatsidan. (Kraver Max godkann for PDF-forsattsblad eftersom filnamnsregeln (`1_Situationsplan.pdf` osv.) inte tar hoyd for forsattsblad.)

Platshallare i koden: literalstrangar `VARNING_NIVA_0` / `VARNING_NIVA_1` i `startklart/mejl/niva_varning.py`. Max fyller i exakt text.

### D. Tester som paverkas (inget andras i den har sessionen)
Lista over tester som idag har hardkodade pilot-forvantningar och maste uppdateras:
- `tests/test_pilotkommuner_180.py:17,65,68,76,78,92-124` — `_PILOT_NAMN` lista, `test_generate_0180_ger_422` forvantar 422 for Stockholm.
- `tests/test_rivning_pilot_223.py:24,52` — `sorted(PILOTKOMMUNER) == [11 koder]`.
- `tests/test_kommunprofil_571.py:76-77` — `list(PILOTKOMMUNER) == [11 koder]` + PILOTKOMMUNER_TEXT ordagrant.
- `tests/test_pilotkontroll_657.py:17` — `assert len(profil_kommuner()) >= 11` — pass fortfarande men bor skrivas om till ">= 290" eller tas bort.
- `tests/test_fasad_niva.py` — bygger pa pilotkommuner idag; kan behova utokas.

Nya tester som behovs:
- Test att alla 290 kommuner ar valbara i `eld-kommun` (playwright, parallellt med test_pilotkommuner_180).
- Test att `profil.niva(kod)` returnerar 1 for de 113 och 0 for de 166.
- Test att niva-varningen renderas pa resultatsidan, i mejlet och i guiden lika (samma funktion — matcha regeln "Saknade handlingar kommer ur `saknade_handlingar` och star lika").

### E. Risker
1. **Pilot-downgrade**: strikt 685-kriterium skulle degradera 0160, 0162, 0163, 2380. Fix: pilotprofilerna rors inte; bara ovriga 279 far niva ur 685.
2. **Pilotsparr/tak/larm**: `TAK_KOMMUNER_PER_DYGN=12`, `LARM_KOMMUNER_PER_DYGN=6` ligger kvar — en kompromitterad pilotkod kan nu prova 290 kommuner, men larmar redan vid 6. Ingen andring behovs; dok "fler kommuner valbara" i larmbilagan.
3. **Kundflode**: idag styrs pilotkod-cookien oberoende av kommunval. Niva 0-kommuner far samma paket som pilotkommuner (via _grund) — kan oka reklamationsrisk. Varningen i formularet och mejlet maste vara tydlig: "Kommunens krav ej verifierade".
4. **ByggR-e-tjanstlank**: `_bygg_fasad_dict`, `fasadritning_niva_per_rokkanal` och `/api/actions/kommunkrav/<kod>` returnerar data ur kommunprofilen. For kommuner som bara arver _grund kan e-tjanstlank saknas; kontrollera att resultatsidan inte visar 404. 290 nya `<kod>.json`-profiler med `byggr=_grund.json` (eller eget) loser detta.
5. **E2E/Playwright**: `tests/test_pilotkommuner_180.py` byter forvantning; ingen regress av pilotflodet om pilotprofilerna behaller sin niva. `scripts.pilotklart` redan laser alla profiler.
6. **Dockerignore**: ny `startklart/data/kommuner/`-innehall maste komma med i imagen — redan inkluderat (`startklart/data/` kopieras).

### F. Storlek och sessionsuppdelning
Forslag pa uppdelning:
1. Session N1: Bygg 279 nya kommunprofiler ur 685 + _grund. Lagg till `niva` ur niva1_kandidat-kriteriet. Uppdatera `tests/test_kommunprofil_571.py` och `tests/test_rivning_pilot_223.py` om de laser PILOTKOMMUNER-innehall. Ingen UI-andring an. **Deploy kraver Max godkann.**
2. Session N2: Server — ta bort/mjuka PILOTKOMMUNER-check i `startklart/routes/eldstad.py:672,1702`. Behall rivning som pilot-only. Utoka `/api/actions/kommunkrav/<kod>` med `niva`. Uppdatera `tests/test_pilotkommuner_180.py`. **Deploy kraver Max godkann.**
3. Session N3: Frontend — byt `eld-kommun: pilotSorted` till `sorted`. Rendera VARNING_NIVA_0/1 i formularet. Lagg nivavarning i `startklart/mejl/niva_varning.py` + anropspunkter i `upload.py`. **Deploy kraver Max godkann.**
4. Session N4: Vartext fran Max — fyll i text i `VARNING_NIVA_0`, `VARNING_NIVA_1`. Uppdatera svenska translations i playwright-testet. **Deploy kraver Max godkann.**
5. Session N5 (valfritt): PDF-forsattsblad om Max vill ha en PDF-varning utover guide/mejl — kraver andring i filnamnsregeln och kundguide_layout (Max andrar i chatten + cp).

Uppskattad total storlek: ~500 rader data (279 x ~15 rader JSON = 4000 rader JSON), ~50 rader server-andring, ~80 rader frontend-andring, ~100 rader tester. Alla andringar underordnas Maxs godkann per session.

## Oppet for Max
- Exakt text i VARNING_NIVA_0 och VARNING_NIVA_1.
- Rivningsflodet — kvar som pilot-only tills vidare?
- PDF-forsattsblad eller rackligt med mejl+guide?
- Vill vi hoja `TAK_KOMMUNER_PER_DYGN`/`LARM_KOMMUNER_PER_DYGN` eller halla kvar 12/6?
- 4 pilotkommuner (0160/0162/0163/2380) som INTE klarar 685-niva1-kriteriet: bekrafta att de behaller sin nivaering (ingen 685-downgrade).
