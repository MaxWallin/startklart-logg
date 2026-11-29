# Session 316 — Planritningen: ytterväggens insida 0,3 m, rumsnamn som text, rum på övervåningen, avstånd från insidan. Dagtid på main. Ingen deploy.

Max beslut (output/beslutslogg.md 2026-10-28 22:45 och 2026-10-29 09:30):
1. Ytterväggen ritas som dubbel linje: yttre linjen = byggnadens kontur från Lantmäteriet, inre linjen 0,3 m innanför (fast värde, ingen fråga till kunden).
2. INGA innerväggar och ingen rumsrektangel. Bara hela våningsplanet.
3. Valt rum (befintliga rum-pickern: Vardagsrum/Kök/Sovrum/Hall/Annat) skrivs som text på planritningen, t.ex. 'VARDAGSRUM', nära eldstaden men inte över den.
4. Ny fråga i samma steg och med samma utseende som rum-pickern: 'I vilket rum går skorstenen genom övervåningen?' med samma alternativ. Visas BARA när kunden valt 1,5 våningar eller fler. Svaret skrivs som en textrad på eldstadsplanets planritning: 'Skorstenen passerar övervåningen i: Sovrum'. Ingen egen ritning för övervåningen.
5. Avståndet från eldstaden till väggen mäts från ytterväggens INSIDA (den inre linjen, 0,3 m innanför konturen), inte från konturen. Gäller måttet på planritningen (i dag t.ex. '0.85 m') OCH väggvarningen i steg 3 ('Eldstaden står X cm från ytterväggen ...').

Underlag: output/utredning_313/forslag.md (berörda filer: startklart/generators/planritning_inomhus.py _draw_planritning_content och _nearest_wall_info, startklart/server.py /api/generate/eldstad, static/index.html rum-pickern, static/js/eldstad.js eldDrawCanvas, FormData och _eldUppdateraNaraVagg) och output/utredning_313/skiss.py (dubbel ytterlinje). Session 315 stannade efter kartläggningen (output/korningar/315/rapport.md, läs ZF där: filer och rader). Max 2026-10-29 10:10: de fem testerna får ny förväntan (Godkänns), se Tillåtna teständringar nedan.
6. (Claude, följd av 5) Eldstaden kan inte placeras i väggbandet (närmare än 0,3 m från konturen): i steg 3 fastnar klicket mot den inre linjen.

## Tillåtna teständringar (Max Godkänns 2026-10-29)
Bara dessa, bara talen/texten, inget annat i filerna:
- tests/test_avstand_yttervagg.py: test_nara_bakvagg_med_riktning x_cm 30 -> 0; test_nara_sidovagg_med_riktning x_cm 20 -> 10 och nara False -> True; test_langt_ifran_alla_vaggar 400 -> 370; test_hornfall_okand_riktning_tar_max 10 -> 30.
- tests/test_steg3_nara_yttervagg.py: test_nara_vagg_visar_ruta '30 cm' -> '0 cm'.
Ger den nya koden andra tal än dessa: STOPP och redovisa, ändra inte testet till något annat.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under ZK, ZL, ZM, ZN, ZO, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/ko.md och docs/ref/frontend.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas utom enligt Tillåtna teständringar ovan; nya tester i nya filer. HELA SVITEN KÖRS INTE (sviten slår ut Macens webbläsare): bara berörda testfiler + test_docs_storlek. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. kundguide_layout.py, data/byggr/*.json och montörsflödet (KUNDFLODE=0) orörda. Rivningsflödet orört. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## ZK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Bekräfta kortfattat 315:s kartläggning (eld-antal-van 1h/2/3 = 1,5 eller fler; eld-rum-seg; startklart/rules/avstand_yttervagg.py kortaste_avstand_m; eldNearestWall; _nearest_wall_info). Skriv BASLINJE.
Nyckelord: BASLINJE.

## ZL — backend
planritning_inomhus.py: inre linje 0,3 m innanför konturen (polygon-offset, fungerar för vridna och oregelbundna byggnader som LAHALL 12:9; skiss.py visar ett sätt). Avståndet mot den inre linjen i BÅDE avstand_yttervagg.py (kortaste_avstand_m) och planritning_inomhus.py (_nearest_wall_info). Ändra de fem testerna enligt Tillåtna teständringar. Nya valfria argument med None som standard: rumsnamn, rum_overvaning. None = ingen text (ritningen i övrigt som nu plus dubbel ytterlinje). Texten för övervåningen i nedre kanten inom ritytan. server.py läser två nya FormData-fält (t.ex. rum_namn, rum_overvaning) och skickar dem vidare; tomt = None. Nya tester i tests/test_planritning_rum_316.py: inre linjen 0,3 m (mät på polygonen), avstånd mot inre linjen (känt fall: eldstad 0,85 m från konturen ger 0,55 m), text skrivs bara när värdet finns, A3/skala oförändrad.
Nyckelord: inre linje.

## ZM — frontend
static/index.html + static/js/eldstad.js: ny fråga för övervåningen, samma komponent som rum-pickern, visas bara vid 1,5 våningar eller fler och döljs (och töms) annars. Skicka rum_namn och rum_overvaning i FormData. Förhandsvisningen i steg 3 (eldDrawCanvas) ritar den inre linjen. Väggvarningen (eldNearestWall/_eldUppdateraNaraVagg) räknar från inre linjen. Klick i väggbandet fastnar mot inre linjen (beslut 6). Nya Playwright-tester i tests/test_planritning_rum_ui_316.py: frågan dold vid 1 våning, synlig vid 1,5 och 2, FormData innehåller fälten, väggvarningens tal = avstånd från inre linjen, klick 0,1 m från konturen hamnar på inre linjen.
Nyckelord: overvaning.

## ZN — bevis
Lokal server. Generera handlingar för 0117 MARGRETELUND 13:4 (2 våningar, Vardagsrum, övervåning Sovrum) och 0160 LAHALL 12:9 (1 våning, Kök). Spara planritningens PDF och PNG (ur PDF:en via routen, inte direktskript) och skärmbilder av steg 3 i dator- och iPhone-storlek (1 och 2 våningar) i output/e2e_316/. Berörda testfiler: test_planritning_rum_316.py, test_planritning_rum_ui_316.py, test_placering.py, test_skala_pdf.py, test_max_justeringar_273.py, test_montor_tilluft.py, test_avstand_yttervagg.py, test_steg3_nara_yttervagg.py + test_docs_storlek. Mål 0 fel.
Nyckelord: e2e_316.

## ZO — avslut
Commit med STATUS.md i SAMMA commit ('## Session 316 (2026-10-29) — Planritning: ytterväggens insida, rumsnamn, övervåning' överst, 'Senast uppdaterad: 2026-10-29 (session 316)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 316 --bas <HEAD från ZK> sist; rapporten även till output/korningar/316/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
