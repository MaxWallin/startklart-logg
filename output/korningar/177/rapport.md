# AVSLUTSRAPPORT — Session 177 (Deploy av 176 till produktion)

## EC — förkontroll (passed)

HEAD lokalt och origin/main lika; arbetskatalog ren.

```
83586f4a432b5a9e9d73c9e74ff889091927440e
83586f4a432b5a9e9d73c9e74ff889091927440e
```

`git diff --stat 8df323d..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py` → tomt (inga nya migrationer, nya paket eller nya miljövariabler).

`git diff 8df323d..HEAD -- startklart/routes/` → tomt.

Hela sviten mot standardserver (`bash scripts/k.sh python3 -m pytest tests/ -q`):

```
2220 passed, 1 skipped, 54 warnings in 922.68s (0:15:22)
```

Status: OK.

## ED — deploy (migrations)

Serverns HEAD före:

```
8df323d
```

/opt/startklart-secrets/mejl.env nyckelnamn (värden visas inte):

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

Build + deploy:

```
Updating 8df323d..83586f4
Fast-forward
 STATUS.md                      |  47 +++---
 docs/status_arkiv.md           |  46 ++++++
 scripts/e2e_172.py             | 193 +++++++++++++++++++++++
 scripts/e2e_174.py             | 349 +++++++++++++++++++++++++++++++++++++++++
 startklart/db.py               |  22 ++-
 static/js/eldstad.js           |  28 +++-
 tests/test_db_retry.py         |  87 ++++++++++
 tests/test_eldgen_retry_176.py | 108 +++++++++++++
 8 files changed, 850 insertions(+), 30 deletions(-)
 Container startklart-web-1  Started
83586f4
```

Serverns HEAD efter: `83586f4` = lokal HEAD.

/health inom två minuter (första försöket, efter 10 s uppstart):

```
forsok 1: 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

`scripts/migrate.py --dry-run`:

```
Inga okorda migrationer.
```

`GET /api/mejl/status` (kundflode true):

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

ERROR/Traceback i loggen sedan starten:

```
0
```

Status: OK.

## EE — kontroll i fem kommuner (e2e_prod_177)

Fem körningar av `scripts/e2e_prod.py --bas https://startklart.ai --rokkanal befintlig --takform sadeltak --ut output/e2e_prod_177/{kod}`:

```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_0cb2b581
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_56a8e408
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_63f547fc
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_f9636af8
e2e_prod OK, run_id=eldstad_danderyd_menja_6_a19221ed
```

Pilotrutans text (grep i produktionssidans HTML + i guide 0160):

```
1
Pilot-rad: StartKlart. Kommunernas e-tjänster kan ändras — StartKlart garanterar inte att e-tjänsten ser ut exakt så här.
```

zip.txt per kommun (6 filer, fasadritning finns i alla):

```
=== 0160 zip ===
    50906  10-17-2026 14:24   kundguide.pdf
  1076232  10-17-2026 14:24   1_Situationsplan.pdf
    11445  10-17-2026 14:24   2_Planritning.pdf
    14906  10-17-2026 14:24   3_Fasadritning.pdf
   537334  10-17-2026 14:24   4_Prestandadeklaration_eldstad.pdf
     2779  10-17-2026 14:24   5_Kontrollplan.pdf
  1693602                     6 files
=== 0188 zip ===
    51469  10-17-2026 14:25   kundguide.pdf
  1327809  10-17-2026 14:25   1_Situationsplan.pdf
    11299  10-17-2026 14:25   2_Planritning.pdf
    14813  10-17-2026 14:25   3_Fasadritning.pdf
   537334  10-17-2026 14:25   4_Prestandadeklaration_eldstad.pdf
     2783  10-17-2026 14:25   5_Kontrollplan.pdf
  1945507                     6 files
=== 0115 zip ===
    51362  10-17-2026 14:26   kundguide.pdf
    14978  10-17-2026 14:26   1_Fasadritning.pdf
    11117  10-17-2026 14:26   2_Planritning.pdf
  1253126  10-17-2026 14:26   3_Situationsplan.pdf
   537334  10-17-2026 14:26   4_Prestandadeklaration_eldstad.pdf
     2780  10-17-2026 14:26   5_Kontrollplan.pdf
  1870697                     6 files
=== 0117 zip ===
    51728  10-17-2026 14:27   kundguide.pdf
    11266  10-17-2026 14:27   1_Planritning.pdf
    14983  10-17-2026 14:27   2_Fasadritning.pdf
   537334  10-17-2026 14:27   3_Prestandadeklaration_eldstad.pdf
  1353646  10-17-2026 14:27   4_Situationsplan.pdf
     2789  10-17-2026 14:27   5_Kontrollplan.pdf
  1971746                     6 files
=== 0162 zip ===
    51520  10-17-2026 14:27   kundguide.pdf
    11297  10-17-2026 14:27   1_Planritning.pdf
    14825  10-17-2026 14:27   2_Fasadritning.pdf
     2775  10-17-2026 14:27   3_Kontrollplan.pdf
   537334  10-17-2026 14:27   4_Prestandadeklaration_eldstad.pdf
  1051758  10-17-2026 14:27   5_Situationsplan.pdf
  1669509                     6 files
```

