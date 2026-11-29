# Session 565j — Deploy av 562-562c, 565-565d, 565g, 565i, 567, 567b/d, 567c, 567e, 567f

Spec `output/spec/565j_deploy_a_matt.md` (5651 B). Max 'DEPLOY_GODKAND' 2026-11-19 (11:36, 13:50, 14:35, 16:35). Serverns HEAD fore = `c850042` (V ur 561c-rapport), tagg `startklart-web:fore565j`.

## ANC — förkontroll

- **Kön:** OK. `output/ko/562,565,565b,565d` KLAR; `output/ko/562b,562c,565c,565g,565i,567,567b,567c,567d,567e,567f` AVBRUTEN. Rapportens sista rad: 562b, 562c, 565, 565b, 565c, 565d, 565g, 565i, 567, 567c, 567d, 567f alla `SAMLAT: OK`. 567b och 567e `SAMLAT: STOPP` (slutfördes i 567d resp 567f per spec).
- **git log V..HEAD:**
```
573dfe9 NVI-rad i fasadsteget / test 475 (567f)
52bcc43 Ratta 10 fel fran deploy 565h (567e)
f097197 Fasad: eldstad och rokkanal ritas alltid (567c)
9b1df51 Skorstenshojd: sista resterna av gamla regeln bort (567b+567d)
95f151c Skorstenshojd: bara NVI 3000, gamla regeln borttagen (567)
9e07e9d Planritning: pil_resultat ater korrekt, 531 yttervagg utanfor (565i)
4483b83 Ritningar: ratta regressioner fran 565-serien (565g)
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
1945b09 Fasad: vinkel vid takfot, rokkanal schematisk (565c)
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
```
Alla 14 commits tillhör 562, 562b, 562c, 565, 565b, 565c, 565d, 565g, 565i, 567, 567b+d, 567c, 567e, 567f. Inga docs-commits.
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
 data/regler/_sparrar/kanda_forekomster.json | 8 +++++++-
 1 file changed, 7 insertions(+), 1 deletion(-)
```
Bara `data/regler/_sparrar/kanda_forekomster.json` (567e, Max Regelandring godkand 19:40). OK.
- **Sviten:** `bash scripts/svit.sh 565j` (pgrep tomt före start). `FAS A START` loggad en gång.
```
FAS A RESULTAT: passed=3908 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3984 failed=1 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=1 errors=0
```
Fallet = `tests/test_etiketter_overlapp_362.py` (undantag, får gå grönt på andra omkörningen max 2). Omkörning lokalt (MEJL_TRANSPORT=mock):
```
4 passed in 51.18s
```
AVVIKELSE enligt sviten, men undantaget är explicit tillåtet. passed 3984 > 3930.
- **Svitlogg:** `SVIT MEJL_TRANSPORT=mock`. Fas B-servern startades `KUNDFLODE=1`.
- **Separata testfiler (default-server MEJL_TRANSPORT=mock):**
```
318 passed, 4 skipped, 24 warnings in 188.17s (0:03:08)
```
(files: `test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, test_pdf_layout_370, test_skorstenshojd_544, test_not_under_nock_496, test_fasad_nvi3000_408, test_mejl_vakt_555, test_tak_fyllning_556, test_skorsten_hojd_559, test_hojdreglage_449, test_output_dir_560, test_db_pool_timeout_560, test_a_matt_562, test_sparr3_utkast_434, test_genomforing_410, test_etiketter_overlapp_362, test_planritning_565, test_innervagg_etikett_361, test_skorsten_bara_nvi_567, test_fasadritning_tva_blad_501, test_rattning_411, test_regelgaranti_434, test_fasad_steg2, test_e2e_prod_194`).
- **KUNDFLODE=1-server (MEJL_TRANSPORT=mock):**
```
45 passed, 6 warnings in 175.93s (0:02:55)
```
(files: `test_mejl_kund_541, test_mejl_kund_541_playwright, test_mejl_kund_542, test_matpunkt_546, test_amne_548, test_skorsten_nock_475`).

Status: **OK** (med AVVIKELSE: 1 fail i fas A, rättad på omkörning enligt undantag). Nyckelord: passed.

## AND — deploy

- **Serverns HEAD före:** `c850042` (= V). OK.
- **Logg-tal (discarding/DB-fel/503 i /api/generate/eldstad):**
```
0
0
0
```
- **df -h /:**
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  8.9G  76% /
```
8,9 GB ledigt (> 2 GB).
- **Mejlkontroll före bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Output-volymer i docker-compose:**
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE: ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken på rad 7). Fortsätter per spec (AVVIKELSE, ej STOPP).
- **Tagg:** `startklart-web:fore565j` satt.
- **Deploy:**
```
Updating c850042..573dfe9
Fast-forward
 ...58 files changed, 3595 insertions(+), 440 deletions(-)...
 Container startklart-web-1  Started
573dfe9

real	0m8.837s
```
HEAD efter = `573dfe9`.
- **Mejlkontroll efter bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Python:** `Python 3.12.16`.
- **ls data/regler docs/regler static/img:**
```
data/regler: _sparrar + 7 regel-JSON (kontrollplan_eldstad, pbf_6_1_anmalan_eldstad, pbf_6_1_anmalan_rivning, pbl_9_34_grans, rivningsregler, skorsten_genomforing, skorstenshojd_nvi3000)
docs/regler: kallor + kontrollplan_akersberga_foto, kontrollplan_eldstad_akersberga.md, nvi3000_skorstenshojd_foto, skorsten_genomforing.md, skorstenshojd_nvi3000.md
static/img: skorstenshojd_branschstandard.svg + takform
```
- **migrate --dry-run:** `Inga okorda migrationer.`
- **ERROR/Traceback 10m:** 0.
- **/health:** 200 inom 5 s.

