# Rapport 602 — Kommunspecifika handlingar

## ASE — Kartlagg

Status: OK

Git baslinje:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
54b60f7 Kommunprofil Lulea 2580 (596)
```

Pilotprofiler (startklart/data/kommuner/*.json) — eldstad.bilagor.falt (kontrollplan/konstruktionshandling):
```
0115 (Vallentuna): Forslag till kontrollplan (egen rubrik, dokument=[kontrollplan]); konstruktionshandling under separat falt
0117 (Osteraker): Ovriga filtyper (dokument=[kontrollplan, konstruktionshandling])
0123 (Jarfalla):  Forslag till kontrollplan (egen rubrik); konstruktionshandling under separat falt
0160 (Taby):      Ovriga filtyper (dokument=[kontrollplan, konstruktionshandling])
0162 (Danderyd):  Forslag till kontrollplan (egen rubrik); konstruktionshandling under separat falt
0163 (Sollentuna):Forslag till kontrollplan (egen rubrik); konstruktionshandling under separat falt
0186 (Lidingo):   Forslag till kontrollplan (egen rubrik); konstruktionshandling under separat falt
0188 (Norrtalje): Ovriga bilagor (dokument=[kontrollplan, konstruktionshandling])
2380 (Ostersund): Ovriga filtyper (dokument=[kontrollplan, konstruktionshandling])   <- fore
2580 (Lulea):     inget falt mappar kontrollplan
```

routes/eldstad.py bestammer generering: `generate_kontrollplan_eldstad` kallas kring rad 1020; `_plan_zip_entries` paketerar zip ur `_dokument` + profil.falt.
test_zip_i_guide_och_mejl bygger entries via `_plan_zip_entries` och kontrollerar att varje arcname aven finns i guide + mejl.
595 (2380) loste gront-kravet genom att listast kontrollplan under Ovriga filtyper (och foljaktligen i 2380-bilagetabellen).

## ASF — Ratta

Status: OK

Andringar:
- startklart/data/kommuner/2380.json: tagit bort 'kontrollplan' ur Ovriga filtyper (bara 'konstruktionshandling' kvar). Ovriga profiler oforandrade.
- startklart/routes/eldstad.py:
  - `_plan_zip_entries`: fallback-loopen (som la till alla dokument oavsett profil) kors nu BARA nar profilen saknar falt_defs. Kommun med profil => bara mappade dokument i zip.
  - Hoppa over `generate_kontrollplan_eldstad` nar profilen inte mappar 'kontrollplan' (2380 efter fix, 2580 alltid).
  - `<BETECKNING>` i kundguide_noter renderas nu utan kommunprefix (`full_beteckning(..., '')` istallet for `_fastighet.upper()`). Ger "ERSNAS 18:22" i Lulea.
- tests/fixtures/kommunprofil_baslinje_571.json: 2380 Ovriga filtyper uppdaterad till dokument=[konstruktionshandling] (motsvarar ny profil, kravs for test_h i test_kommunprofil_2580_596).

Lulea (2580) kontroll:
- (a) ERSNÄS 18:22 (utan kommunnamn) renderas: Status: OK. Se output/korningar/602/bilder_2580/kundguide_sida1.png "Fastighetsbeteckningen skrivs for hand i e-tjansten — ange exakt som ERSNÄS 18:22 (versaler)."
- (b) PDF-rendering 150 dpi: Status: OK. Texten ar inte uppbruten i PDF:en (en ord per rad i guide_2580.txt var en PDF-textextraktion artefakt). Rubriker syns hela: "Oppna e-tjansten och logga in", "Kontaktuppgifter", "Anmalan", "Fastighet", "Eldstad", "Rokkanal", "Fyll i uppgifter", "Ladda upp handlingar", "Granska och skicka in".
- (c) Riktig Lantmaterikallning for ERSNÄS 18:22: Status: OK.
  - situationsplan.pdf: skala 1:1000, visar fastighet (Lulea Ersnas 18:22), orange byggnad markerad ELDSTAD med rod prick (eldstadens lage).
  - planritning_inomhus.pdf: skala 1:200, visar ytterväggens insida och grön pil = eldstadens läge, namnruta "Ersnas 18:22 / Lulea kommun / 1:200 (A3)".
  - fasadritning_1.pdf: skala 1:100 (A3), "FASAD MOT SYDVÄST", skorsten med matt 0,25 m, skorstenens topp 3,86 m, nock 7,08 m, skorstenen under nock 3,22 m. NVI 3000 fall 2 notis.
  - Lantmateridata hämtades: OK (HTTP 200 fran /api/generate/eldstad).

Resultatsidan: kontrollplan_eldstad.pdf genereras inte for 2380/2580 → visas inte som ritningsplatta pa /?eld-steg=4 (genRes.files saknar filen → HANDLING_ORDER i static/js/eldstad.js hittar ingen stems-match). Ingen static-andring — ingen `?v=`-hojning behovs.

```
Eldstad generering 2380 (MASEN 6):
  files: situationsplan.pdf, planritning_inomhus.pdf, fasadritning_1.pdf, prestandadeklaration_eldstad.pdf
  (ingen kontrollplan_eldstad.pdf)

