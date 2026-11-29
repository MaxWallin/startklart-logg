# Session 419 — Kartlaggning: befintlig skorstens verkliga hojd mot NVI 3000

HEAD baslinje: 2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d

## NF — baslinje och nulage

### Hur rokkanal_typ='befintlig' flodar genom steg 2-4

- `startklart/routes/eldstad.py:303,314-330` `_bygg_fasad_dict` tar rokkanal_typ och lagger den i d. Grenar bara 'utanpaliggande' sarskilt; 'befintlig' och 'invandig' behandlas lika i _bygg_fasad_dict.
- `startklart/routes/eldstad.py:663` DoP skorsten kravs inte for 'befintlig' (skips i upload).
- `startklart/routes/eldstad.py:923-924,979` fasad_rokkanal_typer avgor om fasadkrav visas, konstruktionshandling behovs inte for 'befintlig'.
- `startklart/routes/eldstad.py:1133-1134` fasad_paverkas-mappning per rokkanal-typ.
- `startklart/routes/eldstad.py:1266,1347` `/api/eldstad/fasad_forhandsvisning` har default `rokkanal_typ='befintlig'`.
- `startklart/generators/fasadritning.py:100,612,695,752,913` grenar bara 'utanpaliggande'; for 'befintlig' tar koden samma gren som 'invandig'.
- `startklart/generators/fasadritning.py:753-761` kallar `rules.skorsten_genomforing.genomforing(...)` alltid nar inte utanpaliggande → aven befintlig sneddras om i nockzon.
- `startklart/generators/fasadritning.py:766-774` kallar `_berakna_nvi_info(...)` alltid nar inte utanpaliggande → aven befintlig far NVI-berakningens over-nock-hojd.
- `startklart/generators/fasadritning.py:769-770` om `skorsten_over_nock_m is None` satts den till NVI-beraknad hojd och `_skorsten_beraknad=True`.
- `startklart/generators/kontrollplan_eldstad.py:207,210` rokkanal_typ tas in men anvands inte i kontrollplanen (del antal_vaningar, eldstad_vaning, rokkanal_typ, signaturrader).
- `startklart/generators/kundguide.py:111,131,219,231,235` rokkanal_typ anvands bara till `_upload_rader(...)`-valet; ingen text om befintlig-skorsten hojd.

### Vilken hojd som ritas och vilken text som visas i dag (bild)

Testdata: Lahall 12,9, byggnad 12,4 x 8,7 m, sadeltak, vagg 2,50 m, nock 5,00 m, rokkanal_typ='befintlig', skorsten_over_nock_m=None.

- `output/e2e_419/forhand_mitt.png` (placement 6,2; 4,35 — mitten, i nockzon)
  - NVI-fall 1, over_takbelaggning=1,00 m, over_nock=0,94 m, topp=5,94 m.
  - Skorstenen ritas sneddrad 0,35 m (A-punkt), gavelvyn visar `Avstand cc skorsten-nock 0,35 m`.
  - uppfyllt=False (NVI-berakningen avrundar strikt).
- `output/e2e_419/forhand_takfot.png` (placement 6,2; 1,0 — nara takfot)
  - NVI-fall 2, over_takbelaggning=1,40 m, over_nock=-0,38 m, topp=4,62 m.
  - Ingen sneddring, langsidan visar skorstenen dold i vaggsnitt, gavelvyn visar `Avstand cc skorsten-nock 3,35 m`.
  - uppfyllt=True.

Fasadsteget i webben (`static/index.html:845-862`, `static/js/eldstad.js:2300-2394`):
- Default-text `Beraknas nar eldstaden ar placerad.` i `#eld-skorsten-rad`.
- Nar man klickar "Justera" visas falt `Skorstenens hojd over nock (meter)` 0,3-3,0 m.
- JS laser `d.meta.skorsten_over_nock_m` ur `/api/eldstad/fasad_forhandsvisning` nar ej justerat → placerar NVI-vardet i faltet.
- Ingen etikett som sarskiljer "befintlig skorsten" fran "ny skorsten" i rakneflodet.

### Sneddras en befintlig skorsten i dag

Ja. `startklart/generators/fasadritning.py:754-761` kallar `genomforing(...)` oavsett rokkanal_typ (utom utanpaliggande). Fel for befintlig: skorstenen finns dar den finns och kan inte flyttas. Testbilden `forhand_mitt.png` visar att befintlig skorsten mitt i taket sneddras 0,35 m till sidan av nocken.

### Override `skorsten_over_nock_m` och "Justera" — kan bara befintlig anvanda?