Kommunrad ur fasadritningen (pypdf) + antal sidor i kundguide.pdf per kommun:

```
=== 0160 ===
kommun-rad: Täby kommun
kundguide sidor: 1
=== 0188 ===
kommun-rad: Norrtälje kommun
kundguide sidor: 1
=== 0115 ===
kommun-rad: Vallentuna kommun
kundguide sidor: 1
=== 0117 ===
kommun-rad: Österåkers kommun
kundguide sidor: 1
=== 0162 ===
kommun-rad: Danderyds kommun
kundguide sidor: 1
```

Observera-rader på resultatsidan (OBSERVERA tom i alla fem):

```
=== 0160 resultatsida_text ===
MARKE: 5 handlingar klara
OBSERVERA:
=== 0188 resultatsida_text ===
MARKE: 5 handlingar klara
OBSERVERA:
=== 0115 resultatsida_text ===
MARKE: 5 handlingar klara
OBSERVERA:
=== 0117 resultatsida_text ===
MARKE: 5 handlingar klara
OBSERVERA:
=== 0162 resultatsida_text ===
MARKE: 5 handlingar klara
OBSERVERA:
```

Grep i guide_text.txt (eget BankID / Fakturamottagare / Medsökande / Efter startbeskedet):

```
=== 0160 ===
eget BankID: 1
Fakturamottagare: 0
Medsökande: 0
Efter startbeskedet: 1
=== 0188 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0115 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0117 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0162 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
```

0160 saknar Fakturamottagare/Medsökande enligt 154 — godkänt.

falt_steg4.txt per kommun:

```
=== 0160 falt_steg4 ===
forhandsvisning: ok
=== 0188 falt_steg4 ===
forhandsvisning: ok
=== 0115 falt_steg4 ===
forhandsvisning: ok
=== 0117 falt_steg4 ===
forhandsvisning: ok
=== 0162 falt_steg4 ===
forhandsvisning: ok
```

