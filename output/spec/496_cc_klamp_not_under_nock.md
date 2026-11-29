# Session 496 — Rattning + text: (1) fasadstegets 'Avstand cc skorsten–nock' ska vara samma som PDF:ens (fasad_forhandsvisning klampar placeringen mot inre linjen som /api/generate/eldstad); (2) skorsten under nock (fall 2/3) far tydlig etikett + Not 1 i fasadritningen. Dagtid pa main. Ingen deploy (deploy 497 efter granskning; Max har forhandsgodkant).

Underlag: output/kartlaggning_495/resultat.md (orsak: startklart/routes/eldstad.py:852-858 klampa_till_inre bara i generate, inte i fasad_forhandsvisning 1395-1420). Max 2026-11-11 16:00/16:05: deploy godkand i forvag; texten enligt Claudes forslag; 'lägg det i en not ifall det inte får plats på bilden'.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YP, YQ, YR, exakt de och inga andra.

## Regler
- Som output/spec/480_innervagg_genom_yttervagg.md ## Regler (las den). Montorsflodet och kundflodet i ovrigt oforandrade; payload och e-tjanstfalt oforandrade. data/regler, docs/regler, data/byggr, .claude/ rors inte.
- Regelgaranti: inga regelvarden (2,3 m, 25 grader, 1,0 m, 0,4 m) hardkodas i ny kod — de lases ur samma kalla som befintliga raden 'Krav enligt NVI 3000 (fall N): ...' (startklart/rules/nvi3000.py / data/regler/skorstenshojd_nvi3000.json). Faller testet mot frusen lista av regeltext (eller kraver texten en andring i data/regler): STOPP for YQ-texten, redovisa, gor YP anda. Regelexperten (.claude/agents/regelexpert.md) granskar den nya texten mot docs/regler/skorstenshojd_nvi3000.md och sparar output/granskning_regel/496.md.
- Tillatna testandringar: inga befintliga (om ett befintligt test laser den gamla texten 'Skorsten över nock -0,..' for fall 2: STOPP for YQ och redovisa). Nya testfiler: tests/test_cc_samma_ui_pdf_496.py, tests/test_not_under_nock_496.py.

## YP — samma cc i fasadsteget och PDF:en
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). I fasad_forhandsvisning-routen: samma riktning (eld_riktning_grad ur formularet, annars auto_riktning_grad) och samma klampa_till_inre pa lokal polygon som api_generate_eldstad, fore _bygg_fasad_dict — helst via en gemensam hjalpfunktion som bada routes anropar (en kalla). Test tests/test_cc_samma_ui_pdf_496.py: samma polygon (Lahall 12:9 som test_skorsten_sida_484) och samma oklampade placering nara ostra ytterväggen till bada endpoints; meta.avstand_cc_nock_m ur forhandsvisningen = vardet i fasadritningens meta ur generate (tolerans 0,01 m); plus ett fall langt fran vaggen (ingen klamp) dar vardena ocksa ar lika. Kor nya + test_skorsten_sida_484 + test_steg4_rader_414 + test_frontend_kontrakt + test_samtidighet_476 + test_docs_storlek (kundflodesfiler med KUNDFLODE=1 som i svit.sh fas B).
Nyckelord: klampa_till_inre.

## YQ — skorsten under nock: etikett + Not 1
Nar skorstenens mynning ligger under nock (skorsten_over_nock_m < 0, fall 2 eller 3) i fasadritningen (PDF och forhandsvisningens bild, samma generator):
1. Mattetiketten 'Skorsten över nock -0,59 m' ersatts av 'Skorstenen under nock 0,59 m (se not 1)' (vardet utan minustecken, tva decimaler som i dag).
2. Textblocket uppe till hoger far efter de befintliga raderna: 'Not 1: Skorstenen under nock 0,59 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten–nock 3,75 m (minst 2,3 m) och taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.' — fall 3: '... (NVI 3000, fall 3): avstånd skorsten–nock X m (minst 2,3 m) och taklutning Y° (högst 25°) ger krav minst 1,0 m över taktäckningen.' Alla tal ur samma berakning som ritningen (cc, taklutning, kravet) och troskelvardena ur regelkallan. Radbrytning inom textblockets bredd; far noten inte plats i blocket: placera den under ritningarna ovanfor namnrutan. Fall 1 (alltid over nock) oforandrat.
3. Test tests/test_not_under_nock_496.py: fall 2 (Lahall 12:9 SO-placering, 27°) och fall 3 (samma men taklutning 20°): PDF-texten innehaller exakt etiketten och Not 1 med ratt tal; ingen 'över nock -'; inga textoverlapp (get_window_extent/shapely, tolerans 0) och all text inom sidan; fall 1-fall oforandrat. Stavning med å/ä/ö (unicode-escapes i koden). Rendera fall 2 och fall 3 till PNG (120 dpi) i output/korningar/496/ och beskriv.
Nyckelord: Not 1.

## YR — avslut
Regelexpertens granskning output/granskning_regel/496.md (ska vara utan anmarkning, annars redovisa). STATUS.md '## Session 496 (2026-11-11) — Samma cc i fasadsteg och PDF + not for skorsten under nock' overst, 'Senast uppdaterad: 2026-11-11 (session 496)', under 20000 byte. Om nya testfiler kraver kundflodet: lagg dem i scripts/svit_kundflode.txt. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 496 --bas <HEAD fran YP, 40 tecken> sist; rapporten aven till output/korningar/496/rapport.md. Skriv ordet granska.
Nyckelord: granska.