Nej. Faltet accepteras oavsett rokkanal_typ. For befintlig kan en anvandare klicka "Justera" och mata in sitt varde, som da anvands i stallet for NVI-berakningen. Men:
- Etiketten heter `Skorstenens hojd over nock (meter)` och range ar 0,3-3,0 m; befintlig kan ligga under nock och kraver negativt varde som faltet inte stodjer (validering kastar `HTTPException 400` i `routes/eldstad.py:293-296`).
- Ingen gul varning finns for "befintlig skorsten under NVI 3000-krav". Enda varningen ar `Under kravet i NVI 3000 (minst %s m over takt...)` i `routes/eldstad.py:971-976` nar skorsten_over_nock_m skickats och uppfyllt=False — texten ar generisk och kopplar inte till "befintlig".

### data/byggr/*.json och e-tjansternas falt for befintlig

- `startklart/data/byggr/0160.json` (Danderyd): `fasad_paverkas` ej rokkanal-typ-differentierat; StartKlart mappar manuellt. `fasadritning` som eget falt finns ocksa (0160.json:22). (`startklart/rules/kommunkrav.py:440` — default-matris: `fasad_rokkanal_typer=['invandig', 'utanpaliggande']` → fasadkrav visas EJ for befintlig i Danderyd.)
- `startklart/data/byggr/0188.json` (Norrtalje): `kommunkrav.py:478` har `['invandig', 'utanpaliggande', 'befintlig']` → fasadkrav visas AVEN for befintlig. Kommunen kraver fasadritning oavsett.
- `startklart/data/byggr/0115.json` (Vallentuna): `kommunkrav.py:519,598` har `['invandig', 'utanpaliggande', 'befintlig']`. byggr-filen skriver `Ej rokkanal-typ-differentierat pa sidan. Kommunens webbsida kraver fasadritning alltid — StartKlart valjer Ja.`
- `startklart/data/byggr/0117.json` (Osteraker): `kommunkrav.py:686` har `['invandig', 'utanpaliggande', 'befintlig']`. byggr-filen: `Ej rokkanal-typ-differentierat. Valj Ja vid utanpaliggande/invandig, Nej vid befintlig.`
- `startklart/data/byggr/0162.json` (Taby): `kommunkrav.py:450` → default `['invandig', 'utanpaliggande']` → fasadkrav visas EJ for befintlig.

Inget falt kraver "skorstenshojd i meter" per e-tjanst. Fasadritningen ar den enda plats dar hojden redovisas. For befintlig innebar det att ritningen i dag ljuger: den visar NVI-krav, inte den verkliga hojden.

Status: BASLINJE

## NG — tester som laser beteendet

Sokt i `tests/` efter 'befintlig' tillsammans med nvi/over_nock/takbel/genomforing/A-punkt/sneddras/'Skorsten over' samt synliga texter i fasadsteget och PDF-ord.

Pafunna tester som laser dagens beteende (befintlig → NVI-berakning + sneddring):

