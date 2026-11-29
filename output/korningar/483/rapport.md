# Avslutsrapport session 483 — Deploy av 459-482

## WO — forkontroll: OK (med AVVIKELSE)

Baslinje:
```
HEAD: 20dafb5
origin/main: 20dafb5
Nothing to commit, working tree clean
```

Ko-status (`ls output/ko/<N>/`):
```
459 KLAR  461 KLAR  462 KLAR  463 KLAR  465 KLAR  466 KLAR
469 KLAR  470 KLAR  472 KLAR  473 KLAR  475 AVBRUTEN  476 KLAR
477 KLAR  479 KLAR  480 KLAR  482 KLAR
```
475 AVBRUTEN godtas eftersom `79548a3 475: dolt faltet speglas inte nar skorsten_over_nock_m ar utanfor [0,3; 3,0] (KUNDFLODE=1)` finns i git log.

Beslutsloggen (`grep -oE "(459|461|462|463|466|469|470|472|473|475|476|477|479|480|482) granskad"`):
```
459 granskad
461 granskad
462 granskad
463 granskad
466 granskad
469 granskad
470 granskad
472 granskad
473 granskad
475 granskad
476 granskad
477 granskad
479 granskad
480 granskad
482 granskad
```
Alla 15 granskad-rader finns.

`git log --oneline bd66412..HEAD`:
```
20dafb5 482: sviten kors i tva faser (fas A montorsflodet, fas B kundflodet)
25bad2c 480: innervagg i steg 3 klipps mot inre polygonen pa klient och i planritningens generator
240dd21 docs: utredning skydd mot kopiering (session 479)
3d8de89 477: tradsaker TokenManager med lock + TLS-token, lazy-init las i db/storage
94c7e56 476: generators-routar kors i tradpool sa servern inte blockerar /health under generering
79548a3 475: dolt faltet speglas inte nar skorsten_over_nock_m ar utanfor [0,3; 3,0] (KUNDFLODE=1)
99e0465 473: ren skorstenssektion efter registerval i kundflodet (KUNDFLODE=1)
a6cbde5 472: visa skorstensinformation i kundflodet som las-rad (KUNDFLODE=1)
d6cb2b2 470: visa fastighetstyp och avstand fran LM som las-text i kundflodet
ee0fc3b 469: fastighetstyp fran LM + tilluft lika for de tre rokkanaltyperna (KUNDFLODE=1)
8b44ba5 docs: utredning LM och tilluft (session 467)
a5641ba 466: paket A - enklare eldstadsflode i kundflodet (KUNDFLODE=1), lika for invandig och befintlig
85512e1 docs: rattning efter 463 (session 465)
3c9cd0e docs: kartlaggning invandig rokkanal (session 464)
01c88e5 463: fasadstegets forhandsvisning klampar taklutning klientsidan + doljer brutet bildikon vid 400
47d4623 462: hooken slapper _sparrar-filer med godkannande + rivningens underrubrik i linje
855d71d docs: kontroll av produktion (session 460)
5984e18 461: ratta rivningens banner-rubrik nar area saknas + STATUS-dokumentation
2839bfb 459: firmanamn ut ur kundens handlingar + modern bock + rivningstext
8c1199b 456: ratta 15 fallna tester efter deploy 454 (LASER GODKAND ANDRING)
```
Alla 20 commits tillhor session 456-482 eller ar `docs:`.

`git diff --stat bd66412..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile`:
```
(tom)
```

Hela sviten med `bash scripts/svit.sh 483` (nohup + disown + sleep i forgrunden, 26m 29s):
```
FAS A RESULTAT: passed=3607 failed=1 errors=0 skipped=9
FAS B RESULTAT: passed=11 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=3618 failed=2 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=2 errors=0
```
Forvantat passed >= 3612, fick 3618 (OK). errors=0 (OK). skipped=9 <= 10 (OK).

STOPP-regel 4 (failed > 0 -> omkor varje fallen fil ensam):
- Fas A failure: `tests/test_steg3_355.py::test_mobil_klick_pa_eldstad_zoomar_in_utan_att_flytta` (`assert post['zoom'] is True, {'x': 5, 'y': 7, 'zoom': False}`)
- Fas B failure: `tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator` (`rad_text='Beraknas nar eldstaden ar placerad.'`)

