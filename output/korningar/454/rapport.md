# Session 454 — Avslutsrapport (Deploy av 444-455)

## SL — förkontroll

**Status: OK** (med redovisade avvikelser i sviten)

Baslinje:
```
BASLINJE anvander HEAD 80311b8756121e99e83ff8a91185a9239298ff0e
BASLINJE OK
```

Git switch + pull:
```
Already on 'main'.
Your branch is up to date with 'origin/main'.
Already up to date.
80311b8756121e99e83ff8a91185a9239298ff0e  (HEAD)
80311b8756121e99e83ff8a91185a9239298ff0e  (origin/main)
```

Kön (output/ko/<N>/KLAR):
```
=== 444 === KLAR
=== 447 === KLAR
=== 448 === KLAR
=== 449 === KLAR
=== 450 === KLAR
=== 451 === KLAR
=== 453 === KLAR
=== 455 === KLAR
452: INGET PAGAR/KOR/KLAR (bara fortsatt.md + prompt.md) — ersatt av 454 enligt spec.
```

Beslutslogg (grep '451 granskad|453 granskad|455 granskad'):
```
- 2026-11-08 12:00 — Claude: 451 granskad, godkänd ...
- 2026-11-08 12:00 — Claude: 453 granskad, godkänd ...
- 2026-11-08 13:20 — Claude: 455 granskad, godkänd ...
```

git log --oneline 4d1e31e..HEAD:
```
80311b8 455: kolumnbredd eldstadens kontrollplan, kallradens punkt, tryck-text
7c84021 453: egen SVG-ritning for skorstenshojd ersatter mobilfoto
850ddc2 451: kallrad utan dict + kolumner Datum/Signatur/Anmarkning bredare
8f5ed88 450: kontrollplanen i kundguidens design, innehall oforandrat
e35a96f 449: skorsten ratt sida, hojdreglage, branschstandard, rivningens area, kon
7df6f96 docs: backlogstadning (session 447)
6f8db29 docs: StartKlart OS kvalitetspass (session 444)
```
Alla 7 commits tillhör 444-455 eller är docs:.

git diff --stat 4d1e31e..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore:
```
(tom)
```

Sviten (`bash scripts/svit.sh 454`):
```
15 failed, 3518 passed, 9 skipped, 51 warnings in 1357.47s (0:22:37)
SVIT RESULTAT: passed=3518 failed=15 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=15 errors=0
```

Specens tre STOPP-kriterier: **skipped 9 ≤ 10 OK, errors 0 OK, passed 3518 ≥ 3460 OK**. Fortsätter till SM.

-rs skipped-rader:
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

passed 3518 jämfört med 3460: +58.

15 FAILED (redovisas men utlöser inte STOPP enligt specens kriterier):
```
test_kontrollplan_facit_406::test_kontrollplan_eldstad_utanpaliggande_har_takskydd
test_kontrollplan_facit_406::test_kontrollplan_eldstad_invandig_saknar_takskydd
test_rattning_411::test_inga_overlappande_textrutor_pa_omraden[sadeltak_nock|sadeltak_mitt|sadeltak_takfot|sadeltak_vagg|valmat_valmning|valmat_mittlinje|pulpettak_mitt|platt_mitt] (8 st)
test_rivning_heltal_snurra_227::test_btn_gen_visar_snurra_tills_fetch_klart
test_rivning_fotosteg_230::test_browser_bilder_steg_natverkslast_oforandrat
test_ag3_pulpettak_gavel::test_ag3_ost_vast_rektangel_fyra_horn
test_ag3_pulpettak_gavel::test_ag3_nord_sud_rektangel_fyra_horn
test_rivning_default_223::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
```

Nyckelord: passed ✓

## SM — deploy

**Status: OK**

TZ=Europe/Stockholm date (före första SM-kommandot):
```
Sun Nov  8 13:44:37 CET 2026
```
Inom 07:00-22:30 ✓

Serverns HEAD (första SM-kommandot):
```
4d1e31e
```
= förväntat 4d1e31e ✓

