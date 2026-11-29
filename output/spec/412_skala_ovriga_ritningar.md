# Session 412 — Skalkontroll och rattning av ovriga ritningar (planritning, situationsplan, planskiss, takplansritning, rivningsplan) + riktig bild av fasadsteget. Dagtid/natt pa main. Ingen deploy.

Bakgrund: 409 hittade att fasadritningen var hoptryckt i sidled (rattat). 409:s matning visade att storsta horisontella linjen i planritning_inomhus for ett 12,4 m hus ar 40,6 mm (vid angiven skala 1:100 vantas 124 mm) — misstankt samma fel. Ovriga ritningar ar inte matta. 411 lyckades inte ta en bild av steg 4 (fasadsteget) i webblasaren (tom panel utan data fran steg 1-3).

Las om den har filen efter varje kontextsammanfattning. Rapportera under MD, ME, MF, MG, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE, inte heller seriellt (pytest tests/ ar forbjudet). Inga befintliga tester andras: laser ett test en felaktig skala -> STOPP efter ME med lista. Nya tester i tests/test_skala_ovriga_412.py. Bilder ENDAST via /api/generate/eldstad resp. rivningsrouten (zip) med lokal server, utan skorsten_over_nock_m (ingen override). Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## MD — baslinje
Krav output/ko/411/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Skriv BASLINJE.

## ME — matning (fore)
Skript output/e2e_412/mat_skala.py (PyMuPDF get_drawings + get_text): for varje ritning las den angivna skalan ur PDF-texten ('Skala 1:NNN') och skalstocken, och mat en kand langd: planritning_inomhus (husets ytterväggar 12,4 x 8,7 m for Lahall 12:9), situationsplan (byggnadens sida ur Lantmateriets polygon och skalstocken), planskissen i fasadritningen (1:200), takplansritning och rivningsplan om de har skala. Tabell: ritning | angiven skala | matt | verklig langd | mm pa papper | faktisk skala | ratt (ja/nej, tolerans 1 %). Ar en ritning utan angiven skala: skriv det. Nyckelord: skala.

## MF — rattning och tester
Ratta varje ritning som inte foljer sin angivna skala (samma metod som 409: axes-bredd i mm = xlim-omfang x 1000 / skala, aspect equal, marginaler utanfor axes, A3 om A4 inte racker) — eller, om ritningen medvetet inte ar skalenlig (t.ex. 'skalfri skiss'), andra INTE geometrin utan rapportera och foresla text. tests/test_skala_ovriga_412.py: per rattad ritning, uppmatt langd = verklig x 1000 / skala (±1 %), skalstockens langd stammer, ingen text utanfor papperet. Kor nya + alla tester for de berorda generatorerna (grep i tests/, lista dem) + test_skala_ritningar_409 + test_rattning_411 + test_docs_storlek, med lokal server: 0 failed, 0 skipped. Nyckelord: 1:100.

## MG — fasadstegets bild, bilder och avslut
Bild av steg 4 (fasadsteget) i webblasaren (Playwright, KUNDFLODE=1, lokal server, dator 1440x900): ga igenom steg 1-3 pa riktigt (sok Lahall 12:9 / anvand samma flode som tests/test_frontend_klick.py eller scripts/e2e_prod.py mot http://127.0.0.1:8000, placera eldstaden mitt i huset och en gang pa nocklinjen) sa att fasadpanelen visar NVI-raden, A-punkt-raden och cc-raden. Fungerar det inte: AVVIKELSE med orsak, ingen fejkad bild. Bilder EFTER -> output/e2e_412/ (varje rattad ritning + steg 4). Oppna ALLA med Read och beskriv allt, aven det som ser fel ut. Commit med STATUS.md i SAMMA commit ('## Session 412 (2026-11-05) — Skala i övriga ritningar + bild av fasadsteget' overst, 'Senast uppdaterad: 2026-11-05 (session 412)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 412 --bas <HEAD fran MD, alla 40 tecken> sist; rapporten aven till output/korningar/412/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