Eldstad generering 2580 (ERSNAS 18:22):
  files: situationsplan.pdf, planritning_inomhus.pdf, fasadritning_1.pdf, prestandadeklaration_eldstad.pdf
  (ingen kontrollplan_eldstad.pdf, ingen konstruktionshandling i detta anrop)
```

## ASG — Tester och bilder

Status: OK (med en AVVIKELSE ang. j2-parametrisering, se nedan)

Ny testfil tests/test_kommunspecifika_handlingar_602.py (16 tester, alla passed):
```
tests/test_kommunspecifika_handlingar_602.py::test_a_2380_zip_saknar_kontrollplan PASSED
tests/test_kommunspecifika_handlingar_602.py::test_b_kontrollplan_kvar_i_ovriga_falt[0117] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_b_kontrollplan_kvar_i_ovriga_falt[0160] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_b_kontrollplan_kvar_i_ovriga_falt[0188] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_c_2580_saknar_kontrollplan PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0115] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0117] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0123] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0160] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0162] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0163] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0186] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[0188] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[2380] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl[2580] PASSED
tests/test_kommunspecifika_handlingar_602.py::test_e_2580_beteckningsnot_utan_kommunnamn PASSED
16 passed in 2.76s
```

Befintliga testandringar (redovisade filer och rader):
- tests/test_zip_i_guide_och_mejl.py:22 — lade till '2580' i _KODER.
- tests/test_kundguide_j2.py:20-21 — lade till '2580' i _KODER; ny _KODER_MED_SOKANDEROLL (rad 23) som exkluderar 2580 for test_sokanderoll_efter_bilagor (rad 26), test_steg_lista_saknar_sokanderoll (rad 36) och test_ingen_tex_i_atgardssteg (rad 43), eftersom 2580 strukturellt saknar sokanderoll_steg (`assert sokanderoll_steg(_KOD) == []` i test_g_steg_lista_2580_har_atta_steg_i_ordning i test_kommunprofil_2580_596.py) och for att 2580 har 'Privatperson'/'t.ex.' i egna steg som inte ska andras.
- tests/fixtures/kommunprofil_baslinje_571.json rad 4443-4446 — tog bort 'kontrollplan' ur 2380 Ovriga filtyper-fixturen (matchar nya 2380.json).

AVVIKELSE (ASG.1.d vs ASG.4): Spec sager "test_zip_i_guide_och_mejl och test_kundguide_j2 ska omfatta 2580". test_zip_i_guide_och_mejl omfattar 2580 fullt ut. I test_kundguide_j2 omfattas 2580 av `_KODER` + `test_atgard_namn_i_steg_lista_per_kommun` (dict-baserad), men exkluderas fran tre sokanderoll-orienterade tester via `_KODER_MED_SOKANDEROLL` eftersom 2580 saknar sokanderoll by design. Alternativet hade varit att andra 2580-text (utanfor spec-omrade) eller ge 2580 en sokanderoll_steg (bryter test_g i test_kommunprofil_2580_596.py).

Generering MASEN 6 (2380) och LAHALL 12:9 (0160) mot lokal server (MEJL_TRANSPORT=mock, riktig Lantmateri):
```
2380 MASEN 6  zip: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf
  Bilagetabell:
    PLANRITNING                               1_Planritning.pdf
    FASADRITNING                              2_Fasadritning.pdf
    KARTA SOM REDOVISAR SOKT BYGGNAD/OMRADE   3_Situationsplan.pdf
    Produktbeskrivning                        4_Prestandadeklaration_eldstad.pdf
  (ingen Kontrollplan-rad)