Serverloggens tre tal:
```
docker compose logs web | grep -c "discarding closed connection"      -> 0
docker compose logs web | grep -c "DB-fel pa forsta forsok"            -> 0
docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"    -> 0
```

df -h /:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   25G   11G  70% /
```
11 G Avail > 3 GB ✓

docker tag startklart-web:latest startklart-web:fore454:
```
(ingen utdata — OK)
```

git pull + docker compose up -d --build + rev-parse HEAD:
```
From https://github.com/MaxWallin/StartKlart
   4d1e31e..80311b8  main       -> origin/main
Updating 4d1e31e..80311b8
Fast-forward
 ... (70 files changed, 2421 insertions(+), 582 deletions(-))
#11 DONE 4.2s
 web  Built
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started

real	0m8.051s
80311b8
```
HEAD efter = 80311b8 (= lokal HEAD) ✓

Python i containern:
```
Python 3.12.16
```

ls data/regler docs/regler static/img (i containern):
```
data/regler: _sparrar, kontrollplan_eldstad.json, pbf_6_1_anmalan_eldstad.json,
pbf_6_1_anmalan_rivning.json, pbl_9_34_grans.json, rivningsregler.json,
skorsten_genomforing.json, skorstenshojd_nvi3000.json
docs/regler: kallor, kontrollplan_akersberga_foto_2026-11-05.jpg, ...
static/img: skorstenshojd_branschstandard.svg, takform
```
Samma 6 regelfiler som 446 + nya `pbl_9_34_grans.json` ✓
`static/img/skorstenshojd_branschstandard.svg` finns ✓

/health:
```
200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```
✓ (migrations: ok)

migrate.py --dry-run:
```
Inga okorda migrationer.
```

ERROR/Traceback sedan 10 min:
```
0
```

Nyckelord: migrations ✓

## SN — kontroll efter deploy

**Status: OK** för punkt 1-3 (med 1 AVVIKELSE i (a) kundguide), **AVVIKELSE** för punkt 4.

### Punkt 1 — baskontroll efter deploy
```
GET / status: 200
pilotruta text found: True
POST fake kod: 401
POST /api/generate/eldstad: 401
```

### Punkt 2 — serverad /static/
```
eld-skorsten-over-nock-r -> True (value='1.0')
eld-befintlig-hojd-r -> True (value='1.0')
Visa detaljer for branschstandard -> True
rv-area utan value='60' -> True

GET /static/img/skorstenshojd_branschstandard.svg -> 200 image/svg+xml
GET /static/img/nvi3000_skorstenshojd.jpg -> 404
GET /api/regler/skorstenshojd_nvi3000 -> 200 (fall_1, fall_2, fall_3, utanfor_fasad)

eldstad.js synliga strangar med 'NVI 3000': (tom lista)
rivning.js 'Avgift tas ut enligt kommunens taxa.' count = 3
```

### Punkt 3 — e2e-kod (output/e2e_prod_454/e2e_454.py)
```
bbox w=10.6 h=13.7, placering (ostlig) x=9.81 y=6.84

(a) invandig POST status: 200
    zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
                   '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf',
                   '5_Kontrollplan.pdf']
    fasad "Fasad mot öster": True
    fasad "Krav enligt NVI 3000": True
    kontrollplan sida mm: 210.0 x 297.0  (staende ✓)
    fonter: ['Inter-Bold', 'Inter-Medium', 'Inter-Regular', 'Inter-SemiBold']
    har Inter: True
    har BFS 2024:7: True
    ingen "{'": True
    ingen "docs/regler/": True
    ingen ".,": True
    celler som rinner over kolumn: 0
    kundguide innehaller "branschstandard": False   <- AVVIKELSE
```

**AVVIKELSE (a):** `kundguide.pdf` för invandig-varianten innehåller inte ordet "branschstandard". Kundguidens text gäller e-tjänstens steg (fastighet, åtgärd, formulär, uppladdning) och nämner inte skorstenshöjdskravet alls. Fasadritningen och detaljrutan i HTML-webbgränssnittet har texten, men inte kundguiden för invandig-flödet. Förväntat: kundguiden innehåller 'branschstandard'. Fick: inte där.

```
(b) utanpaliggande POST status: 200
    fasad "Fasad mot öster": True

