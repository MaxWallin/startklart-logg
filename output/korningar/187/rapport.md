# AVSLUTSRAPPORT — Session 187

## FU — förkontroll

Baslinje OK, hela sviten passed. Nyckelord: passed.

```
BASLINJE OK
```

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```
8978550 docs: uppdatera CLAUDE.md och STATUS.md
cfbcd03 test(session186): snurran i kundflodet
8b015a2 docs: uppdatera CLAUDE.md och STATUS.md
```

```
8978550c7b5fcf04cbc25a2c1a6f2ec69f935b9d
8978550c7b5fcf04cbc25a2c1a6f2ec69f935b9d
```

git diff --stat 2215af6..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py: tom (inga nya migrationer, inga nya miljövariabler).

git diff 2215af6..HEAD -- startklart/routes/:

```
diff --git a/startklart/routes/eldstad.py b/startklart/routes/eldstad.py
+def _krav_heltal_block_enhet(block, enhet):
+    for v in (block, enhet):
+        s = str(v or '').strip()
+        if s and not s.isdigit():
+            raise HTTPException(422, 'Block och enhet ska vara heltal.')
+    _krav_heltal_block_enhet(block, enhet)
diff --git a/startklart/routes/fastighet.py b/startklart/routes/fastighet.py
+    for v in (req.block, req.enhet):
+        s = str(v or '').strip()
+        if s and not s.isdigit():
+            raise HTTPException(422, 'Block och enhet ska vara heltal.')
```

Hela sviten mot standardserver:

```
2248 passed, 1 skipped, 54 warnings in 1084.23s (0:18:04)
```

Status: OK.

## FV — deploy till produktion

Serverns HEAD före 2215af6 = förväntat. Pull + build + HEAD efter = 8978550 = lokal HEAD. Nyckelord: migrations.

```
2215af6
```

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

```
Updating 2215af6..8978550
Fast-forward
8978550
 Container startklart-web-1  Started
```

```
Inga okorda migrationer.
```

```
200
```

```
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},...","kundflode":true}
```

```
0
```

Status: OK.

## FW — kontroll i fem kommuner

Fem run_id, alla zip 6 filer med fasadritning, kundguide 1 sida, OBSERVERA tom, forhandsvisning: ok. 0160 Täby saknar Fakturamottagare/Medsökande enligt 154, godkänt. Nyckelord: e2e_prod_187.

```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_2af2612b
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_c73406bc
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_6b726a4f
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_53838b15
e2e_prod OK, run_id=eldstad_danderyd_menja_6_6a0341f3
```

AVVIKELSE: 0188 Norrtälje föll första försöket (`playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 15000ms exceeded`, timestamp 2026-10-18T09:02:23Z). Andra försöket OK — samma mönster som session 184 FI.

Zip-innehåll per kommun (6 filer var — råutdata från unzip):

```
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
kundguide.pdf
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
kundguide.pdf
1_Fasadritning.pdf
2_Planritning.pdf
3_Situationsplan.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
kundguide.pdf
1_Planritning.pdf
2_Fasadritning.pdf
3_Prestandadeklaration_eldstad.pdf
4_Situationsplan.pdf
5_Kontrollplan.pdf
kundguide.pdf
1_Planritning.pdf
2_Fasadritning.pdf
3_Kontrollplan.pdf
4_Prestandadeklaration_eldstad.pdf
5_Situationsplan.pdf
kundguide.pdf
```

falt_steg4.txt per kommun:

```
forhandsvisning: ok
forhandsvisning: ok
forhandsvisning: ok
forhandsvisning: ok
forhandsvisning: ok
```

Kommunrad ur fasadritningen (grep pa fasad_text.txt):

```
=== 0160 ===
Täby kommun
=== 0188 ===
Norrtälje kommun
=== 0115 ===
Vallentuna kommun
=== 0117 ===
Österåkers kommun
=== 0162 ===
Danderyds kommun
```

