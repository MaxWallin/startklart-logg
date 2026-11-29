# AVSLUTSRAPPORT Session 406

## LD — baslinje och källfiler

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
Already on 'main'
Already up to date.
c038659ae3d7b93d893dab50652b0c626dc720a2
c038659ae3d7b93d893dab50652b0c626dc720a2
```

```
BASLINJE anvander HEAD c038659ae3d7b93d893dab50652b0c626dc720a2
BASLINJE OK
```

```
docs/regler/
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorstenshojd_nvi3000.md
```

Status: OK — BASLINJE OK; HEAD = origin/main = c038659; 2 md + 2 jpg kopierade till docs/regler/.

## LE — regelregister

```
tests/test_regelregister.py::test_data_regler_finns PASSED               [ 14%]
tests/test_regelregister.py::test_regel_schema[kontrollplan_eldstad.json] PASSED [ 28%]
tests/test_regelregister.py::test_id_matchar_filnamn[kontrollplan_eldstad.json] PASSED [ 42%]
tests/test_regelregister.py::test_dokument_och_foton_finns[kontrollplan_eldstad.json] PASSED [ 57%]
tests/test_regelregister.py::test_senast_kontrollerad_inom_183_dagar[kontrollplan_eldstad.json] PASSED [ 71%]
tests/test_regelregister.py::test_las_kontrollplan_eldstad PASSED        [ 85%]
tests/test_regelregister.py::test_alla_returnerar_lista PASSED           [100%]
============================== 7 passed in 0.16s ===============================
```

Status: OK — `data/regler/kontrollplan_eldstad.json` (facit, 7 rader, BSF-tryckfelet rättat till BFS), `startklart/regelregister.py` med las/alla och full validering; 7 tester gröna.

## LF — kontrollplanen

```
0
```

grep BBR i generatorn = 0 träffar.

Riktig rutt (0160 LAHÄLL 12:9, Contura 510 Style, befintlig):

```
status: 200
zip: eldstad_taby_lahall_12_9_0ad80cff/taby_lahall_12_9_eldstad.zip
zip_filer: None
zip_path: /Users/max/StartKlart/startklart/output/eldstad_taby_lahall_12_9_0ad80cff/taby_lahall_12_9_eldstad.zip finns: True
innehall: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
kontrollplan: ['4_Kontrollplan.pdf']
```

Facit-tester (unit + integration):

```
tests/test_kontrollplan_facit_406.py::test_kontrollplan_facit[befintlig] PASSED [ 25%]
tests/test_kontrollplan_facit_406.py::test_kontrollplan_facit[invandig] PASSED [ 50%]
tests/test_kontrollplan_facit_406.py::test_kontrollplan_facit[utanpaliggande] PASSED [ 75%]
tests/test_kontrollplan_facit_406.py::test_kontrollplan_pyMuPDF_cellbox PASSED [100%]
======================== 4 passed, 5 warnings in 1.73s =========================
```

Begärd uppsättning (facit + regelregister + bristlista + beteckning + slutbesked + docs_storlek):

```
75 passed in 6.15s
```

Alla filer som grep `kontrollplan` i tests/ visar (593 passed, 28 skipped):

```
593 passed, 28 skipped, 6 warnings in 96.26s (0:01:36)
```

Status: AVVIKELSE — Specen kräver "0 skipped" över hela kontrollplan-gruppen. Fick 0 failed men 28 skipped. Alla 28 skipped är preexisterande Playwright/browser-tester (test_ordning_steg3_284, test_rivning_bedomning_227, test_rivning_fotosteg_230, test_rivning_heltal_snurra_227, test_rivning_materialsteg_237, test_rokror_0188_353, test_rokror_stos150_282, test_raknare_f2) som kräver chromium-channel + lokal server; de har inte orsakats av denna sessions ändringar.

Förväntat: 0 failed, 0 skipped. Fick: 0 failed, 28 skipped (alla pre-existing Playwright).

## LG — bild och avslut

PNG renderad från `4_Kontrollplan.pdf` i produktionszippen (PyMuPDF 150 dpi):

```
pages: 1
rect: Rect(0.0, 0.0, 841.8897705078125, 595.2755737304688)
png saved
```

841.89 × 595.28 pt = A4 liggande. Filen `output/e2e_406/kontrollplan.png`.

**Beskrivning av bilden (det jag ser):**
- Överst: svart rubrik "Kontrollplan gällande Eldstad/rökkanal", under den underrubriken "Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen".
- Två rutor i rad: "Fastighetsbeteckning" (ifylld 'Täby Lahäll 12:9') + "Sökande/byggherre" (tom).
- Tre smalare rutor under: "E-post", "Telefon", "Datum" — alla tomma (kundens namn och e-post lagras aldrig).
- Grå syftesruta: "Syftet med kontrollplanen är att se till att gällande regler och tekniska krav uppfylls. Observera att du ska signera kontrollplanen när arbetet är klart och kontrollerna är utförda."
- Kursiv rad: "En kontrollplan ska utformas med hänsyn till det enskilda projektets förutsättningar."
- Tabellrubrik (sju kolumner): Kontrollen avser | Kontrollant | Kontrollmetod | Kontroll mot (underlag)* | Datum | Signatur | Eventuell anmärkning.
- Sju rader, varje med en kryssruta (kryssad) i vänstermarginalen:
  1. Underlagets bärförmåga och brandmotstånd — Egenkontroll — Okulär/Mätning — BFS 2024:7 4 kap 3 & 13 §
  2. Eldstad, rök- och avgaskanalers utformning och avstånd till brännbara byggnadsdelar. Samt mot sotbrand & matr. beständighet — Egenkontroll — Okulär/Mätning — BFS 2024:7 4 kap 8 & 9 §, 4 kap 19 & 20 §
  3. Skydd mot brandspridning nedåt och antändning av golv, eldstadsplan — Egenkontroll — Okulär/Mätning — BFS 2024:7 4 kap 10 §
  4. Skorstenens utformning. Rök- och avgaskanaler — Egenkontroll — Okulär/Mätning — BFS 2024:7 4 kap 14, 16, 17 & 18 §; BFS 2024:8 9 kap 4 §
  5. Skorstenens rensning & inspektion — Egenkontroll — Okulär/Mätning — BFS 2024:7 4 kap 21 §
  6. Utsläpp av förbränningsgaser till omgivningen — Egenkontroll — Prestandadeklaration — BFS 2024:8 9 kap 3 § — anmärkning "Se inskickad prestandadeklaration"
  7. Godkänt sakkunnighetsintyg (besiktningsprotokoll) från skorstensfejartekniker eller motsvarande, avseende brandskyddskontroll av eldstad eller rökkanal, inkl. tillträdesanordningar på tak — Skorstensfejartekniker — Besiktning — Besiktningsprotokollet ska insändas — anmärkning "Se Besiktningsprotokoll"
- Fotnot i kursiv: "BFS = Boverkets författningssamling. Boverkets nya byggregler finns på Boverkets webbsida."
- Slutbeskedsdel: fetrubrik "Denna del fylls i först när du begär slutbesked", underrubrik "Ansökan om slutbesked", intygandet "Härmed intygas att kontrollpunkterna har utförts och samtliga angivna krav uppfyllts", och tre rutor: "Datum", "Underskrift av byggherre/sökande", "Namnförtydligande byggherre/sökande".
- Sista raden i grå liten text: "Källa: Åkersberga Vedspisars kontrollplan (Boverkets nya byggregler 2025-07-01), kontrollerad 2026-11-05."
- Jag ser ingen klippt text, ingen överlappning, inget utanför cellerna. Alla kolumner håller sin bredd, raderna varierar i höjd efter textmängden (rad 2 och rad 7 flerraders, övriga 1-2 rader). Teckenstorlek 7 pt i tabellen.

**Jämfört med facitfotot (Åkersberga Vedspisar):** Samma rubrik + underrubrik. Samma sju rader i samma ordning med samma rubrik, kontrollant, metod, kontroll mot och samma anmärkningar för rad 6 och 7. Samma fotnot. Samma slutbeskedsdel (rubrik, underrubrik, intygande, tre fält). Facitet har ett Åkersberga-emblem till höger; min PDF har källraden nederst i stället. Facitet har handskrivna ×-markeringar i kryssrutorna; min PDF har tecknade kryss (bock). Facitet är handifyllt (ett riktigt kundexemplar), min är tom mall förutom Fastighetsbeteckning.

docs-commit:

```
[main 80c7e29] 406: regelregister + kontrollplan eldstad enligt facit
 14 files changed, 674 insertions(+), 202 deletions(-)