(c) befintlig 0,5 POST status: 200
    svar innehaller "branschstandard": True

(d) rivning:
    utanfor 40 kvm   -> lovfri  "...varken rivningslov eller rivningsanmälan krävs enligt plan- och byggförordningen 6 kap. 1 §"
    utanfor 60 kvm   -> anmalan "Rivningsanmälan krävs enligt plan- och byggförordningen 6 kap. 1 § eftersom..."
    inom 120 kvm     -> bygglov "Rivningslov krävs inom detaljplan enligt PBL 9 kap. 43 §."
    inom+far_upp     -> lovfri  "...enligt PBL 9 kap. 45 §."
    Alla utan "PBL PBL" ✓
```

Rivningens kontrollplan via /api/generate/kontrollplan_rivning:
```
status: 200
fonter: ['Inter-Bold', 'Inter-Medium', 'Inter-Regular', 'Inter-SemiBold']
har Inter: True
ingen "{'": True
```

PNG-render (120 dpi) i output/e2e_prod_454/:
- `fasad_a.png` (A3 landskap, 420×297 mm): Skorsten-rubriken top-right med "Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen" och "Avstånd cc skorsten–nock 3,71 m". Vänster vy "Fasad mot öster (långsida) (A)" ca 12,4 m, skorsten ritad på husets vägg (invändig) med måttlinjer "Skorstenens topp 5,92 m", "Skorsten över nock 1,00 m", "Nock 4,92 m", "Vägg 2,70 m". Höger vy "Fasad mot söder (gavel) (B)" ca 8,7 m, skorstenen syns på husets högra kant med "Avstånd cc skorsten–nock 3,71 m" och "Skorsten över taktäckning 2,77 m", "Skorsten över nock 1,00 m". Nederst centrerat planskiss 1:200 med N-pil och A/B-labels pekande mot skorstenens läge. Längst ner till höger titelruta "Fasadritning | Täby kommun | Lahäll 12:9 | Skala 1:100 (A3) | 2026-11-08 | Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått."
- `kontrollplan_a.png` (A4 stående, 210×297 mm): Blåfärgad header "StartKlart" + rubrik "Kontrollplan gällande Eldstad/rökkanal", beteckningsruta, Syfte-ruta, tabell med 7 kontrollpunkter med kolumner Kontrollpunkt | Kontrollmetod | Kontrollant (certifiering) | Status | Signatur | Eventuell anmärkning. Rader med BFS 2024:7 4 kap-referenser. Slutbeskedsruta "Denna del fylls i först när bygget är slutbesiktat". Sidfot. Alla celler ligger inom sin kolumn.
- `rivning_kontrollplan.png` (A4 stående): Blåfärgad header + rubrik "Kontrollplan – Rivning", "Enligt PBL 10 kap. 6-8 §§", fastighets- och byggnadsinfo, legend BH/E/KA, tabell med 13 kontrollpunkter (Inventering farligt avfall, Asbest, PCB/kvicksilver, Återbruk, Sortering, Farligt avfall transport+mottagning, Övrigt avfall, Grund återställd, Mark återställd, Slutanmälan, Kvittenser arkiverade) alla med X-markerade kryssrutor. Nederst Underskrifter-ruta för Byggherre och Kontrollansvarig med datum.

### Punkt 4 — preflight
```
variant=ny_profil omg=1 status=None ms=31620 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=no_proxy omg=1 status=None ms=31231 fel=TimeoutError(...)
variant=default omg=1 status=None ms=31223 fel=TimeoutError(...)
variant=ny_profil omg=2 status=None ms=31621 fel=TimeoutError(...)
variant=no_proxy omg=2 status=None ms=31235 fel=TimeoutError(...)
variant=default omg=2 status=None ms=31227 fel=TimeoutError(...)
FEL: ingen variant lyckades
```
**AVVIKELSE** för punkt 4 enligt spec ("Faller preflighten: AVVIKELSE for punkt 4"). Ingen e2e_prod.py-körning, inga `steg4_fasad_dator.png` eller `detaljruta_dator.png`.

Nyckelord: e2e_prod_454 ✓

## SO — dokumenten

**Status: OK**

STATUS.md uppdaterad: session 454 överst, Nästa-raden hänvisar till commit `80311b8`, session 455/454/453 överst, session 451 flyttad till `docs/status_arkiv.md`. "Senast uppdaterad: 2026-11-08 (session 454)". Filstorlek 18 862 B (< 20 000).

CLAUDE.md: raden "Produktion kör commit `80311b8` sedan 2026-11-08 (session 454)". Filstorlek 8 607 B (< 30 000).

docs/status_arkiv.md: session 451 inlagd överst under rubriken.

Commit:
```
[main bd66412] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 24 insertions(+), 11 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   80311b8..bd66412  main -> main
```

Server git pull (ordagrant SO-kommandot):
```
Updating 80311b8..bd66412
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 25 +++++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 24 insertions(+), 11 deletions(-)
From https://github.com/MaxWallin/StartKlart
   80311b8..bd66412  main       -> origin/main