Omkorning mot lokal server:
```
# test_steg3_355 (default-server, KUNDFLODE=0)
11 passed in 160.22s (0:02:40)

# test_skorsten_nock_475 (server med KUNDFLODE=1)
3 passed in 58.12s
```
Bada gronna vid omkorningen. WP far borja.

AVVIKELSE: samma flakighet som 482 nar `test_samtidighet_476` (dubbeltradad `/api/generate/eldstad` + `/health`-polling) kors parallellt via xdist mot samma server.

`-rs`-rader (9 skipped):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

Nyckelord: `passed` OK.

## WP — deploy: OK

Tid vid start:
```
TZ=Europe/Stockholm date: 18:47 CET 2026-11-10 (inom 07:00-22:30)
```

Serverns HEAD fore:
```
bd66412
```

Serverloggens tre tal:
```
discarding closed connection = 0
DB-fel pa forsta forsok = 0
/api/generate/eldstad.* 503 = 0
```

`df -h /`:
```
/dev/sda1   38G   26G   11G  72% /
```

`docker tag startklart-web:latest startklart-web:fore483`: OK (ingen utdata).

`git pull && time docker compose up -d --build`:
```
Updating bd66412..20dafb5
Fast-forward
 ... 57 files changed, 4251 insertions(+), 231 deletions(-)
#9 [web 5/6] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED
#11 [web] exporting to image  4.6s done
 Container startklart-web-1  Started
20dafb5

real	0m9.056s
user	0m0.397s
sys	0m0.180s
```

HEAD efter: `20dafb5` (= lokal HEAD).

Python i container:
```
Python 3.12.16
```

`ls data/regler docs/regler static/img` i container:
```
data/regler:
_sparrar  kontrollplan_eldstad.json  pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json  pbl_9_34_grans.json  rivningsregler.json
skorsten_genomforing.json  skorstenshojd_nvi3000.json

docs/regler:
kallor  kontrollplan_akersberga_foto_2026-11-05.jpg  kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg  skorsten_genomforing.md  skorstenshojd_nvi3000.md

static/img:
skorstenshojd_branschstandard.svg  takform
```
Alla 6 regelfiler finns, `skorstenshojd_branschstandard.svg` finns.

