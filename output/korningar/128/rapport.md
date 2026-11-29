# AVSLUTSRAPPORT session 128

## V1 — BASLINJE
```
BASLINJE OK
```
```
2e6c3fc docs: uppdatera CLAUDE.md och STATUS.md
b6dd96a feat(guide+granska+testdop): etikett for ej_tillamplig med filer, SKIPPADE-rubrik, hamtning av 18 DoP-PDF
44ecee2 docs: uppdatera CLAUDE.md och STATUS.md
```
Status: OK

## V2 — fixtures
Flyttade 18 DoP-PDF fran output/e2e_102/pdfs till tests/fixtures/dop_pdfs.
`.gitignore` har ny rad `tests/fixtures/dop_pdfs/`. `tests/test_parser_dop_pdf.py:_PDF_DIR` pekar nu pa `pathlib.Path(__file__).parent / 'fixtures' / 'dop_pdfs'`. `scripts/hamta_test_dop.py:_UT = Path(__file__).parent.parent / 'tests' / 'fixtures' / 'dop_pdfs'`. `scripts/gallra_lokalt.py` och `scripts/gallra_126.py` ror bara `output/` (lagras i `_OUTPUT_DIR`/`UT`-konstanter).

```
164c15527e40.pdf
3411b2dec9d7.pdf
3f8300912306.pdf
575850716ad5.pdf
60300bff039a.pdf
623229d91632.pdf
65cdda425aeb.pdf
74058d593a12.pdf
749b768090f1.pdf
8085b8008396.pdf
8b74f462a421.pdf
950bd43937bb.pdf
a01add003ce3.pdf
a355ba1ac070.pdf
b0d4ddc3cb93.pdf
d4871550c9ad.pdf
f45a835ebd44.pdf
fe9a38e60593.pdf
```

```
...................                                                      [100%]
19 passed in 3.44s
```
Status: OK

## V3 — SKIPPADE
`scripts/granska.py:_rubrik_skippade` har nu `_RE_PASSED_ANTAL`. Hel svit = `passed >= 1000`. 'FLER AN 1 SKIPPAD' galler bara sista hela sviten; saknas hel svit skrivs `INGEN HEL SVIT`. Fyra tester i `tests/test_granska.py`: `fler_an_1_skippad` (1500 passed), `sista_korningen_bestammer` (bada 1500), `endast_hel_svit_raknas` (ingen varning nar hel svit 1 skippad kommer fore liten korning med 5 skipped), `ingen_hel_svit` (10 passed, 5 skipped ger INGEN HEL SVIT).

```
................                                                         [100%]
16 passed in 6.66s
```

Granska 127 med `output/korningar/127/k.log`:
```
- 2026-10-12T12:53:45Z  19 skipped (hel svit)
- 2026-10-12T13:04:08Z  0 skipped
- 2026-10-12T13:04:21Z  0 skipped
- 2026-10-12T13:08:05Z  0 skipped
- 2026-10-12T13:16:18Z  1 skipped (hel svit)
- 2026-10-12T13:30:06Z  4 skipped
- 2026-10-12T13:30:25Z  4 skipped
```
Sista hela sviten har 1 skipped → ingen `FLER AN 1 SKIPPAD`. Forvantat.
Status: OK

## V4 — e-tjänst
a) `_EJ_TILLAMPLIG_ETIKETT`-mappningen i `startklart/mejl/upload.py` ar borttagen.
b) `startklart/mejl/upload.py:ej_tillamplig_text(etikett, kommun_kod)` returnerar `<Etikett> finns i zip-filen men behover inte laddas upp. <Kommunnamn>s e-tjanst har inget falt for den.` ur `_HANDLING_DEFAULT_ETIKETT` + `config.KOMMUNNAMN`. `upload_rader` satter nyckeln `ej_tillamplig_text` pa raden; samma kalla for guide (`generators/kundguide.py:_ladda_upp_tabell`) och mejl (`mejl/byggare.py:_bilagor_rader`).
c) 0162.json har ingen rad `Situationsplan kravs ej.` (grep gav bara trafar i `docs/status_arkiv_75_97b.md`). Guiden skriver den inte.
d) 0162 guide (KUNDFLODE=1, befintlig):
```
Ladda upp handlingar
Falt i e-tjansten
Fil fran mejlet
Planritning
1_Planritning.pdf
Fasadritning
Saknas - kontakta din montor
Kontrollplan
2_Kontrollplan.pdf
Broschyr
3_Prestandadeklaration_eldstad.pdf
Situationsplan
4_Situationsplan.pdf
Situationsplan finns i zip-filen men behover inte laddas upp. Danderyds e-tjanst har inget falt for den.
```
Ovriga fyra kommuner har oforandrade guidetexter.
e) `tests/test_zip_i_guide_och_mejl.py` kord:
```
.....                                                                    [100%]
5 passed
```
Status: OK

