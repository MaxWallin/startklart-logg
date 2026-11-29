# Session 396 — Fyra andringar (Max 2026-11-04 17:10): 'Bygga nytt' bort fran startsidan, 'Ny invändig rökkanal' = Kommer snart, 'Sovrum' forst pa overvaningen, 'Hall' bort ur bada rumslistorna (4 alternativ pa en rad). Dagtid pa main. Ingen deploy.

Kartlaggning: output/spec/395_kartlaggning_resultat.md (folj den; avsnittet 'Forslag pa byggsession' ar planen, beteckningarna dar heter har JR-JV).

Las om den har filen efter varje kontextsammanfattning. Rapportera under JR, JS, JT, JU, JV, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/ko.md och output/spec/395_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop (KUNDFLODE=1 for bilder). Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester far andras BARA i filerna pa raden 'Tillatna testandringar' i prompten och BARA dar de valjer/klickar 'invandig' i UI; varje andrat test redovisas med gammal och ny forvantan; med Edit-verktyget. Inga tester tas bort eller skippas. Nya tester i tests/test_fyra_andringar_396.py. Backend (routes, rules, generators, data/byggr) oforandrad — logiken for invandig/utanpaliggande behalls. Montorsflodet (KUNDFLODE=0) far samma rokkanals- och rumsandring (delad HTML). Kor bara berorda testfiler (test_frontend_klick.py, test_frontend_eldstad_behavior.py, test_stegmatare_rokkanal.py, test_planritning_rum_ui_316.py, test_frontend_sektioner.py, startsidans tester som grep visar) + test_frontend_kontrakt.py + test_docs_storlek + den nya filen; INTE hela sviten. Egna hjalpskript under output/e2e_396/. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inget mot startklart.ai eller servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## JR — baslinje och startsidan
Krav output/ko/395/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. static/js/ui.js buildCats(): 'bygga_nytt' filtreras bort fran startsidan (CATS-posten behalls). grep i tests/ efter startsidans korttexter for att hitta berorda tester. Skriv BASLINJE.
Nyckelord: BASLINJE.

## JS — rokkanal
static/index.html: raden 'Ny invändig rökkanal' far exakt samma struktur och utseende som 'Ny utanpåliggande skorsten' (check-row-soon, input disabled utan onchange, badge 'Kommer snart'). 'Befintlig skorsten' forvald och enda valbara. scripts/e2e_prod.py: standardvardet for --rokkanal blir 'befintlig'. Nyckelord: rokkanal.

## JT — rumslistorna
Bottenvaningen (#eld-rum-seg): Vardagsrum (forvald), Kök, Sovrum, Annat. Overvaningen (#eld-rum-ov-seg): Sovrum (forvald, aria-pressed), Vardagsrum, Kök, Annat; hidden input eld-rum-ov = 'Sovrum'; eldRumOvToggle() aterstaller till Sovrum. Hall bort i bada. Bada listorna klassen ruta-grid-rad med --rad-kolumner:4 (en rad pa dator och iPhone). Nyckelord: Sovrum.

## JU — tester
tests/test_frontend_klick.py: valet av 'invandig' i UI byts mot befintlig enligt kartlaggningen (redovisa nytt antal handlingar mot MAX_HANDLINGAR_ELDSTAD). Nya tester i tests/test_fyra_andringar_396.py: (a) startsidan visar inte 'Bygga nytt' (dator + iPhone); (b) input rokkanal=invandig ar disabled, raden har 'Kommer snart', befintlig ar checked; (c) bottenvaningen exakt [Vardagsrum, Kök, Sovrum, Annat] i ordning, Vardagsrum forvald; (d) overvaningen exakt [Sovrum, Vardagsrum, Kök, Annat], Sovrum forvald och skickas som rum_overvaning; (e) 'Hall' finns inte som knapp; (f) alla fyra knappar i varje lista har samma offsetTop (en rad) vid 1440 och 390 bredd; (g) KUNDFLODE=0 samma; stavning med å/ä/ö. Kor tillatna + nya + berorda testfiler + test_frontend_kontrakt.py. Riktig generering via routen (lokal server, 0160 LAHÄLL 12:9, befintlig skorsten, overvaning med Sovrum): 200 och zip, och planritningens PDF-text innehaller 'SOVRUM' eller 'Sovrum' for overvaningen (visa). Nyckelord: Hall.

## JV — bilder och avslut
Bilder EFTER (lokal server, dator 1440x900 dsf 2 + iPhone 390x844) -> output/e2e_396/: startsida, steg 2 rokkanal, steg 3 rumsval bada vaningarna. Oppna med Read och beskriv allt, aven det som ser fel ut (radbrytning, avklippt text). Commit med STATUS.md i SAMMA commit ('## Session 396 (2026-11-04) — Fyra ändringar: startsida, rökkanal, rumsval' overst, 'Senast uppdaterad: 2026-11-04 (session 396)', under 20000 byte); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 396 --bas <HEAD fran JR, alla 40 tecken> sist; rapporten aven till output/korningar/396/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
