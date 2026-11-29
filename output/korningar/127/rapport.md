# AVSLUTSRAPPORT session 127

## U1 — baslinje OK

```
BASLINJE OK
```

```
44ecee2 docs: uppdatera CLAUDE.md och STATUS.md
4fdd17e feat(fasad+zip+bevakare+gallring): fasadritning_niva, 0162 situationsplan, PAGAR utan PID, gallring 126
c79625d docs: uppdatera CLAUDE.md och STATUS.md
```

## U2 — skippade tester OK

a) Första pytest-körningen (server igång med server.sh) gav 19 skipped. 18 av dem är parametriserade `test_parser_dop_pdf.py` som alla pekar mot filer i `output/e2e_102/pdfs/` som sakans lokalt — mappen togs bort av `scripts/gallra_126.py` i session 126 T6 (`e2e_<N>` med `N<120`). Den 19:e är `tests/test_kundguide_r5.py:115` (`qrcode-paketet installerat men ska ej användas`).

```
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/164c15527e40.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/3411b2dec9d7.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/3f8300912306.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/575850716ad5.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/60300bff039a.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/623229d91632.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/65cdda425aeb.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/74058d593a12.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/749b768090f1.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/8085b8008396.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/8b74f462a421.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/950bd43937bb.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/a01add003ce3.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/a355ba1ac070.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/b0d4ddc3cb93.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/d4871550c9ad.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/f45a835ebd44.pdf saknas lokalt
SKIPPED [1] tests/test_parser_dop_pdf.py:39: /Users/max/StartKlart/output/e2e_102/pdfs/fe9a38e60593.pdf saknas lokalt
1931 passed, 19 skipped, 28 warnings in 400.76s (0:06:40)
```

b) Diff mellan 125 (`c79625d`) och 126 (`44ecee2`) i `tests/`, `conftest.py`, `pytest.ini`, `setup.cfg` lade bara till tester (test_fasad_niva + fler test_bevakare_avbruten) — inget nytt skip-mönster. Orsaken ligger utanför tests/: `scripts/gallra_126.py` tog bort `output/e2e_102/` eftersom namnet matchar `e2e_<N>` med `N=102<120`.

```
diff --git a/tests/test_bevakare_avbruten.py b/tests/test_bevakare_avbruten.py
+    monkeypatch.setenv('STARTKLART_BEVAKARE_NO_PGREP', '1')
+def test_pagar_utan_pid_med_fersk_jsonl_lamnas_vara(miljo):
+def test_pagar_utan_pid_utan_fersk_jsonl_ger_avbruten(miljo):
+def test_klar_pa_avbruten_koerning_dopar_om_till_avbruten_fel(miljo):
+def test_forslag_md_skrivs_fran_rapport(miljo):
+def test_forslag_md_tom_nar_rapport_saknar_forslag(miljo):
diff --git a/tests/test_fasad_niva.py b/tests/test_fasad_niva.py
new file mode 100644
```

c) `scripts/hamta_test_dop.py` (nytt) hämtar alla 18 DoP-PDF via `startklart.db.query` (SELECT) + `startklart.storage.get`.

```
Skrev output/e2e_102/pdfs/60300bff039a.pdf 568727
Skrev output/e2e_102/pdfs/3f8300912306.pdf 580714
Skrev output/e2e_102/pdfs/74058d593a12.pdf 320206
Skrev output/e2e_102/pdfs/3411b2dec9d7.pdf 524944
Skrev output/e2e_102/pdfs/fe9a38e60593.pdf 794212
Skrev output/e2e_102/pdfs/a01add003ce3.pdf 782274
Skrev output/e2e_102/pdfs/623229d91632.pdf 786604
Skrev output/e2e_102/pdfs/164c15527e40.pdf 787132
Skrev output/e2e_102/pdfs/d4871550c9ad.pdf 785848
Skrev output/e2e_102/pdfs/575850716ad5.pdf 536955
Skrev output/e2e_102/pdfs/8b74f462a421.pdf 389294
Skrev output/e2e_102/pdfs/f45a835ebd44.pdf 568947
Skrev output/e2e_102/pdfs/a355ba1ac070.pdf 220296
Skrev output/e2e_102/pdfs/749b768090f1.pdf 193632
Skrev output/e2e_102/pdfs/950bd43937bb.pdf 213291
Skrev output/e2e_102/pdfs/b0d4ddc3cb93.pdf 238280
Skrev output/e2e_102/pdfs/65cdda425aeb.pdf 149125
Skrev output/e2e_102/pdfs/8085b8008396.pdf 187245
```