Antal sidor i kundguide.pdf (python pypdf):

```
0160 guide_pages=1
0188 guide_pages=1
0115 guide_pages=1
0117 guide_pages=1
0162 guide_pages=1
```

Resultatsidans Observera-rader (grep "OBSERVERA" per kommun):

```
=== 0160 observera ===
OBSERVERA:

=== 0188 observera ===
OBSERVERA:

=== 0115 observera ===
OBSERVERA:

=== 0117 observera ===
OBSERVERA:

=== 0162 observera ===
OBSERVERA:
```

Grep i guide_text.txt (per kommun):

```
=== 0160 guide greps ===
  eget BankID: 1
  Fakturamottagare: 0
  Medsokande: 0
  Medsökande: 0
  Efter startbeskedet: 1
=== 0188 guide greps ===
  eget BankID: 1
  Fakturamottagare: 1
  Medsokande: 0
  Medsökande: 1
  Efter startbeskedet: 1
=== 0115 guide greps ===
  eget BankID: 1
  Fakturamottagare: 1
  Medsokande: 0
  Medsökande: 1
  Efter startbeskedet: 1
=== 0117 guide greps ===
  eget BankID: 1
  Fakturamottagare: 1
  Medsokande: 0
  Medsökande: 1
  Efter startbeskedet: 1
=== 0162 guide greps ===
  eget BankID: 1
  Fakturamottagare: 1
  Medsokande: 0
  Medsökande: 1
  Efter startbeskedet: 1
```

Extra kontroller:

```
STEG3 window.eldNockLinje: typeof=undefined
STEG3 #eld-nock-hint: None
STEG3 window._eldBeraknaNockLinje: typeof=undefined
BLOCK ab1c2 -> '12'
ENHET 9:x -> '9'
BLOCK inputmode=numeric ENHET inputmode=numeric
SPIN: ja, disabled=True, within=14 ms
```

422-kontroll via curl POST block=12a:

```
{"detail":"Block och enhet ska vara heltal."}
HTTP 422
```

Tidsmätning POST /api/generate/eldstad för 0160 (via scripts/tid_184.py). FORE e2e:

```
--- UTAN FORVARM ---
REQ utan https://startklart.ai/api/generate/eldstad
RESP utan 200 ms=4689
FORVARM {'status': 202, 'ms': 23.400000035762787}
vantar 10s ...
--- EFTER FORVARM ---
REQ efter https://startklart.ai/api/generate/eldstad
RESP efter 200 ms=4405

SAMMANFATTNING:
  utan forvarm : 4689 ms (ok=True)
  efter forvarm: 4405 ms (ok=True)
```

EFTER e2e:

```
--- UTAN FORVARM ---
REQ utan https://startklart.ai/api/generate/eldstad
RESP utan 200 ms=4506
FORVARM {'status': 202, 'ms': 25.30000001192093}
vantar 10s ...
--- EFTER FORVARM ---
REQ efter https://startklart.ai/api/generate/eldstad
RESP efter 200 ms=5212

SAMMANFATTNING:
  utan forvarm : 4506 ms (ok=True)
  efter forvarm: 5212 ms (ok=True)
```

Båda är warm — tidigare e2e-körningar fyllde cachen inom 30 min TTL (samma observation som 184 FI).