## V5 — befintlig
`scripts/pilotklart.py:62` har `fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']` for 0160. `tests/test_pilotklart.py` byter `test_matris_taby_fasad_ej_befintlig` mot `test_matris_alla_fasad_befintlig` som kraver `befintlig` for alla fem.
```
diff --git a/scripts/pilotklart.py b/scripts/pilotklart.py
-        'fasad_rokkanal_typer': ['invandig', 'utanpaliggande'],
+        'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],
```
```
...............................                                          [100%]
31 passed, 1 warning in 4.57s
```
```
Totalt: 5/5 PASS
```
Status: OK

## V6 — texter
a) `output/e2e_128/texter_fore.txt` listar varje kundfasande text (pilotrutan, eld-wiz-sub, DOC_LIST, kundguide_layout.py).
b) HTML byts via JS: `static/js/eldstad.js:eldKundflodeSidtexter()` las `/api/mejl/status.kundflode` pa `DOMContentLoaded` och satter nya texter pa `#pilot-info p` och `#eld-wiz-sub`. `_eldRenderStep4` satter `Steg for steg for dig` nar `_KUNDFLODE === true`. `startklart/generators/kundguide.py:generate_kundguide(kundflode=True)` overridar `d['texter']={'fatt': 'Det har finns i zip-filen du laddade ner', 'fragor': 'Fragor? Kontakta <firma>'}` (firma = `montor_firma` eller 'firman'). `kundguide_layout.py:463` laser `d.get('texter', {})` -- ingen layout-andring.
c) AVVIKELSE: text endast i `startklart/generators/kundguide_layout.py:42-43` (`_TEXTER['fatt']` och `_TEXTER['fragor']`) andras inte, overrides via `d['texter']`.
d) Montorsflodet (KUNDFLODE=0) oforandrat: `output/e2e_128/montor_0160/mejl_fulltext.txt` ar lika med `output/e2e_120/lokalt_0160/mejl_fulltext.txt` (`diff` tomt). `resultatsida_text.txt` saknar en rad om Prestandadeklaration skorsten -- forklaring: `--rokkanal befintlig` dar session 120 kordes med default `invandig`.
e) `output/e2e_128/texter.md` har tabell med fore/efter per rad.
f) Befintliga tester som laser exakt text: `tests/test_frontend_pilot_j4.py:33` har `_FORVANTAT = 'Under piloten skickar kunden sj\u00e4lv in anm\u00e4lan...'`. Testet kor mot server med default `KUNDFLODE=0` och ser montor-texten -- oforandrat. Inget befintligt test andrat.
```
......                                                                   [100%]
6 passed in 1.45s
```
Status: OK

## V7 — passed
a) Server med `KUNDFLODE=1 MEJL_AKTIV=0`. e2e_prod for alla fem i `output/e2e_128/<kod>`.
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_1912882d
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_826630cf
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_f399a5d6
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_424c9548
e2e_prod OK, run_id=eldstad_danderyd_menja_6_43c5c1d0
```
0160 resultatsida_text.txt:
```
MARKE: 4 handlingar klara
OBSERVERA:
Observera:
Fasadritning saknas - fasadritning som redovisar skorstenen Ladda upp fasadritning
PRESTANDADEKLARATION_RAD: Prestandadeklaration eldstad | Contura i8 \u00b7 EN 16510 \u00b7 2025-10-15 | PDF
BILAGOR_FORE: 5 filer \u2022 1,6 MB
DOC_LIST:
  - Situationsplan | PDF | PNG
  - Planritning | Skala 1:100 | PDF | PNG
  - Prestandadeklaration eldstad | Contura i8 \u00b7 EN 16510 \u00b7 2025-10-15 | PDF
  - Kontrollplan | Forslag till kontrollplan | PDF
  - Kundguide | Steg for steg for dig | PDF
KUNDFLODE: mejlsteget doljs
```
Guide (0160) forsta raderna:
```
StartKlart
Sa lamnar du in din anmalan
Anmalan om eldstad / rokkanal  \u00b7  Taby kommun  \u00b7  Lahall 12:9
Tar cirka 10-15 minuter
Du behover BankID
4 filer att ladda upp
Det har finns i zip-filen du laddade ner
1_Situationsplan.pdf
2_Planritning.pdf
3_Prestandadeklaration_eldstad.pdf
4_Kontrollplan.pdf
Fragor? Kontakta Testfirma
Test Montor
Testfirma
070-000 00 00
```
0162 guide inkluderar ocksa raden `Situationsplan finns i zip-filen men behover inte laddas upp. Danderyds e-tjanst har inget falt for den.`.
Skarmbild sista sidan 0160: `output/e2e_128/0160/resultatsida.png` (sparad).

b) Server med `KUNDFLODE=0 MEJL_AKTIV=1`. Montorskorning for 0160 (`output/e2e_128/montor_0160`): `diff output/e2e_120/lokalt_0160/mejl_fulltext.txt output/e2e_128/montor_0160/mejl_fulltext.txt` ger tomt (identiska). `diff output/e2e_120/lokalt_0160/resultatsida_text.txt output/e2e_128/montor_0160/resultatsida_text.txt`:
```
2026-10-12T14:13:07Z   diff resultatsida_text (en rad borttagen)
< Valfritt: Prestandadeklaration skorsten saknas Ladda upp prestandadeklaration skorsten
```
Diffen beror pa att e2e_128 kor `--rokkanal befintlig` (session 120 kordes med default `invandig` som efterfragar DoP skorsten).

c) Hela pytest-sviten:
```
1 failed, 1964 passed, 1 skipped, 28 warnings in 436.09s (0:07:16)
```
Enda fallet test: `tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` -- i isolering `1 passed in 44.70s`. Flakighet (Playwright-tajming); redovisad i FALLNA KOMMANDON.
Neon-vakt:
```
0
```
Pilotklart:
```
Totalt: 5/5 PASS
```
Sok personnummer:
```
Inga personnummer hittade.
```
Kontrollera integritet:
```
OK : Parserns nummer matchar registret dar formatet ar giltigt
RESULTAT: OK
```

d) STATUS.md: session 128 overst, session 125 arkiverad i `docs/status_arkiv.md`.
```
# STATUS.md \u2014 StartKlart