`scripts/e2e_172.py --bas https://startklart.ai` → `output/e2e_prod_177/mobil/` (kopierade filer):

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.7
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.6
vp375_2s nockhojd: - m, forhandsvisning: saknas, sekunder: 2.0
```

`mobil_375.png` öppnad med Read: StartKlart-huvud + Pilotruta ("Du är en del av piloten för StartKlart..."); 5-stegs mätare med steg 4 (Fasad) aktivt; FASADRITNING-rutan visar takform-korten i 2 kolumner (rad 1 Sadeltak+Pulpettak, rad 2 Valmat tak+Platt tak), takbilden ryms helt i varje kort; Vägghöjd 2,7 m, Taklutning 27°, Nockhöjd 4,9 m, Skorstenens höjd över nock 1,0 m + Justera-länkar; "Jag har en egen fasadritning"-länk; FÖRHANDSVISNING-rutan har Förstora-knapp och ritning med långsidevy, gavelvy och situationsplan inom rutan; "Skorstenen står där du placerade eldstaden – Vardagsrum, bottenvåning"-ruta längst ned.

0160 falt_steg2.txt (visar rutor för Åtgärd, Antal våningar, Rökrördiameter):

```
--- falt_steg2 (0160) ---
ÅTGÄRD
VAD VILL DU GÖRA *
FASTIGHET
FASTIGHETSTYP *
ANTAL VÅNINGAR *
ELDSTAD
MODELL
RÖKRÖRDIAMETER (MM) *
KONSTRUKTION ELDSTADEN PLACERAS PÅ
HUR FÖRBRÄNNINGSLUFT TILLFÖRS
RÖKKANAL *
Befintlig skorsten Eldstaden ansluts till en redan befintlig rökkanal
Ny invändig rökkanal Rökkanalen dras inuti byggnaden genom tak
Ny utanpåliggande skorsten Skorstenen monteras på fasaden — kan kräva bygglov inom detaljplan
INSTALLATÖR
FÖRETAGSNAMN *
KONTAKTPERSON
TELEFON
```

Typlistan på produktionssidan innehåller 'Fristående kamin' (grep-count 1):

```
Fristående kamin
1
```

0160 `steg2.png` öppnad med Read: stegmätare med 5 steg (Fastighet/Uppgifter/Planritning/Fasad/Handlingar), steg 2 (Uppgifter) aktivt. ÅTGÄRD "Nyinstallation av eldstad" vald; FASTIGHET "LAHÄLL 12:9 — Täby", FASTIGHETSTYP "Villa/småhus" vald, ANTAL VÅNINGAR "1" vald; ELDSTAD varumärke Contura, modell i8 (dropdown); RÖKRÖRDIAMETER "150" vald; RÖKKANAL "Befintlig skorsten" vald; INSTALLATÖR Testfirma AB, Test Kontakt, 070-000 00 00.

0160 `steg4.png` öppnad med Read: Pilotruta överst; stegmätare med steg 4 (Fasad) aktivt; FASADRITNING-rutan med takform-korten Sadeltak (vald)/Pulpettak/Valmat tak/Platt tak och raderna `Vägghöjd 2,7 m (standard) [Justera]`, `Taklutning 27° (standard) [Justera]`, `Nockhöjd 4,9 m (beräknad) [Justera]`, `Skorstenens höjd över nock 1,0 m (standard) [Justera]`; "Jag har en egen fasadritning"-länk; FÖRHANDSVISNING-rutan med `Förstora`-knapp överst höger och ritningen med långsidevy + gavelvy + planskiss.

0160 fasadritning renderad till PNG via `pypdfium2` (`fasadritning.png`) och öppnad med Read: **Fasad mot väster (långsida) (A)** sadeltak sett rakt på — skorstenen ritas som en liten rektangel framför taket, dess bas möter takfallet som en vågrät linje tvärs över byggnadens tak (Vägg 2,70 m, Nock 4,92 m, Skorsten över nock 1,00 m, Skorstenens topp 5,92 m). **Fasad mot söder (gavel) (B)** triangeltak — skorstenen står rakt på gavelnocken (samma mått). Textrutan Fasadritning: Täby kommun, Lahäll 12:9, Skala 1:100 (A4), 2026-10-17, Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått.

0162 `sista_sidan.png` öppnad med Read: Pilotruta överst; stegmätare med steg 5 (Handlingar) aktivt; "Anmälan krävs (PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked. 5 handlingar klara"; GENERERADE HANDLINGAR-listan med Situationsplan (PDF/PNG), Planritning Skala 1:100 (PDF/PNG), Fasadritning (PDF), Prestandadeklaration eldstad Contura i8 · EN 16510 · 2025-10-15 (PDF), Kontrollplan Förslag till kontrollplan (PDF), Kundguide Steg för steg för dig (PDF); "Ladda ner allt (zip)"-knapp; "SAMMANFATTNING AV UPPGIFTERNA"; Tillbaka/Ny ansökan.

Godkänt per kommun: pilotrutan finns ✓, fasadritning i zip ✓, kundguide 1 sida ✓, forhandsvisning: ok ✓, sista sidan visar handlingarna ✓.

Status: OK.

## EF — montörsflödet stängt (404)

GET / laddar kundflödet (pilotrutans text finns i HTML, grep-count 1):

```
200
1
```

POST /api/mejl/forhandsvisa med giltig body:

```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP:404
```

Utan body → 422 (godkänt):

```
{"detail":[{"type":"missing","loc":["body"],"msg":"Field required","input":null}]}
HTTP:422
```

Status: OK.

## EG — dokumenten (COMMITS)

CLAUDE.md rad 211 uppdaterad: "Produktion kör commit `83586f4` sedan 2026-10-17 (session 177) ... Omfattar session 120–176."

STATUS.md: session 177 överst, 175/176 markerade `deployad 2026-10-17 (session 177)`, session 174 flyttad till arkiv överst. docs/status_arkiv.md: 174 överst (markerad deployad 177 som utredningsskript), 172 markerad deployad 177 som e2e_172.py.

Docs-storlek inom gränsen (CLAUDE.md ≤ 30 000 bytes, STATUS.md ≤ 20 000 bytes):

```
   29992 CLAUDE.md
   17934 STATUS.md
```

Commit + push:

```
[main 2218c43] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 18 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   83586f4..2218c43  main -> main
```

git pull på servern (ingen ombyggnad):

```
Updating 83586f4..2218c43
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 34 ++++++++++++++++++----------------
 docs/status_arkiv.md | 14 +++++++++++++-
 3 files changed, 32 insertions(+), 18 deletions(-)
From https://github.com/MaxWallin/StartKlart
   83586f4..2218c43  main       -> origin/main