Status: **OK** (AVVIKELSE: output-volym saknas i compose). Nyckelord: migrations.

## ANE — kontroll efter deploy (requests, inga mejl, ingen webbläsare)

e2e-skript `output/e2e_prod_565j/kor.py`. BAS `https://startklart.ai`.

- **(a-d)** Lahall 12:9 Täby (invändig): preview cc=3,66 m, PNG 2480x3506 (höjd>bredd), varmup+generate 200 (4,24-10,26 s), 9 `/health`-svar 0,130-0,524 s (alla < 1,5 s), zip 6 filer, fasadritningen 2 A3 (420,00×297,00 mm), F-01/F-02, cc PDF=preview (diff 0,0000).
- **(e)** `GET /`: `?v=20261119a` = lokal `static/index.html`; `t.ex. BRYGGAN`; ingen `STOCKHOLM`; `eld-kund-btn` med `Skicka handlingarna till kunden`; zip-länken kvar; `Justera skorsten`, `Justera tak`, `innervagg_avstand_m`, `Vänster och höger räknas när du står framför eldstaden` finns i `eldstad.js`+`index.html`.
- **(f)** NVI 3000: `yttermatt_bredd_m = 0.224`.
- **(g)** Generate med NVI 3000 + innervägg höger 0,60 m: planritning har `PLANRITNING`, `A-01`, `Täby kommun`, `0,60 m`, `sett framifrån`; fasadritning har `Skorsten 0,22 m` och `Täby kommun`.
- **(h)** AVVIKELSE: modeller-API ger varken `dop_sha256` eller `dop_url`. Zip-sha `106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6` (samma som 561c/554).
- **(i)** `POST /api/mejl/kund/skicka` med `a b@x`: HTTP 400 `{"detail":"Ogiltiga tecken i e-postadress"}`.
- **(j)** Befintlig 1,0 m: `uppfyllt=True over_tak=1,0 over_nock=0,66 cc=0,8`; 0,95 m: `uppfyllt=False over_tak=0,95 over_nock=0,61`.
- **(k)** AVVIKELSE: `arende.json` saknas i zip (samma som 554/561c).
- **(l)** AVVIKELSE: fältet `eld-skorsten-over-nock` är borttaget i 567. Kontrollen är inte längre tillämplig; redovisas inte som fel (se också (u)).
- **(m)** OK: Lahäll `px=2.0 py=3.0` utan `skorsten_over_nock_m`: `cc=3,64 nvi_fall=2 topp=4,33 over_tak=1,20 nock=4,92`. Topp 4,33 ∈ [4,25; 4,40], inte `nock+1,0`. Fasad blad 2 renderad 120 dpi: FASAD MOT SÖDER (B), Gavel 1:50, 27° vid takfot, 8,7 m bredd, titelblock `Lahäll 12:9`/`Täby kommun`/`F-02`/Blad 2/2, Not 1 `NVI 3000 (fall 2): minst 1,2 m över taktäckningen`.
- **(n)** OK: `bad bad@` → HTTP 400 (inte 503). MEJL_TRANSPORT finns.
- **(o)** OK: genomföring 1,5 m mot nock (px=6.2, py=2.5, gx=6.2, gy=4.0): preview `fall=1 a_matt=1,5 topp=5,73 over_tak=1,0 over_nock=0,81 nock=4,92`. `topp != nock+1,0` (5,73 ≠ 5,92). Fasadens PDF-text innehåller `A-mått 1,50 m`, `Rökkanal (invändig, schematisk)`, `monteringsanvisning`, `Eldstad`. Zip-planritningen innehåller `A-mått 1,50 m`, `A-01`, `(schematisk)`, inte `Brandavstånd`. Renderade 120 dpi: `3_Fasadritning_o_sida2.png` (eldstad på golv, 27° vid höger takfot, A-mått 1,50 m horisontellt vid golvet, rökkanal streckad från eldstad upp genom skorstenen, alla mått utanför byggnaden, ingen text korsad av pil) + `2_Planritning_o_sida1.png` (orange eldstadssymbol under streckad skorstens-kvadrat, A-mått 1,50 m rakt mellan dem, gröna lägespilar raka med måttexterna 1,2 m resp 3,1 m utanför byggnaden, legend uppe till höger).
- **(p)** OK: genomföring 1,5 m bort från nock (px=3.0, py=3.0, gx=1.5, gy=3.0): preview `fall=2 a_matt=1,5 over_tak=1,20 topp=3,99`. Not 1-utdraget: `Skorstenen under nock 0,93 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten–nock 4,30 m (minst 2,3 m) och taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.` — innehåller lutning `27°`, inte `0°`.
- **(q)** OK: genomföring utanför byggnaden (gx=-1.0, gy=-1.0): HTTP 400 `{"detail":"Genomföringen måste ligga inom byggnaden"}` (svensk text).
- **(r)** OK: `GET /` innehåller `Går skorstenen genom taket rakt ovanför eldstaden?`; Ja-knappen har `data-value='ja' aria-pressed='true'` (förvalet är Ja).
- **(s)** OK: Lahäll utan genomföring (px=2.0 py=3.0): fasadens PDF-text innehåller `Rökkanal (invändig, schematisk)` och `Eldstad`; `Skorsten över nock 1,00` / `1,0 m` förekommer inte. Topp = 4,33 m (NVI-kravet).
- **(t)** OK: samma anrop med extra formfält `skorsten_over_nock_m=1,0` ger HTTP 200 och exakt samma topp (fältet ignoreras).
- **(u)** OK: `GET /` har inte `eld-skorsten-over-nock` någonstans i index.html.

Status: **OK** (med AVVIKELSE (h), (k), (l)). Nyckelord: e2e_prod_565j.

## ANF — dokumenten

Se nedan. Nyckelord: COMMITS.

## ANG — avslut

Se nedan. Nyckelord: granska.

## HEAD

- HEAD lokalt (main): `bc817fc` (docs-commit 'docs: uppdatera CLAUDE.md och STATUS.md').
- origin/main: `bc817fc`.
- VPS (`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`): `Updating 573dfe9..bc817fc Fast-forward` — HEAD på servern = `bc817fc` (bara STATUS.md + arkiv; ingen rebuild).

## Förslag

- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` på servern (`output/kund_lankar/` etc). Återkommande AVVIKELSE sedan 536c/561c. Säker fix: lägg till explicit namngiven volym i compose så `output/`-mappen överlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) återkommer som AVVIKELSE varje deploy. Antingen lägg till dem eller stryk kontrollerna i e2e-mallen.
- Specen refererar till 561c AJE (a)-(n) men (l) är obsolet efter 567 (fältet borttaget). Uppdatera 561c-mallen eller skriv en 565-mall som bas.