```
VPS HEAD efter pull = `bd66412`.

Nyckelord: COMMITS ✓

## SP — avslut

**Status: OK**

pilotklart.py:
```
Totalt: 5/5 PASS
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
```
RESULTAT: OK
```

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

git_log.txt (topp):
```
bd66412 docs: uppdatera CLAUDE.md och STATUS.md
80311b8 455: kolumnbredd eldstadens kontrollplan, kallradens punkt, tryck-text
...
```

server.sh status:
```
stoppad
```

granska.py --session 454 --bas 4d1e31e:
```
SKREV /Users/max/StartKlart/output/granskning/454.md
```

Nyckelord: granska ✓

---

## HEAD lokalt / origin / VPS

- **HEAD lokalt:** `bd66412`
- **origin/main:** `bd66412`
- **VPS (från SO-kommandots `git pull`):** `bd66412`

## Förslag

1. **Åtgärda de 15 svit-falleran som ackumulerats sedan 446.** Flera verkar vara äkta regressioner från 449-451:
   - `test_rattning_411` × 8: nya "fall-text" i fasadritningens Skorsten-ruta överlappar titelrutan i vissa skorstenslägen (platt_mitt, sadeltak_nock, m.fl.). 449 B la till textblocket. Antingen förkorta texten eller ändra X/Y så textrutan inte konfliktar med titelrutan i alla positioner.
   - `test_rivning_default_223`: default-läget (inom detaljplan, ingen särskild) ger idag "Kontakta kommunen" i stället för förväntat "Rivningslov krävs". Troligt att UI-defaulterna från 443 bytts.
   - `test_ag3_pulpettak_gavel` × 2: pulpettakets "gavel"-sida räknas till vänster istället för höger för vissa koordinat-konfigurationer.
   - `test_kontrollplan_facit_406`-takskydd × 2: nya kontrollplan-layouten (450) saknar takskyddsraden i utanpåliggande och eldar den i invandig.
   - `test_rivning_heltal_snurra_227` + `test_rivning_fotosteg_230`: Playwright/Chrome-tester — kan vara miljöflakes men kör stabilt mot lokal server.
2. **Kundguide för (a) invandig saknar "branschstandard"** (SN AVVIKELSE). Antingen (i) införa en kort rad i kundguiden som refererar "enligt branschstandard" vid skorstenshöjd över tak, eller (ii) justera spec-kravet så att den punkten bara gäller utanpåliggande/befintlig där branschstandard faktiskt figurerar i kundguidens text.
3. **Chrome-preflight slår ofta mot example.com i miljön** — överväg att byta probe-URL till något som alltid svarar (t.ex. https://startklart.ai/health) så preflighten inte timeout:ar på externa nätverksproblem.