- `tests/test_fasad_nvi3000_408.py:99-113 test_route_utan_skorsten_over_nock_ger_nvi_meta` — rokkanal_typ='befintlig' → `m['nvi_fall']==1`, `m['skorsten_over_takbelaggning_m']==1.0`, `m['uppfyllt'] is True`.
- `tests/test_fasad_nvi3000_408.py:116-129 test_route_mitt_ger_fall_1_hojd_1_2` — rokkanal_typ='befintlig', fall 1, hojd 1,2 m.
- `tests/test_fasad_nvi3000_408.py:132-145 test_route_takfot_ger_fall_2_hojd_1_2` — rokkanal_typ='befintlig', fall 2, hojd 1,2 m.
- `tests/test_fasad_nvi3000_408.py:148-161 test_route_med_override_1_0` — rokkanal_typ='befintlig' med override, uppfyllt=True.
- `tests/test_fasad_nvi3000_408.py:164-177 test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false` — rokkanal_typ='befintlig', override 0,3, uppfyllt=False.
- `tests/test_fasad_nvi3000_408.py:82-87 test_pdf_text_innehaller_krav_enligt_nvi_3000` — PDF-text innehaller `Krav enligt NVI 3000`.
- `tests/test_fasad_nvi3000_408.py:90-96 test_pdf_fall_1_har_0_4_m_over_nock` — PDF-text innehaller `0,4 m` och `over nock`.
- `tests/test_fasad_nvi3000_408.py:180-182 test_html_rad_text_default_ar_beraknas` — HTML har `Beraknas nar eldstaden ar placerad.`.
- `tests/test_fasad_nvi3000_408.py:185-193 test_js_sander_inte_skorsten_utan_justera, test_js_laser_nvi_fall_fran_meta` — JS har `_eldFasadJust && _eldFasadJust.skorsten` och `nvi_fall`/`NVI 3000`.
- `tests/test_fasad_nvi3000_408.py:196-198 test_js_varning_under_krav` — JS har `Under kravet i NVI 3000`.
- `tests/test_steg4_rader_414.py:227-238 test_stavning_a_punkt_och_cc_i_js` — JS har `Skorstenen sneddras `, `(A-punkt)`, `Avstand cc skorsten-nock `, `for att inte ga genom nocken`.
- `tests/test_steg4_rader_414.py:241-246 test_html_har_rader_under_nvi` — HTML har id='eld-skorsten-rad', 'eld-apunkt-rad', 'eld-cc-rad'.
- `tests/test_steg4_rader_414.py:249-267 test_route_meta_har_apunkt_och_cc_falt` — rokkanal_typ='befintlig' → `m['a_punkt_m']>0`, `m['genomforing_orsak']=='nock'`, `m['avstand_cc_nock_m']` cirka 0,35.
- `tests/test_steg4_rader_414.py:253,360 test_rader_nocklinje_*` — rokkanal_typ='befintlig' i Playwright-fixturer.
- `tests/test_rattning_416.py:227 test_rattning_416` — rokkanal_typ='befintlig' i payload.
- `tests/test_rattning_411.py:32` — bas med `skorsten_over_nock_m=1.0` for sneddringscenario.
- `tests/test_fasad_forhandsvisning.py:60,80,94,108` — rokkanal_typ='befintlig', `skorsten_over_nock_m`-validering (0,3-3,0 m; '5,0' → 400 `skorsten_over_nock_m`).
- `tests/test_fasad_steg2.py:39,54,82,195,201` — `skorsten_over_nock_m`-faltvalidering i steg 2.
- `tests/test_genomforing_410.py:31 test_sadeltak_pa_nock_sneddras_till_sida` samt scenarier :119-277 — sneddring i nockzon (skorsten_over_nock_m=1.0 i alla).
- `tests/test_fasad_takbelaggning_326.py:28 test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks` — sneddring + takbelaggning.
- `tests/test_frontend_eldstad_behavior.py:381-492` — befintlig rokkanal fasad synlig/dold per `fasad_rokkanal_typer`.
- `tests/test_kommunkrav.py:9,14,19,96,180,218,264,325,332 test_fasad_rokkanal_typer_*` — `fasad_rokkanal_typer` innehaller/innehaller-inte 'befintlig' per kommun.
- `tests/test_pilotklart.py:70 test_matris_har_befintlig_fasad_rokkanal` — pilotkommuner har 'befintlig' i `fasad_rokkanal_typer`.
- `tests/test_eldstad_bristlista.py:387-430` — befintlig + fasad-warning fran byggr-data (0188, 0160).
- `tests/test_eldstad_bristlista.py:615-623` — rokkanal_typ='befintlig' → ingen skorsten-DoP-warning.
- `tests/test_resolver.py:32,37,57 test_resolve_eldstad_*` — `resolve_legal_type` med rokkanal_typ='befintlig'.
- `tests/test_uppladdning.py:223` — rokkanal_typ='befintlig' i formdata.
- `tests/test_kundflode_installator.py:55` — rokkanal_typ='befintlig' i kundflode.
- `tests/test_etjanst.py:94,300,326` — rokkanal_typ='befintlig' i etjanst-form.
- `tests/test_kh_en15250_201.py:17 _docs(..., rokkanal_typ='befintlig')` — konstruktionshandling for befintlig.
- `tests/test_konstruktionshandling_regel.py:14` — `_resolve(..., rokkanal_typ='befintlig')`.
- `tests/test_w4_danderyd_notis.py:41` — rokkanal_typ='befintlig' + danderyd-notis.
- `tests/test_saknade_per_handling.py:81` — rokkanal_typ='befintlig' pa 'eldstad'.
- `tests/test_resolve_vikt.py:12` — bas med rokkanal_typ='befintlig'.
- `tests/test_frontend_klick.py:95` — Playwright valjer befintlig rokkanal.
- `tests/test_verifiera_premodul.py:120,140,170,228` — 'befintlig anvisning' (annan betydelse, ej skorsten).

Nyckelord: befintlig.

## NH — forslag och avslut

Tre alternativ for inmatning av den verkliga hojden pa befintlig skorsten.

### Alternativ A — "Skorstenens hojd over taket vid skorstenen (m)"