> **Syfte:** Aktuellt projektlage: de tre senaste sessionerna, Nasta och Kanda rester. Alltid senast overst.
> For arbetsregler, se CLAUDE.md. For teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-10-12 (session 128)

> Arkiv: [docs/status_arkiv_75_97b.md](docs/status_arkiv_75_97b.md) (session 75-97b), [docs/status_arkiv.md](docs/status_arkiv.md) (aldre)

## Nasta
```
`docs/ref/frontend.md`, `docs/ref/eldstad_mejl.md` och `docs/ref/tester.md` har sektioner for session 128.

Fallna kommandon enligt tid:
- 2026-10-12T14:00:58Z: grep innehall (ingen trafik)
- 2026-10-12T14:03:55Z: grep tests (ingen trafik)
- 2026-10-12T14:07:14Z: pytest v6_du_texter (JS-strangen med \u00f6 vs \\u00f6; fixat samma minut)
- 2026-10-12T14:07:51Z: e2e_prod utan --bas
- 2026-10-12T14:13:07Z: diff resultatsida_text (en rad borttagen)
- 2026-10-12T14:13:16Z: grep rokkanal (fil saknas i e2e_120)
- 2026-10-12T14:13:29Z: pytest hela sviten (1 failed flakighet)
- 2026-10-12T14:21:33Z: pytest test_frontend_eldstad_behavior (flakighet igen)
- 2026-10-12T14:23:35Z: pytest hela sviten (samma flakighet, 1964 passed, 1 skipped, 1 failed)
- 2026-10-12T14:31:41Z: grep -c (0 trafikar, exit 1 nar inga matcher)

Status: AVVIKELSE (`test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` faller i hela sviten men passerar i isolering; alla andra ok).

## V8 — origin
Kod + push:
```
To https://github.com/MaxWallin/StartKlart.git
   2e6c3fc..69cdb72  main -> main
```
Docs + push:
```
To https://github.com/MaxWallin/StartKlart.git
   69cdb72..dc973d9  main -> main
```
`git show --stat HEAD`:
```
 STATUS.md                | 34 +++++++++++++++++-----------------
 docs/ref/eldstad_mejl.md |  4 ++--
 docs/ref/frontend.md     |  4 ++++
 docs/ref/tester.md       |  1 +
 docs/status_arkiv.md     | 15 +++++++++++++++
 5 files changed, 39 insertions(+), 19 deletions(-)
```
`git status --short`: tomt.
`bash scripts/server.sh status`:
```
stoppad
```
`python3 scripts/spegla_docs.py`:
```
Speglat 25 filer till /Users/max/StartKlart/output/docs
```
Granskning:
```
SKREV /Users/max/StartKlart/output/granskning/128.md
```
SKIPPADE ur granskningen (sista hel svit = 1 skipped, ingen FLER AN 1 SKIPPAD):
```
- 2026-10-12T14:13:29Z  1 skipped (hel svit)
- 2026-10-12T14:21:33Z  0 skipped
- 2026-10-12T14:23:35Z  1 skipped (hel svit)
- 2026-10-12T14:31:13Z  32 skipped
```
Status: OK

## Förslag
- Flakigheten i `test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` ger falsk FAIL i full svit. Oka vantetiden eller lagg en explicit `page.wait_for_function` pa `#eldp4.active` innan assertionen -- bytet skulle vara en rad i testet men ligger utanfor spec.
- `tests/fixtures/dop_pdfs/` ar gitignorerad men filerna maste finnas pa disk for pytest. Lagg till en `conftest.py`-hook som auto-kor `scripts/hamta_test_dop.py` nar mappen ar tom -- da slipper nya utvecklare manuell halvt-dold forberedelse.

## HEAD
HEAD lokalt: `dc973d9aa8985ddb43ae3043c7aaee17389e0610`
origin/main: `dc973d9aa8985ddb43ae3043c7aaee17389e0610`
VPS: `e0afc27` (oforandrad; kontrolleras inte).