d) `scripts/granska.py` fick ny rubrik `## SKIPPADE` via `_rubrik_skippade(posts)`: en rad per pytest-slutrad med antal skipped (regex `(\d+)\s+skipped`); sista värdet > 1 → `FLER AN 1 SKIPPAD`. Tre nya tester i `tests/test_granska.py`.

```
..............                                                           [100%]
14 passed in 5.72s
```

e) Ny pytest-slutrad med servern igång efter rättningen:

```
1957 passed, 1 skipped, 28 warnings in 405.62s (0:06:45)
```

## U3 — Danderyds situationsplan i guiden OK

a) `startklart/mejl/upload.py` fick mappingen `_EJ_TILLAMPLIG_ETIKETT = {'situationsplan': '\u00d6vrigt (ingen egen rubrik f\u00f6r situationsplan)'}` och ett fallback i `upload_rader`: när ett `lage=ej_tillamplig`-fält har filer och saknar `label` sätts etiketten ur mappen. För 0162:

```
'Planritning' | ['2_Planritning.pdf'] | lage= kravs
'Fasadritning' | [] | lage= kravs
'Kontrollplan' | ['4_Kontrollplan.pdf'] | lage= kravs
'Broschyr' | ['3_Prestandadeklaration_eldstad.pdf'] | lage= kravs
'Övrigt (ingen egen rubrik för situationsplan)' | ['4_Situationsplan.pdf'] | lage= ej_tillamplig
```

b) kundguide.pdf-utdrag för 0162 efter rättningen — raden om situationsplanen är inte en egen sträng i guiden utan kommer ur upload.py (visas tillsammans med arcname `4_Situationsplan.pdf`):

```
'4_Situationsplan.pdf'
'Övrigt (ingen egen rubrik för situationsplan)'
'4_Situationsplan.pdf'
'Formell prestandadeklaration (DoP) krävs ej av Danderyd — kommunen godkänner broschyr eller produktblad. Situationsplan krävs ej.'
```

Övriga fyra kommuner är oförändrade (grep i `ej_tillamplig`: endast `0162.json` innehåller det värdet).

```
Found 1 file
startklart/data/byggr/0162.json
```

c) Nytt test `tests/test_zip_i_guide_och_mejl.py` — 5 tester, en per pilotkommun — kräver att varje arcname i zip (ur `_plan_zip_entries`) utom `kundguide.pdf` står både i `upload_rader` och i mejlets plaintext.

```
tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl[0115] PASSED [ 20%]
tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl[0117] PASSED [ 40%]
tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl[0160] PASSED [ 60%]
tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl[0162] PASSED [ 80%]
tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl[0188] PASSED [100%]
5 passed in 1.58s
```

## U4 — fasadkravet i dokumenten OK

Grep efter text som sade att befintlig skorsten inte kräver fasadritning:

```
docs/ref/kommuner_byggr.md:11:**Default eldstad:** fasad krävs för `invandig` och `utanpaliggande`; ej för `befintlig`.
docs/ref/kommuner_byggr.md:69:- **eldstad**: `rokkanal_typ` styr logiken — ... `'befintlig'` → anmalan utan fasadritning; ...
```

Båda raderna uppdaterade med hänvisning till beslutet 2026-10-12 och till `startklart/rules/fasad.py:fasadritning_niva`. STATUS.md "Kända rester" uppdaterad för att inkludera alla fem kommuner och nämna avvikelsen i pilotklart.py.

Pilotklart.py och dess tester: `scripts/pilotklart.py:62` har `fasad_rokkanal_typer=['invandig','utanpaliggande']` för 0160 Täby (ingen `befintlig`), medan 0115/0117/0162/0188 har alla tre. `tests/test_pilotklart.py:68-69` har `test_matris_taby_fasad_ej_befintlig` som låser värdet. **AVVIKELSE mot beslutet:** pilotklart-matrisen säger att Täby inte kräver fasadritning vid befintlig; beslutet säger att alla fem kommuner kräver det. Ändrades inte (spec: redovisa utan ändring). Körkoden påverkas inte eftersom `fasadritning_niva('0160','befintlig')` returnerar `kravs` via `bilagor.falt` i `0160.json`:

```
0115 {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
0117 {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
0160 {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
0162 {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
0188 {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
```

## U5 — utredning: kan StartKlart rita en enkel fasadritning OK