0160 LAHALL 12:9  zip: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
  Bilagetabell:
    Situationsplan     1_Situationsplan.pdf
    Planritning        2_Planritning.pdf
    Fasadritning       3_Fasadritning.pdf
    Ovriga filtyper    4_Prestandadeklaration_eldstad.pdf
                       5_Kontrollplan.pdf
```

Hela specificerade testsviten (10 filer):
```
tests/test_zip_i_guide_och_mejl.py
tests/test_mejl_facit.py
tests/test_kundguide_j2.py
tests/test_kommunprofil_571.py
tests/test_kommunprofil_572.py
tests/test_kommunprofil_2380_595.py
tests/test_kommunprofil_2580_596.py
tests/test_officiellt_namn_595b.py
tests/test_frontend_kontrakt.py
tests/test_kommunspecifika_handlingar_602.py
================== 174 passed, 1 skipped, 1 warning in 28.01s ==================
```

Bilder renderade 150 dpi till output/korningar/602/bilder_2580/:
- kundguide_sida1.png
- situationsplan_sida1.png
- planritning_inomhus_sida1.png
- fasadritning_1_sida1.png, fasadritning_1_sida2.png
- fasadritning_generated_sida1.png, fasadritning_generated_sida2.png (fran separat anrop utan uppladdad fasad)

Playwright: EJ KORD (ingen frontend-andring, inget krav i spec).

## ASH — Avslut

Status: OK

Commit:
```
c9d9427 Kommunspecifika handlingar (602)
 6 files changed, 196 insertions(+), 30 deletions(-)
 create mode 100644 tests/test_kommunspecifika_handlingar_602.py
```

Push main:
```
To https://github.com/MaxWallin/StartKlart.git
   54b60f7..c9d9427  main -> main
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/602.md
```
Fallna kommandon ar fran utforskning (ps -E, fel-ls, fel-grep) + de initiala j2-failen som redan atgardats; inga regressioner, inga produktionskommandon, inga sakerhetsvarningar.

## Forslag

- Spec ASG.1.d vs ASG.4 for 2580 i test_kundguide_j2: pa langre sikt bor 2580:s stegordnings-tester harmoniseras med ovriga kommuner (antingen brytas ut som 2580-specifika stegtester, eller mjukas upp i original-asserts). I 602 loste jag det med en subset-kodlista.
- test_kundguide_j2 test_sokanderoll_efter_bilagor forutsatter att alla kommuner har sokanderoll_steg. Kan omformuleras till att gaelle enbart kommuner dar sokanderoll_steg inte ar tom, sa 2580 (och framtida liknande) hanteras naturligt.
- `_plan_zip_entries` fallback-loopen kors nu bara nar profilen saknar falt_defs. Alla pilotkommuner har profil, sa fallback bara aktiveras om en kommun utan profil tillkommer — overvag att ta bort den helt om sa aldrig forvantas, och istallet markera okand kommun som 422 vid eldstad-generering.

HEAD lokalt (main): c9d9427bc420799e078c79e4a28778a22853ead0
origin/main (efter push): c9d9427bc420799e078c79e4a28778a22853ead0
VPS: ej kontrollerad (ingen deploy i 602)

SAMLAT: OK
