# Session 333 — Stavning i steg 3: 'yttervagg' -> 'yttervägg' i tva texter som kunden ser. Dagtid pa main. Ingen deploy.

Claude granskade output/e2e_332/iphone_invid_vagg_0m.png 2026-10-30 15:45: kortet visar 'Område A: yttervagg 0 cm' och undertexten 'Den yttervagg som ligger närmast eldstaden'. Kallor i static/js/eldstad.js: ca rad 759 (': yttervagg ' i kortet for kand vagg) och ca rad 798 ('Den yttervagg som ligger ...').

Las om den har filen efter varje kontextsammanfattning. Rapportera under BO, BP, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS med unicode-escapes (ä), enkla citattecken. Inget befintligt test andras, tas bort eller skippas; kravs det: STOPP efter BO, lista testet och raden. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## BO — rattning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/332/KLAR. Baslinje enligt CLAUDE.md. Byt de tva strangarna till 'yttervägg' (unicode-escape). Sok sedan i static/js/eldstad.js, static/js/ui.js och static/index.html efter fler kundtexter med ASCII 'vagg', 'over', 'atstand', 'langs', 'hoger', 'vanster', 'omrade' (i strangar som visas, inte i variabel-/faltnamn eller data-attribut) och lista dem; ratta bara de som ar synliga texter i steg 3. Nytt test tests/test_stavning_steg3_333.py (Playwright, lokal server, KUNDFLODE=1): kortet for kand vagg och materialfragan innehaller 'yttervägg' och inte 'yttervagg'; plus en statisk kontroll att eldstad.js inte innehaller strangen ': yttervagg ' eller 'Den yttervagg'. Berorda tester: test_stavning_steg3_333.py, test_ingen_fraga_vid_yttervagg_ui_332.py, test_placering_zoner_ui_319.py, test_iphone_steg3_329.py, test_mobilzoom_331.py, test_frontend_kontrakt.py, test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Skriv BASLINJE.
Nyckelord: BASLINJE.

## BP — avslut
STATUS.md: '## Session 333 (2026-10-30) — Stavning yttervägg i steg 3' overst (skriv med a), 'Senast uppdaterad: 2026-10-30 (session 333)', under 20000 byte. Commit 'fix(session333): stavning yttervagg i steg 3' + push main. spegla_docs.py. Servern stoppad. granska.py --session 333 --bas <HEAD vid start> sist; rapporten aven till output/korningar/333/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