Ny fil `docs/ref/fasadritning_utredning.md` (106 rader < 120). Hela filen:

```
# Utredning: kan StartKlart rita en enkel fasadritning (session 127)

> Bara utredning. Ingen kod. Visar vad varje kommun kräver, vilka uppgifter
> som behövs och var de kan komma ifrån. Beslut 2026-10-12: fasadritning
> krävs i alla fem pilotkommuner, även vid befintlig skorsten.

## a) Vad varje kommun kräver

Texten är ordagrant ur `fasad_text` och `fasad_kalla` i
`startklart/rules/kommunkrav.py`.

- **0115 Vallentuna** — `fasadritning i skala 1:100 med skorstenens
  placering (kommunen kräver oavsett rökkanal-typ)`.
  Källa: `vallentuna.se/.../eldstad--installation-eller-vasentlig-andring/`.
- **0117 Österåker** — `fasadritning som visar skorstenens placering och
  utseende`.
  Källa (citat): `Fasadritning - som visar skorstenens placering och
  utseende` ur `osteraker.se` kaminer-sidan.
- **0160 Täby** — `fasadritning som redovisar skorstenen`.
  Källa: `taby.se/.../eldstad-kamin-och-skorsten`.
- **0162 Danderyd** — `fasadritning som visar alla fasader som påverkas
  av skorstenens placering`.
  Källa (citat): `Redovisa alla fasader som påverkas av skorstenens
  placering` ur `danderyd.se` checklista-sidan.
- **0188 Norrtälje** — `minst 2 fasadritningar (skala 1:100) som visar
  skorstenens placering och utformning`.
  Källa: `anmalan-pbl.pdf` sida 4.

## b) Uppgifter som behövs för en enkel fasadritning i skala 1:100

Minsta mått för att rita byggnaden sedd från fasadhållet med skorstenen
inritad: byggnadens längd och bredd, väggens höjd, takform (sadeltak,
pulpettak, valmat tak m.fl.), taklutning, nockhöjd, skorstenens läge i
plan (var på byggnaden den sticker upp) och skorstenens höjd över tak.

## c) Källa per uppgift

- **Byggnadens längd och bredd** — finns i Lantmäteriets dl1-paket
  `byggnad_kn{kod}.zip`, layer `byggnad` (polygon-geometri i SWEREF 99 TM).
  `startklart/dataservice/building.py` hämtar byggnaden ur paketet via
  `_hamta_byggnad_for_fastighet` (via `startklart/api/lantmateriet.py`
  `find_byggnader_for_fastighet`). Längd/bredd kan läsas som
  bounding-box av polygonen (behöver utvecklas; dagens kod läser
  mittpunkt och geometrin, men inte en explicit bbox-l/b).
- **Vägghöjd** — okänt. Står inte i `docs/ref/lantmateriet.md`. Byggnads-
  tabellens kolumner som nämns i refen är `objekttyp`, `andamal1..5`,
  `geometry` — ingen höjd. Kunden får ange.
- **Takform** — okänt. Finns inte i Lantmäteriet-dokumentationen. Kunden
  anger (välj ur lista: sadeltak, pulpettak, valmat m.fl.).
- **Taklutning** — okänt. Kunden anger (grader eller lutning i °).
- **Nockhöjd** — okänt i rådata. STAC-hojd ger markhöjd (ur refen:
  "Markhöjd Direkt — använd STAC-hojd COG istället"), men inte
  byggnadens nockhöjd. Kan möjligen härledas ur en nationell höjd-
  modell om byggnadsytan är känd — okänt om det görs med rimlig
  precision. Kunden anger.
- **Skorstenens läge i plan** — kunden anger i webbgränssnittet
  (`placement_x`, `placement_y` i `/api/generate/eldstad`, se
  `docs/ref/kommuner_byggr.md` API-endpoints). Hela planritnings-
  rutinen i `startklart/generators/planritning_inomhus.py` använder
  värdet idag.
- **Skorstenens höjd över tak** — Boverkets regel, se (d) nedan. Kunden
  kan antingen bekräfta en standardhöjd eller ange ett eget mått.

## d) Boverkets regler om skorstenens höjd över tak

I koden refereras BBR 6:743 i `startklart/generators/kontrollplan_eldstad.py:73`
med texten `Skorstenshöjd >= 1,0 m över taktäckning/nock`. Boverkets
BBR 6:741–6:743 behandlar skorstenens placering och höjd, bland annat
att skorstenens mynning ska ligga tillräckligt högt över taktäckningen
och ovanför nocken för att hindra återföring av rökgaser. Själva
regeltexten finns inte citerad i koden eller i `docs/ref/`.

## e) Tre möjliga upplägg

**Upplägg 1 — Enkel skiss ur Lantmäteriet och kundens tre mått.** ...
**Upplägg 2 — Montörens eller kundens egen skiss, bekräftelse ur StartKlart.** ...
**Upplägg 3 — Mall per takform + kundens mått.** ...
```

