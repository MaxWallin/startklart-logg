# Session 166 — Rättning efter granskning av 165 (skorsten i långsidevyn, bevis på riktig fastighet, bannertext)

Claudes beslut inom godkänd riktning (Justering 4 och 7, Max 2026-10-16). Körs på main efter 165 (7c8a191). Ingen deploy.

Läs först: CLAUDE.md, STATUS.md, output/korningar/165/rapport.md, startklart/generators/fasadritning.py (_rita_skorsten_pa_tak, _rita_vy_langsida, _rita_vy_gavel), scripts/e2e_165.py. Filer hittas med grep.

Granskningen av 165 hittade:
1. Långsidevyn (_rita_vy_langsida) för pulpettak: taklinjen vid nocken går rakt igenom skorstenen (pulpettak.png). Samma fel uppstår för sadeltak och valmat när skorstenen inte står i nocken.
2. Beviset ritades på en påhittad rektangel 12x8 m och utan KUNDFLODE=1. Specen krävde LAHÄLL 12:9 genom riktiga anrop.
3. sadeltak_mitt.png och sadeltak_nock.png har skorstenen på samma ställe (i nocken). Skorsten mitt på takfallet är inte visad.
4. sadeltak_mitt_zoom.png och sadeltak_nock_zoom.png är byte för byte identiska och visar marklinjen, inte skorstenen.
5. Bannertexten saknar å: 'utanpaliggande'. Rätt text: 'Konstruktionshandling tillkommer — utanpåliggande skorsten.' (äkta tankstreck, å via unicode-escape i JS).
6. kh_fall.txt visar ingen fasadritning i fallen vikt<400 och ingen vikt. Max beslut 2026-10-12: fasadritning krävs i alla fem kommuner, även vid befintlig skorsten.

## CN — Baslinje
Hela sviten med bash scripts/k.sh. Förväntat 2203 passed 1 skipped. Skriv BASLINJE och siffrorna.

## CO — Skorstenen framför taket i långsidevyn
- I _rita_vy_langsida: när takytans höjd vid skorstenen (sk_bot) ligger under nocken ska skorstenen ritas framför taket på samma sätt som i gavelvyn: vit fyllning med högre zorder än taklinjerna, sidolinjerna slutar på sk_bot, ingen linje under sk_bot. Nocklinjen och takfotslinjen får inte synas inne i skorstenen.
- Står skorstenen i nocken (sk_bot == nock) blir resultatet som i dag.
- Utanpåliggande skorsten och platt tak oförändrade.
- Nya tester i en ny testfil: pulpettak och sadeltak, långsidevyn, skorsten utanför nocken. Testa att skorstenen har en vit fyllning med högre zorder än alla taklinjer och att ingen skorstenslinje går under sk_bot.
Nyckelord: zorder.

## CP — Bannertext och fasadritningen i listan
- Rätta bannertexten enligt punkt 5. Sök efter fler 'utanpaliggande' i texter som kunden ser (inte i id, nycklar eller värden som 'utanpaliggande' i data/kod) och rätta dem.
- Utred punkt 6: varifrån kommer docs-listan i kh_fall.txt (vilket anrop)? Kör det riktiga kundflödet (KUNDFLODE=1) för Täby LAHÄLL 12:9 med ny invändig rökkanal och med befintlig skorsten, med en produkt utan vikt. Spara zip-medlemmarna till output/e2e_166/zip_ny.txt och zip_befintlig.txt. Fasadritning ska finnas i båda. Saknas den: STOPP för den punkten och skriv AVVIKELSE med orsak. Ändra inte kommunkrav eller data/byggr.
Nyckelord: utanpåliggande.

## CQ — Bevis på riktig fastighet
Lokal server med KUNDFLODE=1 (bash scripts/k.sh bash scripts/server.sh start, med KUNDFLODE=1 som i session 164). Täby LAHÄLL 12:9, byggnad 1, polygonen från Lantmäteriet som sidan hämtar. Rita via webbläsaren (Playwright) eller /api/eldstad/fasad_forhandsvisning med exakt den data sidan skickar. Inga påhittade byggnadsmått. Standardvärdena från fasadsteget (vägghöjd 2,7, taklutning 27°, skorsten 1,0).
Placeringar på planritningen (klick i canvas). Spara skorstenens avstånd till nocklinjen i meter för varje bild till output/e2e_166/placering.txt:
- a) nära nocken (under 0,3 m från nocklinjen)
- b) mitt på takfallet (minst 1,5 m från nocklinjen)
Bilder i output/e2e_166/ (PNG från förhandsvisningen):
- sadeltak_a.png, sadeltak_b.png, valmat_b.png, pulpettak_b.png, platt_b.png, utanpa.png
- Utsnitt runt skorstenen, 4 gånger förstorat, beräknat från skorstenens position i bilden (inte fasta koordinater): sadeltak_b_gavel_zoom.png, sadeltak_b_lang_zoom.png, pulpettak_b_gavel_zoom.png, pulpettak_b_lang_zoom.png, sadeltak_a_gavel_zoom.png. Kontrollera med cmp att inga två zoom-bilder är identiska och skriv resultatet till zoom_cmp.txt.
- Konstruktionshandling, tre fall i kundflödet (KUNDFLODE=1): produkt under 400 kg, produkt utan vikt, utanpåliggande. Spara bannerns synlighet och text samt zip-medlemmar till kh_fall.txt.
Nyckelord: KUNDFLODE.

## CR — Svit och avslut
- Hela sviten igen. 2203 passed eller fler, inga nya fel. Inget befintligt test ändras.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: 163–166 ej deployade.
- Kopiera STATUS.md och CLAUDE.md till output/docs/.
- granska.py sist, rapporten efter. Skriv ordet granska.
