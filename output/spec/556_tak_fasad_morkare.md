# 556 — Fasadritning: snyggare, mörkare tak (Max 2026-11-17 20:4x, 'spara till nästa deploy')

Ingen deploy. Commit + push på main. Följer med nästa samlade deploy (tillsammans med 555).

## AIF — Takyta med fyllning
Fil: startklart/generators/fasadritning.py, _rita_tak_langsida och _rita_tak_gavel (anropas rad ~1232 och ~1378).
I dag ritas taket bara som kontur. Ändra:
1. Takytan (polygonen mellan takfot och nock, per takform sadeltak/pulpettak/valmat; platt = smal list 0,15 m ovanför vägghöjden) fylls med grå ton: konstant _TAK_FARG = '#8c8c8c' (mellangrå), zorder=1, edgecolor='none'.
2. Takpannerader: tunna linjer parallella med takfoten var 0,30 m (verklig skala), färg _TAK_LINJE_FARG = '#5a5a5a', linewidth _LW_HJALP_PT, klippta mot takpolygonen (set_clip_path), zorder=2. Bara på långsidan (där taket syns som yta); i gavelvyn bara fyllning.
3. Takkonturen ritas som i dag (svart, _LW_KONTUR_PT) men med zorder=3 så den ligger över fyllningen.
4. Väggarna förblir vita/ofyllda. Skorstenen ritas redan vit med zorder 5-6 och ska fortfarande täcka taket helt (kontrollera visuellt).
5. Text och måttlinjer som hamnar inom takytan: lägg vit bakgrund (bbox facecolor='white', edgecolor='none', pad 0,5) så de är läsbara. Inga texter flyttas.
6. Förhandsvisningen (fasad_forhandsvisning) använder samma generator — ska få samma utseende utan egen kod.

## AIG — Test och bilder
Ny fil tests/test_tak_fyllning_556.py:
- för sadeltak, pulpettak, valmat och platt: fasad-PDF genereras; get_drawings på blad F-01 och F-02 hittar minst en fylld yta med färg (0,549, 0,549, 0,549) +-0,01 inom takets område; ingen fylld grå yta under takfotshöjden (väggarna vita).
- skorstenens vita fyllning ligger efter (ovanför) takfyllningen i ritordningen.
- befintliga layout-/överlapptester (test_pdf_layout_370, test_etiketter_overlapp_362 och alla tests/test_fasad*.py) körs och ska vara gröna. Faller ett befintligt test: STOPP för den delen, redovisa vilket och varför — ändra det inte.
Rendera PNG (150 dpi) av F-01 och F-02 för Lahäll 12:9-exemplet (sadeltak) och ett pulpettak till output/korningar/556/bilder/. Titta själv på varje bild: taket mörkgrått, texterna läsbara, skorstenen hel.
Kör grep först efter facecolor/fill i tests/ som kan låsa takets utseende.

## AIH — Avslut
granska.py sist. Commit 'Fasad: mörkare tak med pannrader (556)' + push main. Ingen deploy.
Rapport output/korningar/556/rapport.md med bildernas sökvägar och HEAD lokalt + origin/main.