- Falt: `befintlig_skorsten_hojd_over_tak_m` (0,3-3,0 m, steg 0,1).
- Text: "Skorstenens hojd over taket vid skorstenen (m)". Hjalptext: "Mat lodratt fran takytan intill skorstenen till skorstenens mynning."
- Visas: steg 4 (fasadsteget) nar `rokkanal_typ='befintlig'` och kommunens `fasad_rokkanal_typer` innehaller 'befintlig'. Ersatter dagens "Beraknas nar eldstaden ar placerad."-rad.
- Rits: `skorsten_topp_m = takbelaggning_hojd(takform, bredd, vagg, nock, py, px, langd) + hojd_over_tak`. `skorsten_x_m, skorsten_y_m` behalls (ingen sneddring), `_px=skorsten_x_m, _py=skorsten_y_m`, `_a_punkt_m=0`, `_genomforing_orsak=None`, `_genomforing_text=None`.
- Varning: gul ruta "Skorstenen uppfyller inte NVI 3000 (minst X,X m over takbelaggningen). Fraga kommunen om den godtar befintlig skorsten eller om den maste hojas." nar `hojd_over_tak < k['min_over_taktackning_m']`.
- Tester som maste andras (Tillatna-lista): `tests/test_fasad_nvi3000_408.py`, `tests/test_steg4_rader_414.py`, `tests/test_fasad_forhandsvisning.py`, `tests/test_genomforing_410.py` (lagg scenarior for befintlig = ingen sneddring), `tests/test_fasad_takbelaggning_326.py`, `tests/test_rattning_416.py`, `tests/test_eldstad_bristlista.py`.
- Tid: 1,5-2 dagar.

### Alternativ B — "Skorstenens hojd over nock (m)" (som dagens override)

- Falt: aterbrukar `skorsten_over_nock_m`, men etiketten blir vallkor pa rokkanal_typ:
  - 'befintlig': "Skorstenens hojd over nock (m) — negativ om skorstenen sticker upp lagre an nock". Range -5,0 till +3,0 m.
  - 'invandig'/'utanpaliggande': oforandrad ("Skorstenens hojd over nock (meter)" 0,3-3,0 m).
- Visas: steg 4, utan "Justera" — direkt synligt for befintlig, med defaultvarde fran NVI-berakning.
- Rits: `skorsten_topp_m = nock + hojd_over_nock`. Ingen sneddring for befintlig.
- Varning: samma som dagens "Under kravet i NVI 3000..." men med texten "Den befintliga skorstenen...".
- Tester som maste andras: `tests/test_fasad_nvi3000_408.py`, `tests/test_fasad_forhandsvisning.py` (ny validering -5,0..3,0), `tests/test_fasad_steg2.py` (acceptera negativt for befintlig), `tests/test_steg4_rader_414.py`, `tests/test_genomforing_410.py` (befintlig = ingen sneddring).
- Tid: 1 dag.

### Alternativ C — "Mat inte — rita kravet och skriv att hojden ska kontrolleras pa plats"

- Inget nytt falt.
- Text i fasadsteget (befintlig): "Ritningen visar NVI 3000-kravet. Skorstenens verkliga hojd kontrolleras pa plats infor anmalan."
- Text i PDF overst pa fasadritningen (befintlig): "Nulage: befintlig skorsten. Hojden visad enligt NVI 3000-krav. Kontrolleras pa plats."
- Rits: ingen andring av befintlig kod. Sneddringen behalls (eller tas bort — se nedan).
- Varning: ingen gul varning (ritningen ar inte en matning).
- Tester som maste andras: `tests/test_fasad_nvi3000_408.py` (lagg test for den nya texten), `tests/test_fasad_forhandsvisning.py` (lagg test for texten).
- Tid: 2-3 timmar.

### Sneddring for befintlig — ska den stangas av?

Ja. En befintlig skorsten sitter dar den sitter. Sneddring ("Skorstenen sneddras 0,35 m (A-punkt) for att inte ga genom nocken") beskriver en atgard — valid bara nar nagon bygger en ny skorsten. For befintlig blir texten missvisande. Forslaget stanger av `genomforing(...)`-kallet nar `rokkanal_typ='befintlig'` och ritar skorstenen i sin faktiska position. Gor det oavsett alternativ A/B/C.

### Kontrollplan och kundguide — ska de fa en rad?

Forslag:
- Kontrollplan (eldstad): lagg rad "Skorstenens hojd over tak kontrollerad pa plats mot NVI 3000" (kontrollant: sotaren, kontrollmetod: Besiktning + matning, underlag: NVI 3000 + fasadritning). Inget byggt i session 419.
- Kundguide: lagg kort rad under "Elda inte forran slutbesked" — "Sotaren kontrollerar vid besiktning att den befintliga skorstenen uppfyller hojdkravet enligt NVI 3000."

Forslag, inget byggt.

### Rekommendation

Alternativ A. Ger anvandaren en tydlig matning av verklig hojd (lodratt fran taket), gul varning nar den ligger under NVI 3000-kravet, och undviker risken att fasadritningen pastar nagot som inte stammer. Alternativ B ar lattare att bygga men mindre begriplig for en privatperson (negativt varde ar inte intuitivt). Alternativ C ar snabbt men lamnar fasadritningen inkorrekt.

HEAD lokalt: 2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d
origin/main:  2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d
VPS: ej kontrollerad.

Nyckelord: granska.