```

push + spegla + granska:

```
To https://github.com/MaxWallin/StartKlart.git
   c038659..80c7e29  main -> main
```

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/406.md
```

Rapporten även till `output/korningar/406/rapport.md`. VPS: ej kontrollerad. granska.

Status: OK.

## Fallna kommandon (från output/granskning/406.md)

```
2026-11-05T15:20:26Z
2026-11-05T15:20:44Z
2026-11-05T15:24:23Z
2026-11-05T15:24:56Z
2026-11-05T15:25:46Z
2026-11-05T15:26:51Z
2026-11-05T15:27:03Z
2026-11-05T15:27:18Z
2026-11-05T15:30:21Z
2026-11-05T15:31:09Z
2026-11-05T15:31:36Z
2026-11-05T15:32:08Z
2026-11-05T15:32:57Z
2026-11-05T15:33:29Z
```

Alla fallna kommandon var utforskande (grep på filer som inte fanns, HTTP 400 från routen under uppbyggnad av korrekt formulärdata). Rättades genom att följa valideringsfel i tur och ordning tills HTTP 200 nåddes.

## Förslag

1. **NVI 3000 i registret** — lägg nästa regel (`data/regler/skorstenshojd_nvi3000.json`) och flytta `fasadritning.py`:s skorstenshöjd från hårdkodat `1,0 m` till `nvi3000.krav_mynning_m(...)`. Nytta: regeln blir granskbar och spårbar till källan; risk: 14 testfixturer sätter `skorsten_over_nock_m=1.0`, så en session-B-rättning krävs (se 405-resultatfilen).
2. **Månadsvakt för föråldrade regler** — ny LaunchAgent eller `scripts/ko/vakt.py`-krok som månadsvis listar regler med `senast_kontrollerad` < 60 dagar från 183-dagarsgränsen och öppnar en kö-session. Nytta: facit förblir aktuellt automatiskt; risk: fler notis-sessioner, hanterbart.
3. **Playwright-skip i kontrollplan-sviten** — flagga tydligare vilka tester som kräver `--chrome` så att "0 skipped"-krav i prompt är rimligt. Alternativ: samla webbläsartester i egen svit och kräv 0 skipped bara på rena enhetstester. Nytta: rapporten speglar reell status; risk: ytterligare konfiguration.

## HEAD

```
HEAD lokalt:  80c7e299000f45f5105d846882d04e987b83f641
HEAD origin:  80c7e299000f45f5105d846882d04e987b83f641
VPS:          ej kontrollerad
```