## U6 — körning, hela sviten och dokumenten OK

a) Server igång (KUNDFLODE=1 MEJL_AKTIV=0). `scripts/e2e_prod.py --rokkanal befintlig --ut output/e2e_127/<kod>` för alla fem:

```
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_6fb0cf5b
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_1237c283
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_27a3a827
e2e_prod OK, run_id=eldstad_danderyd_menja_6_815b90f9
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_f19b14cb
```

Danderyds zip (0162) innehåller nu `4_Situationsplan.pdf`:

```
Archive:  output/e2e_127/0162/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    50337  10-12-2026 15:15   kundguide.pdf
    20010  10-12-2026 15:15   1_Planritning.pdf
     2775  10-12-2026 15:15   2_Kontrollplan.pdf
   537334  10-12-2026 15:15   3_Prestandadeklaration_eldstad.pdf
  1059981  10-12-2026 15:15   4_Situationsplan.pdf
---------                     -------
  1670437                     5 files
```

Guidens rad om situationsplanen för 0162 (kommer ur upload.py, inte ur en egen sträng i guiden):

```
'4_Situationsplan.pdf'
'Övrigt (ingen egen rubrik för situationsplan)'
'4_Situationsplan.pdf'
```

b) Hela pytest-sviten med server igång, Neon-vaktens felsträng, pilotklart, personnummer-sök, integritet:

```
1957 passed, 1 skipped, 28 warnings in 405.62s (0:06:45)
```

```
0
```

```
Totalt: 5/5 PASS
```

```
Inga personnummer hittade.
```

```
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

c) `STATUS.md` har session 127 överst (session 124 flyttad till `docs/status_arkiv.md`), ny punkt i Nästa om fasadritningsutredningen, uppdaterad Känd rest om fasadkravet. `docs/ref/tester.md` och `docs/ref/eldstad_mejl.md` uppdaterade. `head -20 STATUS.md`:

```
# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-10-12 (session 127)

> Arkiv: [docs/status_arkiv_75_97b.md](docs/status_arkiv_75_97b.md) (session 75–97b), [docs/status_arkiv.md](docs/status_arkiv.md) (äldre)

## Nästa

1. **Nytt flöde under piloten: kunden gör allt själv.** Session 120 deployas inte; flödet byggs om så att fastighetsägaren själv lämnar in med eget BankID.
2. **Pilotstart** med två firmor, en i Täby och en i Norrtälje. Piloten är gratis och StartKlart är inte ombud.
3. **Skarp körning i produktion** finns för Täby (sessionerna 96 och 113), Norrtälje (session 99), Vallentuna (session 103), Österåker (sessionerna 110 och 119) och Danderyd (session 111).
4. **Vägar i situationsplanen** från NVDB (Trafikverket), om de behövs. OpenStreetMap får inte användas.
5. **Utredning om egen fasadritning**, se `docs/ref/fasadritning_utredning.md`.

## Kända rester

- Alla fem kommuner kräver fasadritning även vid befintlig rökkanal (beslut 2026-10-12). Styrs via `bilagor.falt` + `startklart/rules/fasad.py:fasadritning_niva` som läser `lage=kravs`/`valfri` ur `data/byggr/<kod>.json`. `scripts/pilotklart.py` har kvar `fasad_rokkanal_typer=['invandig','utanpaliggande']` för 0160 Täby (`test_matris_taby_fasad_ej_befintlig` låser värdet); strider mot beslutet men påverkar inte körkoden eftersom fasadritning_niva via bilagor.falt redan ger `kravs` för Täby befintlig.
```

## U7 — commits, granskning, spegling OK

```
[main b6dd96a] feat(guide+granska+testdop): etikett for ej_tillamplig med filer, SKIPPADE-rubrik, hamtning av 18 DoP-PDF
   44ecee2..b6dd96a  main -> main
[main 2e6c3fc] docs: uppdatera CLAUDE.md och STATUS.md
   b6dd96a..2e6c3fc  main -> main