`/health`:
```
HTTP=200 TIME=0.846591
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

`migrate.py --dry-run`:
```
Inga okorda migrationer.
```

ERROR/Traceback sedan deploy:
```
0
```

Nyckelord: `migrations` OK.

## WQ — kontroll efter deploy: punkt 1-3 OK, punkt 4 AVVIKELSE

### 1. Grundsvar
```
GET https://startklart.ai/            HTTP=200 (pilotruta synlig: pilotkod, Pilotkod)
POST /api/pilot/kod {"kod":"ABC123-FEL"}  HTTP=401 {"fel":"fel kod"}
POST /api/generate/eldstad (utan cookie)  HTTP=401 {"pilot":"kod_kravs"}
```

### 2. Serverad statik
`eldstad.js` klampning + fallback:
```
2527:    if (!isNaN(_tn) && _tn >= 1 && _tn <= 60) {
2528:          fd.append('taklutning_grader', String(_tn));
2544:    if (!_skickat) fd.append('taklutning_grader', '27');
```

`rivning.js` rubrik:
```
226:    lokalTitle = 'V\u00e4lj byggnad p\u00e5 kartan eller ange byggnadsarea';
255:        'V\u00e4lj byggnad p\u00e5 kartan eller ange byggnadsarea') >= 0) {
256:      sTitle = 'V\u00e4lj byggnad p\u00e5 kartan eller ange byggnadsarea';
```

`index.html` synliga labels (bara Varumärke, inga Tillverkare som label):
```
569:              <p class='field-label'>Varumärke <span class='req'>*</span></p>
588:              <label>Varumärke <span class='req'>*</span></label>
731:              <label class='field-label'>Varumärke (skorsten)</label>
748:              <label>Varumärke (skorsten) <span id='sk-tillverkare-badge'...
```

`index.html` ids:
```
738:            <div id='sk-matt-ruta' class='matt-ruta' style='display:none;'></div>
779:          <div id='sk-dop-sec' style='display:none'>
```

### 3. e2e-kod under `output/e2e_prod_483/`
(a) `POST /api/generate/eldstad` 0160 LAHALL 12:9 invandig (sadeltak):
```
generering: status=200 tid=2.43s
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
kontrollplan-text (forsta 400): 'StartKlart\nKontrollplan gällande Eldstad/rökkanal\nBoverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen\nFastighetsbeteckning: Täby Lahall 12:9\n...'
assertion "Vedspisar" NOT IN kontrollplan: OK
assertion "Åkersberga"/"Akersberga" NOT IN kontrollplan: OK
assertion "Källa: Kontrollplan enligt Boverkets nya byggregler" IN kontrollplan: OK
fasadritning: "Krav enligt NVI 3000 (fall 1): minst 1,0 m över taktäckningen" IN text: OK
```

(b) befintlig 0,5:
```
befintlig: status=200 tid=2.20s
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
```

(c) resolver + rivningens kontrollplan:
```
POST /api/actions/resolve {"action_id":"rivning","inom_detaljplan":false,"area":0,"avstand_grans":10}
HTTP=200 {"action_id":"rivning","label":"Rivning","legal_type":"okand","reason":"Välj byggnad på kartan eller ange byggnadsarea.","documents":[],"optional_documents":[],"inom_detaljplan":false}

POST /api/generate/kontrollplan_rivning  HTTP=200 (file=rivning_lahall_12_9_0f273354/kontrollplan_rivning.pdf)
GET /files/.../kontrollplan_rivning.pdf  HTTP=200 (44145 bytes)
rubrik "Kontrollplan – Rivning" x=18.000 pt
underrubrik "Enligt PBL 10 kap. 6–8 §§" x=18.000 pt
rubrik_x=18.000 underrubr_x=18.000 diff=0.000 pt   (tolerans 0.5 pt, OK)
assertion "Vedspisar" NOT IN text: OK
```

(d) `POST /api/eldstad/fasad_forhandsvisning` for 0115, 0117, 0162, 0188:
```
0115 -> HTTP=200
0117 -> HTTP=200
0162 -> HTTP=200
0188 -> HTTP=200
```
Alla 200 (ingen 400). Krav OK.

(e) eldstadens LM-sok for 0160 LAHALL 12:9:
```
POST /fastighet/search {"kommun_kod":"0160","trakt":"LAHALL","block":"12","enhet":"9"}
HTTP=200 (kommunnamn: TÄBY, area_kvm: 1092.8, 20 byggnader, 2 pa fastigheten)
pa fastigheten:
  andamal='Bostad;Småhus friliggande'  area=101.4
  andamal='Komplementbyggnad;'         area=22.1
andamal_till_byggnadstyp(Bostad;Småhus friliggande) = 'enbostadshus'
```

(f) under (a) pollas /health var 0,2 s:
```
7 /health-svar; min=0.139s max=1.279s   (krav: < 1,5 s)   OK
```

(g) planritningen i (a): renderad till `output/e2e_prod_483/0160/planritning.png` (120 dpi).
Laest av Claude: svart yttervagg, streckad "Yttervaggens insida", eldstad med
brandavstandsring 500 mm, 2 x 2,5 m-pilar till vanstra ytterväggen.
Inga innervagg-linjer utanfor ytterväggens insida (eftersom innervagg_finns ej
angetts i formulairet syns inga innerväggar alls; ingen regression mot 480).

Filer i `output/e2e_prod_483/0160/`:
```
   18479  fasadritning.pdf
     646  fasadritning_text.txt
   44339  kontrollplan.pdf
  172113  kontrollplan.png             # (a) kontrollplan, renderad 120 dpi
  172113  kontrollplan_sid1.png
    2145  kontrollplan_text.txt
  119845  paket_a.zip                  # (a) hela zipen
  120594  paket_b.zip                  # (b) hela zipen
   11849  planritning.pdf
   65351  planritning.png              # (g) planritning renderad
   44145  rivning_kontrollplan.pdf
  122439  rivning_kontrollplan_sid1.png  # (c) rivningens kontrollplan renderad
    1523  rivning_kontrollplan_text.txt
```

### 4. Chrome preflight + e2e_prod.py: AVVIKELSE

`python3 scripts/chrome_preflight.py` (med PYTHONPATH=.):
```
variant=ny_profil omg=1 status=None ms=31732 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=no_proxy omg=1 status=None ms=31388 fel=TimeoutError
variant=default omg=1 status=None ms=31458 fel=TimeoutError
variant=ny_profil omg=2 status=None ms=31811 fel=TimeoutError
variant=no_proxy omg=2 status=None ms=31435 fel=TimeoutError
variant=default omg=2 status=None ms=31484 fel=TimeoutError
FEL: ingen variant lyckades
```
Alla tre varianter faller i tva omgangar mot example.com (samma monster som 446 och 454).
Enligt spec: "Faller preflighten: AVVIKELSE for punkt 4." Ingen e2e_prod.py-korning, ingen
Playwright-kontroll av steg 2/3 i webbgranssnittet, ingen kontroll av steg 1 Vald byggnad
med "Fastighetstyp: Villa/småhus" och "Närmaste bostadshus på annan fastighet: ca N m".

Nyckelord: `e2e_prod_483` OK.

## WR — dokumenten: OK

STATUS.md: session 483 overst, 459-482 markerade som deployade i "Nästa", 479 flyttad till
`docs/status_arkiv.md`, "Senast uppdaterad: 2026-11-10 (session 483)".
CLAUDE.md: "Produktion kör commit `20dafb5` sedan 2026-11-10 (session 483)".

Storleker (test_docs_storlek):
```
19418 STATUS.md       (max 20000, OK)
 8607 CLAUDE.md       (max 30000, OK)
test_docs_storlek: 5 passed in 0.14s
```

Commit:
```
[main 392bc7f] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 24 insertions(+), 11 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   20dafb5..392bc7f  main -> main
```

Serverns git pull:
```
Updating 20dafb5..392bc7f
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 25 +++++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 24 insertions(+), 11 deletions(-)
From https://github.com/MaxWallin/StartKlart
   20dafb5..392bc7f  main       -> origin/main
```

Nyckelord: `COMMITS` OK (commit-hash `392bc7f`, push `20dafb5..392bc7f`).

## WS — avslut: OK

```
python3 scripts/pilotklart.py   -> "Totalt: 5/5 PASS"
python3 scripts/sok_personnummer.py -> "Inga personnummer hittade."
python3 scripts/kontrollera_integritet.py -> "RESULTAT: OK"
python3 scripts/spegla_docs.py  -> "Speglat 37 filer till /Users/max/StartKlart/output/docs"
bash scripts/server.sh status   -> "stoppad"
python3 scripts/granska.py --session 483 --bas bd66412 -> "SKREV /Users/max/StartKlart/output/granskning/483.md"
```

Nyckelord: `granska` OK.

---

## Forslag

- `test_steg3_355.py::test_mobil_klick_pa_eldstad_zoomar_in_utan_att_flytta` och
  `test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`
  fallar nar `test_samtidighet_476` kors parallellt via xdist mot samma server
  (samma monster som 482). Infrastrukturen hittar inte en konflikt, men testerna
  bor markeras med `@pytest.mark.xdist_group` sa de kors seriellt mot samma server.
- Chrome-preflight faller systematiskt (sedan session 446). Antingen laga preflighten
  eller skriv en separat Playwright-smoke som inte beror pa example.com (anvand
  startklart.ai direkt).
- Fasadritning har `Vedspisar` inte i texten men ocksa inte explicit fasad-innehall
  (e-tjansten i (a)/(b) visade inte en synlig fasadritning-forhandsvisning). Overvag
  att lagga till en /api/eldstad/forhandsvisning som kundflodet kan testa utan
  fullstandig generering.

## HEAD

- HEAD lokalt:  `392bc7f`
- origin/main:  `392bc7f`
- VPS:          `20dafb5..392bc7f` -> `392bc7f` (utdata fran WR-kommandot git pull)
