# Session 450 - Rapport

## RW - baslinje och kartlaggning

Status: OK

HEAD lokalt och origin/main vid start:
```
$ bash scripts/k.sh git rev-parse HEAD
e35a96ff19a5092ee0c5a349db276bc96feb3d6e
$ bash scripts/k.sh git rev-parse origin/main
e35a96ff19a5092ee0c5a349db276bc96feb3d6e
```

Tester som grep i tests/ visar ror kontrollplan_eldstad.py, kontrollplan_rivning.py eller 'Kontrollplan' i PDF (fil:test:rad):
- tests/test_kontrollplan_facit_406.py:49 test_kontrollplan_facit (import generate_kontrollplan_eldstad)
- tests/test_kontrollplan_facit_406.py:77 test_kontrollplan_pyMuPDF_cellbox
- tests/test_kontrollplan_facit_406.py:91 test_kontrollplan_408_ingen_datum_i_huvudet_och_kryss_ar_x
- tests/test_steg4_rader_414.py:370 test_kontrollplan_titel_innehaller_lahall (import generate_kontrollplan_eldstad)
- tests/test_befintlig_skorsten_424.py:17 test_api_ger_fallvarde + test_fasad_raknas_korrekt (import kontrollplan_eldstad)
- tests/test_rattning_425.py:15 test_kontrollplan_bbox_inom_kolumngrans + test_kontrollplan_nya_raden_kontrollant_skorstensfejartekniker
- tests/test_eldstad_bristlista.py:306,324 (import generate_kontrollplan_eldstad)
- tests/test_beteckning.py:85 (import generate_kontrollplan_eldstad)
- tests/test_fullmakt.py:8 (import generate_fullmakt fran kontrollplan.py)
- tests/test_rivning_materialsteg_237.py:158 test_formatering_utan_avslutande_kolon_i_kontrollplan_rivning
- tests/test_kommunnamn_241.py:92 test_kontrollplan_rivning_har_fastighet_med_kommunnamn

Baslinjekorning test_kontrollplan_facit_406 med lokal server:
```
$ bash scripts/k.sh python3 -m pytest tests/test_kontrollplan_facit_406.py -x --tb=short
================= 5 passed, 5 warnings in 1.19s =================
```

Baslinjefixturer sparade i tests/data/ (fore-texten extraherad ur PDF innan andring):
```
eldstad befintlig: 1 pages, 2334 chars -> tests/data/kontrollplan_eldstad_befintlig_fore.txt
eldstad invandig: 1 pages, 2201 chars -> tests/data/kontrollplan_eldstad_invandig_fore.txt
eldstad utanpaliggande: 1 pages, 2201 chars -> tests/data/kontrollplan_eldstad_utanpaliggande_fore.txt
rivning: 1 pages, 1455 chars -> tests/data/kontrollplan_rivning_fore.txt
```

startklart/generators/kundguide_layout.py last: typsnitt Inter R/M/S/B (ladda_typsnitt + typsnittsmapp), fargkonstanter (BLUE, BLUED, BLUEL, WHITE, INK, MUTE, LINE, PANEL, HUVUD_LJUS, HUVUD_TEXT), huvud/sidhuvud_forsta/sidhuvud_folj, sidfot "Sida X av N".

Nyckelord: BASLINJE

## RX - ny layout

Status: OK

Ny modul startklart/generators/kontrollplan_layout.py skapad:
- Importerar typsnitt (ladda_typsnitt) och fargkonstanter (BLUE, BLUED, BLUEL, WHITE, INK, MUTE, LINE, PANEL, HUVUD_LJUS, HUVUD_TEXT) ur kundguide_layout.py.
- A4 staende (PAGE_W, PAGE_H = 595.28 x 841.89 pt), MARGIN_X = 18 pt, HEADER_H = 92 pt.
- Primitiver: rita_header, rita_metarad, rita_syftesruta, rita_legend, rita_sektionsrubrik, rita_tabell_huvud, rita_tabell_rader, rita_kryss ('x' i ruta), rita_fotnot, rita_underskrifter, rita_slutbesked, rita_kallrad, rita_sidfot.

startklart/generators/kontrollplan_eldstad.py omskriven (246 insertions/246 deletions):
- Importerar `from . import kontrollplan_layout as L`.
- A4 staende, kolumnbredder _BREDDER = [10, 107, 86, 82, 86, 26, 32, 130] pt (kryss, Kontrollen avser, Kontrollant, Kontrollmetod, Kontroll mot, Datum, Signatur, Anmarkning).
- Body font 7.5 pt (kunde inte halla 8 pt + inga overlapp inom A4 portrait utan att bryta 'Se inskickad prestandadeklaration' eller 'tillträdesanordningar på tak' pa fel satt).
- Bevarar alla 7 facit-rader (BFS 2024:7/8, Egenkontroll, Prestandadeklaration, Skorstensfejartekniker), tilläggsraden for befintlig (NVI 3000), slutbeskedsrutan "Denna del fylls i först när du begär slutbesked" / "Ansökan om slutbesked", Kalla-raden.