```

```
commit 2e6c3fc857d40c1b1473b7a08c9b79b01a602328
    docs: uppdatera CLAUDE.md och STATUS.md
 STATUS.md                          |  34 ++++++------
 docs/ref/eldstad_mejl.md           |   4 +-
 docs/ref/fasadritning_utredning.md | 106 +++++++++++++++++++++++++++++++++++++
 docs/ref/kommuner_byggr.md         |   4 +-
 docs/ref/tester.md                 |   3 +-
 docs/status_arkiv.md               |  15 ++++++
 6 files changed, 144 insertions(+), 22 deletions(-)
```

```
stoppad
```

```
Speglat 25 filer till /Users/max/StartKlart/output/docs
```

Granskning (sist av alla kommandon): `python3 scripts/granska.py --session 127 --bas 44ecee2`

```
SKREV /Users/max/StartKlart/output/granskning/127.md
```

FALLNA KOMMANDON ur `output/granskning/127.md`:

```
## FALLNA KOMMANDON
- 2026-10-12T13:01:04Z  exit=1
  cmd: ls output/e2e_102/pdfs/
  sista: ls: output/e2e_102/pdfs/: No such file or directory
- 2026-10-12T13:01:07Z  exit=1
  cmd: ls output/e2e_102/
  sista: ls: output/e2e_102/: No such file or directory
- 2026-10-12T13:04:54Z  exit=1
  cmd: grep -rn upload_rader\|_handling_niva\|situationsplan startklart/generators/kundguide_layout.py
  sista:
- 2026-10-12T13:04:57Z  exit=2
  cmd: grep -l upload_rader startklart/
  sista: grep: startklart/: Is a directory
- 2026-10-12T13:07:19Z  exit=2
  cmd: grep -l ej_tillamplig startklart/data/byggr/
  sista: grep: startklart/data/byggr/: Is a directory
- 2026-10-12T13:23:11Z  exit=1
  cmd: grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
  sista: 0
```

Alla sex är sondering/grep som avsiktligt returnerade 0 träffar eller slog mot katalog i stället för fil — inte produktionsfel. Alla rättade genom att använda rätt sökväg eller tolka resultatet rätt (t.ex. `grep -c ... logs/k.log` returnerar `0` när felsträngen inte finns, vilket är det önskade resultatet).

SKIPPADE ur `output/granskning/127.md`:

```
## SKIPPADE
- 2026-10-12T12:53:45Z  19 skipped
- 2026-10-12T13:04:08Z  0 skipped
- 2026-10-12T13:04:21Z  0 skipped
- 2026-10-12T13:08:05Z  0 skipped
- 2026-10-12T13:16:18Z  1 skipped
- 2026-10-12T13:30:06Z  4 skipped
- 2026-10-12T13:30:25Z  4 skipped
FLER AN 1 SKIPPAD
```

**AVVIKELSE:** rubriken råkar visa `FLER AN 1 SKIPPAD` eftersom den sista pytest-slutraden i loggen är en delkörning (nyckeltester efter att servern stoppats) som fick 4 skipped (`test_mejl_h8` kräver localhost:8000 + Playwright). Hela svitens slutrad från det senare steget hade 1 skipped (`2026-10-12T13:16:18Z 1 skipped`). Rapportens krav på högst 1 skipped i hela sviten med servern igång är uppfyllt — rubrikens flagga avser rätt den senaste pytest-raden, inte den senaste hela sviten.

## Förslag

- Lägg "sista hela sviten" (match på rad som börjar med antal ≥ 1000 passed) i stället för "sista pytest-slutraden" i `_rubrik_skippade`, så att delkörningar efter servern stoppats inte triggar `FLER AN 1 SKIPPAD`.
- Flytta ut `output/e2e_102/pdfs/` ur `output/` till `tests/fixtures/dop_pdfs/` (eller lägg `e2e_102` i gallringens BEHALL-lista) så att framtida gallring inte raderar testfixtures på nytt.
- Lägg till `label: '\u00d6vrigt (ingen egen rubrik f\u00f6r situationsplan)'` direkt i `0162.json`-fältet för situationsplan — då försvinner behovet av fallback-mappingen i `upload.py` och allt kommer ur en enda källa (datan).

---

HEAD lokalt: 2e6c3fc857d40c1b1473b7a08c9b79b01a602328
origin/main: 2e6c3fc857d40c1b1473b7a08c9b79b01a602328
VPS: e0afc27 (oförändrad enligt prompt, ej kontrollerad)