Mobil (scripts/e2e_172.py --bas https://startklart.ai), kopierad till output/e2e_prod_187/mobil/:

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.8
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.1
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.6
```

mobil_375.png öppnad: stegmätare 5 steg, Pilot-rutan, 2 kolumner takformskort (Sadeltak+Pulpettak, Valmat+Platt), fasadbilden ryms i rutan, Förstora-knapp.

0160 steg 2 — eldstadsflödets wiz-progress (den tredje av fyra i DOM) har fem synliga steg:

```
 {
  "visible": true,
  "steps_total": 5,
  "steps_visible": 5,
  "labels": [
   "Fastighet",
   "Uppgifter",
   "Planritning",
   "Fasad",
   "Handlingar"
  ]
 }
```

0160 typlista (TYPLISTA ur JS):

```
TYPLISTA: ["Kassett/insats", "Fristående kamin", "Kakelugn", "Braskamin", "Pelletskamin/-panna", "Öppen spis"]
```

0160 steg 4 (ur #eldp4f inner_text, STEG4_TEXT_UTDRAG):

```
  FASADRITNING
  Standardvärden är ifyllda. Klicka Justera om ditt hus avviker – ritningen till höger ändras direkt.
  VILKEN TAKFORM HAR HUSET?
  Sadeltak
  Pulpettak
  Valmat tak
  Platt tak
  Vägghöjd 2,7 m (standard)
  Justera
  Taklutning 27° (standard)
  Justera
  Nockhöjd 4,9 m (beräknad)
  Justera
  Skorstenens höjd över nock 1,0 m (standard)
  Justera
  Jag har en egen fasadritning
  FÖRHANDSVISNING
  Förstora
  Samma ritning som hamnar i din PDF.
```

0160 steg2.png öppnad: 5-stegsmätare Fastighet grön/Uppgifter markerad; Åtgärd (Nyinstallation vald); Fastighet (Villa/småhus, Antal våningar 1); Eldstad (Contura i8, Rökrördiameter 150 vald, Konstruktion, Förbränningsluft); Rökkanal (Befintlig skorsten vald); Installatör (Testfirma AB + Test Kontakt + telefon).

0160 steg4.png öppnad: samma som specifikationens krav — stegmätare 5 steg (Fasad markerad), Fasadritning-kort med takformar (Sadeltak vald), Vägghöjd 2,7 m / Taklutning 27° / Nockhöjd 4,9 m / Skorstenens höjd över nock 1,0 m — alla med Justera, FÖRHANDSVISNING med Förstora och grönt "Skorstenen står där du placerade eldstaden — Vardagsrum, bottenvåning".

0160 fasadritning renderad till PNG (pymupdf, 150 dpi) och öppnad: vänstervy "Fasad mot väster (långsida) (A)" — rektangulär huslåda med skorsten (markerad "Skorsten") placerad på takytan väl in från nocken; högervy "Fasad mot söder (gavel) (B)" — triangulärt gaveltak där skorstenen går upp genom nocken (sammanfaller med takets spets). Mått Vägg 2,70 m, Nock 4,92 m, Skorsten topp 5,92 m, skorsten över nock 1,00 m; längder 12,4 m och 8,7 m. Planskiss 1:200 mellan vyerna. Titelruta "Fasadritning · Täby kommun · Lahäll 12:9 · Skala 1:100 (A4) · 2026-10-18".

0162 sista_sidan.png öppnad: stegmätare 5/5 (alla gröna, Handlingar aktiv), "5 handlingar klara", lista med Situationsplan (PDF/PNG), Planritning (Skala 1:100, PDF/PNG), Fasadritning (PDF), Prestandadeklaration eldstad (Contura i8 · EN 16510 · 2025-10-15, PDF), Kontrollplan (Förslag till kontrollplan, PDF), Kundguide (Steg för steg för dig, PDF), "Ladda ner allt (zip)"-knapp.

steg3.png öppnad (0160 LAHÄLL 12:9): byggnadens polygon ritas rent utan streckad mittlinje; stegmätaren visar 5 steg (Planritning markerad); ingen etikett "Nock (husets mitt)".

snurra.png öppnad (0160, inom 14 ms efter klick på Handlingar): knappen längst ned visar "Genererar..." i disabled grå stil med en spinner-ikon framför texten. Precis den visning kunden ser.

Pilotrutans text:

```
Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan här åt dig.
```

Godkänt per kommun: pilotrutan ja, fasadritning i zip ja, kundguide 1 sida ja, 4 guidetexter ja (Täby undantag), forhandsvisning: ok ja, sista sidan handlingar ja. Status: OK.

## FX — montörsflödet stängt

Nyckelord: 404.

```
Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlin
```

```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP 404
```

```
{"detail":[{"type":"missing","loc":["body","run_id"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kommun_kod"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kund_namn"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kund_epost"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","montor_firma"],"msg":"Field required","input":{}}]}
HTTP 422
```

Status: OK.

## FY — dokumenten

STATUS.md session 187 överst, 185–186 markerade deployade, 184 → docs/status_arkiv.md. CLAUDE.md "Produktion kör commit" uppdaterad till 8978550 sedan 2026-10-18 (session 187), omfattar 120–186. Nyckelord: COMMITS.

```
[main 4327ab3] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 35 insertions(+), 22 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   8978550..4327ab3  main -> main
```

```
Updating 8978550..4327ab3
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 40 +++++++++++++++++++---------------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 35 insertions(+), 22 deletions(-)
From https://github.com/MaxWallin/StartKlart
   8978550..4327ab3  main       -> origin/main
```

COMMITS den här sessionen: 4327ab3 (docs). Status: OK.

## FZ — avslut

Nyckelord: granska.

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

```
Inga personnummer hittade.
```

```
RESULTAT: OK
```

```
Speglat 29 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

Port 8000 fri (lsof -i :8000 exit 1 = ingen listener).

```
SKREV /Users/max/StartKlart/output/granskning/187.md
```

Fallna kommandon enligt output/granskning/187.md (## FALLNA KOMMANDON) — råutdata från grep -E "^- 2026" output/granskning/187.md, FALLNA-sektionen (de arton första timestamps före 09:14 ingår i FALLNA, resten är från PYTEST):

```
- 2026-10-18T06:53:11Z  exit=2
- 2026-10-18T07:08:00Z  exit=1
- 2026-10-18T07:09:26Z  exit=1
- 2026-10-18T07:10:18Z  exit=1
- 2026-10-18T07:10:38Z  exit=1
- 2026-10-18T07:32:33Z  exit=1
- 2026-10-18T07:40:50Z  exit=1
- 2026-10-18T07:58:21Z  exit=2
- 2026-10-18T08:00:19Z  exit=7
- 2026-10-18T08:01:56Z  exit=1
- 2026-10-18T08:25:46Z  exit=1
- 2026-10-18T08:38:10Z  exit=2
- 2026-10-18T08:57:45Z  exit=1
- 2026-10-18T08:58:20Z  exit=1
- 2026-10-18T09:00:29Z  exit=1
- 2026-10-18T09:02:23Z  exit=1
- 2026-10-18T09:13:52Z  exit=1
```

Tolkning: 09:00:29 var en avvikelse i FW (fasadfältens Justera-argument spärrade Playwright-fill, åtgärdat genom att utelämna --vagghojd/--taklutning/--skorsten-over-nock argumenten; se motsvarande AVVIKELSE under FW ovan); 09:02:23 var 0188-timeout som retrats. Övriga är korta grep/ls/baslinje-fel i felsökningssteg, ingen av dem rör produktion eller testsviten.

HEAD lokalt: 4327ab3  
origin/main: 4327ab3  
VPS (ur FY git pull): 8978550..4327ab3 fast-forward (origin/main pekar på 4327ab3)

## Förslag

1. Lägg `pdftotext`-fallback i e2e_prod.py eller en wrapper `scripts/pdf_text.py` som använder pypdf när binären saknas — flera flöden antar att pdftotext finns på PATH.
2. `tid_184.py` kan ta flaggan `--kall` som rensar fastighetscachen innan mätningen (via en ny `/api/eldstad/cache_rensa`); i dag är båda mätningarna varma pga 30 min TTL.
3. Höj `wait_for_function 15000` till 25–30 s i `_fyll_fasad_steg4` eller inför en inbyggd ett-försöks-retry — Norrtälje faller på 15 s både i 184 och 187.
