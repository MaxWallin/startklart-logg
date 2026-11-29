# Session 273 — Max fyra justeringar i eldstadsflödet: mindre symbol för komplementbyggnad, rökrör bara när uppgift saknas, tilluftsintag hos grannar bort, entreprenör bara företagsnamn. Ingen deploy.

Beslut av Max i chatten 2026-10-25 (se beslutsloggen):
1) Symbolen för komplementbyggnad i valrutorna (static/js/byggval.js) ska vara mindre än symbolen för småhuset.
2) Rökrörsdiameter visas BARA när vald tillverkare och modell faktiskt saknar rökrörsdiameter i registret. Inte som standard, inte innan modell är vald.
3) Fältet 'Tilluftsintag på grannhus som kan störas av röken' tas bort. Det är gammalt; vi mäter själva avståndet till närmaste byggnad (narmaste_bostad_m).
4) Entreprenör: bara Företagsnamn. Allt annat bort (Org.nr, Kontaktperson, Telefon, E-post, knappen Rensa uppgifter).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under TC, TD, TE, TF, TG, TH, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md (session 272) och docs/ref/ko.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Befintliga tester får ändras BARA i filerna på raden 'Tillatna testandringar' i prompten och BARA för punkterna 1-4 ovan; varje ändrat test redovisas i rapporten med gammal och ny förväntan. Teständringar görs med Edit-verktyget, aldrig via python/sed/redirect. Inga tester tas bort eller skippas utom de som bara prövar det borttagna tilluftsfältet eller de borttagna entreprenörsfälten i kundflödet (redovisa vart och ett). Nya tester i ny fil tests/test_max_justeringar_273.py. Kommunernas krav (data/byggr/*.json) och resolver.py oförändrade. kundguide_layout.py oförändrad. Kartans bakgrund/byggnadsstil oförändrad. Montörsflödet (KUNDFLODE=0): punkt 4 gäller INTE där (mejlet behöver kontaktuppgifterna); punkt 1, 2 och 3 gäller båda flödena. Använd aldrig ScheduleWakeup eller Monitor; hela sviten alltid med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md:s avslut är tillåten, ingen annan radering. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## TC — baslinje
Kräv output/ko/272/KLAR. git switch main, git pull --ff-only, HEAD = origin/main = dc6afa2 (visa). Baslinje enligt CLAUDE.md. Bilder FÖRE (iPhone 390x844 + dator 1280x900, KUNDFLODE=1, eldstad 0162 MENJA 6): valrutorna för byggnad i steg 3, steg 2 innan varumärke valts, steg 2 rökkanal + entreprenör → output/korningar/273/fore_*.png. Skriv BASLINJE.

## TD — mindre symbol för komplementbyggnad (punkt 1)
I byggvalIcon: Komplementbyggnad, Ekonomibyggnad och Övrig byggnad får width/height 24, alla andra 34 (småhus, flerbostadshus, industri). Rutans höjd och textrad oförändrade (symbolen centreras). Gäller både rivning (#rv-byggval) och eldstad (#eld-byggval). Nyckelord: symbol.

## TE — rökrörsdiameter bara när uppgift saknas (punkt 2)
#eld-rokror-wrap är dold från start i båda flödena (även i statisk HTML och efter eldKundflodeApplyFalt) och visas bara när: (a) en modell ur registret är vald OCH registret saknar rökrörsdiameter för den, eller (b) manuellt läge ('Annan tillverkare') där BÅDE tillverkare och modell är ifyllda. Byte av märke/modell eller tömning döljer fältet igen och nollställer värdet. Modell med registervärde: fältet förblir dolt (värdet skickas som i dag). Valideringen kräver diameter bara när fältet är synligt. Kontrollera att montörsflödets eldManualMode och eldKundflodeApplyFalt inte längre visar fältet som standard. Nyckelord: rokror.

## TF — tilluftsintag hos grannar bort (punkt 3)
Ta bort #eld-tilluft-sec/#eld-tilluftsintag-grannhus ur static/index.html, eldUpdateTilluft och fd.append('tilluftsintag_grannhus') ur static/js/eldstad.js (båda ställena). Servern kräver inte längre tilluftsintag_grannhus i något flöde (inga 400 för saknat värde). Handlingarna bygger uppgiften ur narmaste_bostad_m: >= GRANNHUS_TILLUFT_M gäller befintlig auto-text; < GRANNHUS_TILLUFT_M ny text 'Närmaste bostadshus på annan fastighet ligger ca X m från byggnaden.' (X heltal); okänt avstånd: raden utelämnas helt. Ett gammalt klientvärde ignoreras. Redovisa var texten syns (PDF, guide, mejl) och vilken text Max ser. Nyckelord: tilluft.

## TG — entreprenör bara företagsnamn (punkt 4)
I kundflödet (KUNDFLODE=1) visas bara Företagsnamn (obligatoriskt) under Entreprenör; Org.nr, Kontaktperson, Telefon, E-post och knappen Rensa uppgifter visas inte och skickas inte. Servern kräver dem inte i kundflödet; handlingar, guide och zip fungerar utan dem (inga tomma rader som 'Kontaktperson: ' i PDF:erna — kontrollera med en riktig generering via routen). Montörsflödet oförändrat (fälten och 400-reglerna kvar). Nyckelord: entreprenor.

## TH — avslut
Bilder EFTER (samma vyer som TC) → output/korningar/273/efter_*.png; läs dem och beskriv. Nya tester i tests/test_max_justeringar_273.py: ikonstorlek 24/34; rökrör dolt före modellval, dolt vid modell med registervärde, synligt vid modell utan värde, synligt i manuellt läge först när tillverkare+modell ifyllda; inget tilluftsfält i HTML och 200 utan tilluftsintag_grannhus; kundflödet bara företagsnamn, montörsflödet oförändrat. Hela sviten mot nystartad server, mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 273 ...' överst, 'Senast uppdaterad: 2026-10-25 (session 273)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 273 --bas <HEAD från TC> sist; rapporten även till output/korningar/273/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