```

Status: OK.

## EH — avslut (granska)

pilotklart:

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer:

```
Inga personnummer hittade.
```

kontrollera_integritet:

```
RESULTAT: OK
```

spegla_docs + git_log.txt (sista raden):

```
Speglat 29 filer till /Users/max/StartKlart/output/docs
2218c43 docs: uppdatera CLAUDE.md och STATUS.md
```

server status (stoppad, port 8000 fri):

```
stoppad
port 8000 fri
```

`python3 scripts/granska.py --session 177 --bas 8df323d` → `SKREV /Users/max/StartKlart/output/granskning/177.md`.

Fallna kommandon ur granskningen (alla tidsstämplar):

```
- 2026-10-17T09:11:25Z  exit=2   grep -n ockh /Users/max/StartKlart/startklart/static/index.html  (arv fran tidigare session: fel sokvag — index.html ligger i static/, inte startklart/static/)
- 2026-10-17T09:14:08Z  exit=1   python3 scripts/e2e_172.py --bas https://startklart.ai  (arv fran session 172 — overflow 500ms, lyckades i omforsok 09:15:51)
- 2026-10-17T09:25:48Z  exit=1   lsof -i :8000  (ingen process pa 8000 — forvantad "ingen"-rapport)
- 2026-10-17T11:48:39Z  exit=1   python3 -m playwright install webkit  (arv fran session 174 — "Playwright does not support webkit on mac13", dokumenterat i CLAUDE.md)
- 2026-10-17T11:57:06Z  exit=1   lsof -ti:8000  (ingen process)
- 2026-10-17T12:09:45Z  exit=1   python3 scripts/e2e_prod.py --kommun 0160 --enhet max --ut output/e2e_prod_175  (arv fran session 175 — Playwright TimeoutError pa #eldp2, redovisat i 175 DW)
- 2026-10-17T12:11:16Z  exit=1   lsof -i :8000  (ingen process)
- 2026-10-17T13:04:15Z  exit=1   lsof -ti:8000  (ingen process)
- 2026-10-17T14:21:20Z  exit=1   ssh root@89.167.47.25 docker compose logs --since 10m web | grep -c -E ERROR|Traceback  (grep -c returnerade "0" — exit 1 betyder "inga trafftar", vilket var det onskade; 0 ERROR/Traceback i loggen)
- 2026-10-17T14:21:41Z  exit=1   python3 scripts/e2e_prod.py --kommun 0160 --rokkanal befintlig --ut output/e2e_prod_177/0160  (STOPP: fasadsteget visas men inga fasadparametrar — script krav --takform; retried OK 14:23:32 med --takform sadeltak)
- 2026-10-17T14:22:16Z  exit=1   python3 scripts/e2e_prod.py --kommun 0160 --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0  (fasadfalten dolda — spec sade "tryck inte Justera om skriptet klarar sig utan"; retried OK 14:23:32 med bara --takform)
- 2026-10-17T14:31:55Z  exit=1   command -v pdftoppm; which pdftoppm  (pdftoppm saknas pa Mac — anvande pypdfium2 istallet)
- 2026-10-17T14:32:01Z  exit=1   python3 -c from pdf2image import convert_from_path  (pdf2image saknas som paket — anvande pypdfium2 istallet)
- 2026-10-17T14:34:16Z  exit=141 git log --oneline main  (SIGPIPE fran pipe till grep — grep-sidan avslutade innan git log, radorna fore grep-tracket levererades korrekt)
- 2026-10-17T14:39:33Z  exit=1   lsof -i:8000  (port fri — forvantat efter server stop)
```

Status: OK.

---

## HEAD lokalt / origin/main / VPS

- HEAD lokalt: `2218c43` (docs-commit)
- origin/main: `2218c43`
- VPS /opt/startklart: `2218c43` (docker-containern på `83586f4` eftersom docs-git pull inte triggade `docker compose up -d --build`)

## Förslag

1. Komplettera `scripts/e2e_prod.py` så `--vagghojd/--taklutning/--skorsten-over-nock` fyller standardvärden utan att försöka klicka Justera (idag faller skriptet om de anges men fasadsteget inte öppnade Justera — syns i 14:22:16 ovan).
2. Lägg till `scripts/e2e_prod_<NNN>.py --mobil` eller flagga så mobil-bevisen hamnar direkt under `output/e2e_prod_<NNN>/mobil/` utan manuell `cp` från `output/e2e_172/`.
3. Mät retry/pool-kwargs i produktion över natten — rate på `psycopg.pool - discarding closed connection` + raden `startklart.db - DB-fel pa forsta forsok, provar en gang till` i loggen bevisar att keepalives/max_lifetime slår in.