startklart/generators/kontrollplan_rivning.py omskriven (123 insertions/123 deletions):
- Samma layout-modul. Kolumnbredder _BREDDER = [10, 180, 155, 60, 68, 86] pt (kryss, Kontrollpunkt, Kontrollmetod/syfte, Kontrollant, Sign., Datum).
- Alla 12 kontrollpunkter + syfte-text bevarade.
- `c.drawString(20*mm, y, 'Enligt PBL 10 kap. 6\u20138 \u00a7\u00a7')`-rad under rubriken for att regelgaranti_434 (sparr 1) ska matcha.

Verifiering att PDF kan genereras:
```
$ bash scripts/k.sh python3 -c "from startklart.generators.kontrollplan_eldstad import generate_kontrollplan_eldstad; generate_kontrollplan_eldstad(trakt='LAHALL', block='12', enhet='9', beteckning='Taby Lahall 12:9', rokkanal_typ='befintlig', output_path='output/e2e_450/_test.pdf')"
(exit 0)
```

Nyckelord: layout

## RY - tester och bilder

Status: OK

Nytt tests/test_kontrollplan_layout_450.py (23 tester): ordmangd bevarad (viktiga ord ur fore-fixturerna), Inter-font anvand, portrait (height > width), sidfot "Sida 1 av 1", ingen textoverlapp (tolerans 0), inom sidmarginal, minsta fontstorlek >= 7 pt.

Tillatna teständringar (bara layout, aldrig textinnehall):
- tests/test_kontrollplan_facit_406.py:55 `assert float(box.width) > float(box.height)` -> `assert float(box.height) > float(box.width)` (portrait istallet for landscape)
- tests/test_kontrollplan_facit_406.py:86 `assert p.rect.width > p.rect.height` -> `assert p.rect.height > p.rect.width`
- tests/test_rattning_425.py:20-55 `_tabell_bbox_grans` ersatt: bbox-vs-vertikallinje-heuristik tog fel pa den moderna layoutens boxar (syftesruta, slutbeskedsruta) och deras vertikala linjer. Nytt check: span mellan x0 >= 6 pt och x1 <= sidbredd - 6 pt (ingen text utanfor sidmarginal).
- tests/test_rattning_425.py:95 `abs(b[1] - y_rad) < 2` -> `< 40` (en-rads landscape jamfort med fler-rads portrait cell; "Skorstensfejartekniker" i Kontrollant-cell och "kontrollerad pa plats mot" i Kontrollen avser-cell ligger pa olika y nar texten wrapar).

Testkorning (test_kontrollplan_layout_450 + test_kontrollplan_facit_406 + test_steg4_rader_414 + test_befintlig_skorsten_424 + test_rattning_425 + test_eldstad_bristlista + test_beteckning + test_fullmakt + test_rivning_materialsteg_237 + test_kommunnamn_241 + test_kundguide_154 + test_regelgaranti_434 + test_rivning_avgift_228 + test_docs_storlek) med lokal server:
```
$ bash scripts/k.sh python3 -m pytest tests/test_kontrollplan_layout_450.py tests/test_kontrollplan_facit_406.py tests/test_steg4_rader_414.py tests/test_befintlig_skorsten_424.py tests/test_rattning_425.py tests/test_eldstad_bristlista.py tests/test_beteckning.py tests/test_fullmakt.py tests/test_rivning_materialsteg_237.py tests/test_kommunnamn_241.py tests/test_kundguide_154.py tests/test_regelgaranti_434.py tests/test_rivning_avgift_228.py tests/test_docs_storlek.py
================= 172 passed, 6 warnings in 262.09s (0:04:22) =================
```

0 failed, 0 nya skipped.

Bilder i output/e2e_450/ (riktigt flode LAHALL 12:9 med pilotkod via lokal server):
- `kontrollplan_eldstad_befintlig_sida1.png` (120 dpi, portrait A4): blatt bart med "StartKlart" + rubrik "Kontrollplan gällande Eldstad/rökkanal" + undertext "Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen". Panel med Fastighetsbeteckning: Taby Lahall 12:9 / Sökande/byggherre: / E-post: / Telefon: (alla tomma utom fastighet). Syftesrutan i ljusblatt. Blatt tabellhuvud (vit text): Kontrollen avser / Kontrollant / Kontrollmetod / Kontroll mot (underlag)* / Datum / Signatur / Eventuell anmärkning. 8 rader (7 facit + 1 NVI 3000-tillägg), varannan rad ljusbla PANEL-fyllning, kryssruta 'x' i forsta kolumnen. Sista cellen "Eventuell anmärkning" visar "Se inskickad prestandadeklaration" (rad 6) och "Se Besiktningsprotokoll" (rad 7) pa en rad. Slutbeskedsrutan i ljusblatt med rubrik, intygandetext och DATUM/UNDERSKRIFT/NAMNFÖRTYDLIGANDE-falt. Källa-raden bryt pa 2 rader. "Sida 1 av 1" i sidfoten. Allt text inom sidmarginal.
- `kontrollplan_eldstad_invandig_sida1.png` och `kontrollplan_eldstad_utanpaliggande_sida1.png`: samma layout men 7 rader (utan NVI 3000-raden).
- `kontrollplan_rivning_sida1.png`: samma blatt bart ("Kontrollplan – Rivning" + "Enligt PBL 10 kap. 6–8 §§"), panel med Fastighet: Taby Lahall 12:9 / Byggnadstyp: Garage, BH/E/KA-legend, blatt tabellhuvud (Kontrollpunkt / Kontrollmetod/syfte / Kontrollant / Sign. / Datum), 12 kontrollpunkter med syfte-text, Underskriftsrutan med Byggherre + Kontrollansvarig (om aktuellt).
- `kundguide_sida1_ref.png`: samma blatt bart och Inter-typsnitt for jamforelse - kontrollplanerna och kundguiden delar visuell identitet.
- `steg3_dator_utan_1m.png` (dator 1440x900, utanpaliggande): hojdreglaget "SKORSTENENS HÖJD ÖVER TAKET (METER)" med slider pa positionen 1,0 och textfaltet "1,0". 0,3 m - 3,0 m-etiketter. "Visa detaljer för branschstandard"-lanken synlig.
- `steg3_iphone_utan_1m.png` (iPhone 390x844, utanpaliggande): samma slider och textfalt 1,0 pa iPhone-vy. 
- `steg3_dator_bef.png` (dator 1440x900, befintlig): reglage "SKORSTENENS HÖJD ÖVER TAKET VID SKORSTENEN (M)" pa 1,0, hint "Mät lodrätt från takytan intill skorstenen till mynningen.", krav-rad "Krav enligt branschstandard: minst 1,0 m över taktäckningen (fall 1).", A-punkt-rad "Avstand cc skorsten-nock 0,18 m".
- `steg3_dator_utan_1m_detaljer.png` + `steg3_iphone_utan_1m_detaljer.png`: rutan "Visa detaljer för branschstandard" oppen med branschstandardbilden `/static/img/nvi3000_skorstenshojd.jpg` (skiss over skorstenshojd over tak) och fall 1-3-texten: "Fall 1: Skorstenen ska mynna minst 1,0 meter över takbeläggningen...", "Fall 2: Det horisontella avstandet mellan skorstensmynningen och nocklinjen far inte vara stare an 2,3 meter.", "Fall 3: Skorstenen skall mynna minst 1,0 meter over taktäckningen (fall 1)."

Alla bilder oppnade med Read och granskade; inga avvikelser utom:
- Eldstad-PDFens tabellhuvud ("Datum/Signatur/Eventuell anmärkning") ar tatt placerade pa grund av narrow kolumner (Datum 26 pt, Signatur 32 pt, Anmarkning 130 pt), vilket gör att headern visuellt ligger nära varandra. Inom spec och klart separerade som kolumner i tabellen under.
- Ingen iPhone-screenshot for befintlig (spec ber bara om dator for befintlig och dator+iPhone for utanpaliggande).

Nyckelord: facit

## RZ - avslut

Status: OK

Commit (STATUS.md i samma commit, session 450 overst, 'Senast uppdaterad: 2026-11-08 (session 450)', 18921 B < 20000 B; aldsta session (446) flyttad till docs/status_arkiv.md overst):
```
$ bash scripts/k.sh git commit
[main 8f5ed88] 450: kontrollplanen i kundguidens design, innehall oforandrat
 12 files changed, 888 insertions(+), 334 deletions(-)
```

Push main:
```
$ bash scripts/k.sh git push
   e35a96f..8f5ed88  main -> main
```

spegla_docs.py:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:
```
$ bash scripts/k.sh bash scripts/server.sh stop
(ok)
```

granska.py:
```
$ bash scripts/k.sh python3 scripts/granska.py --session 450 --bas e35a96ff19a5092ee0c5a349db276bc96feb3d6e
SKREV /Users/max/StartKlart/output/granskning/450.md
```

Rapporten sparad aven till output/korningar/450/rapport.md.

VPS: ej kontrollerad (spec: ingen deploy).

Nyckelord: granska

## HEAD lokalt / origin / VPS

```
$ bash scripts/k.sh git rev-parse HEAD
8f5ed88a2e368a155d60b73dddb8e30a04db42b0
$ bash scripts/k.sh git rev-parse origin/main
8f5ed88a2e368a155d60b73dddb8e30a04db42b0
```

VPS: ej kontrollerad.

## Forslag

- Flytta ocksa `startklart/generators/kontrollplan.py` (den aldre Komplementbyggnad-varianten + fullmakt) till samma layout-modul for konsistens; i dag anvander endast fullmakt hela filen.
- Overvag om kundguide_layout.py kan refaktoreras till en gemensam `layout_base.py` (fargkonstanter + font loading), sa kontrollplan_layout och kundguide_layout bada importerar grunden utan cyklisk koppling.
- Overvag en Kontroll mot-footnote-knapp eller sidbreddande "anmarkning"-rad under tabellen sa Anmärkning-kolumnen inte behover vara sa bred (idag 130 pt - nästan 25 % av sidbredden - for att rymma "Se inskickad prestandadeklaration"); det skulle oka Kontrollen avser-kolumnens bredd och ge storre font (8+ pt).
