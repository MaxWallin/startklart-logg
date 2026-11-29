# Session 411 — Rattning efter 410 (Claudes granskning av bilderna i output/e2e_410/): textblocket ligger pa planskissen, matttexter overlappar grannvyn, cc-mattet ritas fristaende, valmat nara valmningen fel. Dagtid pa main. Ingen deploy.

Bakgrund: 410 (sneddragning, A-punkt, cc-matt, valmat) — Claude laste bilderna fasadritning_nock_sadeltak_ey4_35.png, fasadritning_valmat_nara_valmningen_ex0_3.png, fasadsteget_nock_sadeltak_ey4_35.png och hittade:
F1. Textblocket 'Skorsten' (NVI-krav, A-punkt, cc-avstand) ritas MITT I planskissen och over B-pilen och skorstensrutan.
F2. Langsidans hogra mattkedja ('Skorsten över takbeläggning ...', 'Skorstenens topp ...') krockar med gavelns vanstra mattkedja ('Nock ...', 'Vägg ...') — texter overlappar mellan vyerna.
F3. cc-mattet ritas som ett kort fristaende streck med text hogt ovanfor skorstenen, inte som ett matt mellan skorstenens centrumlinje och nocken.
F4. VALMAT x=0,3 (inom valmningen, utanfor nocklinjens x-intervall): skorstenen sneddras 'for att inte ga genom nocken' trots att det inte finns nock dar; i gavelvyn (B) ritas skorstenen inne i taket (toppen 4,28 under nocken 4,97, texten 'Skorsten' over takfallet).
F5. 'fasadsteget_*.png' ar en bild av forhandsvisningens ritning, inte av steg 4 i webblasaren.
F6. 410 korde hela sviten seriellt mot specen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under LZ, MA, MB, MC, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE, inte heller seriellt (pytest tests/ ar forbjudet). Befintliga tester far andras BARA i tests/test_genomforing_410.py och BARA dar de laser F1-F4. Nya tester i tests/test_rattning_411.py. Bilder ENDAST via /api/generate/eldstad (zip) med lokal server, utan skorsten_over_nock_m (ingen override), Lahall 12:9 RATT byggnad 12,4 x 8,7 m, trakt 'LAHÄLL'.

## LZ — baslinje
Krav output/ko/410/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Las 410:s rapport och bilderna ovan sjalv (Read) och bekrafta F1-F5. Skriv BASLINJE.

## MA — rattning
F1: textblocket placeras i en fri yta som inte overlappar planskiss, pilar, skalstock, titelruta eller vyerna (t.ex. vanster om titelrutan eller ovanfor den); om det inte far plats: A3. F2: mellanrummet mellan vyerna beraknas sa att hogra mattkedjan i vy A och vanstra i vy B aldrig overlappar (mat textbboxar efter ritning och oka gap). F3: cc-mattet ritas som horisontell mattlinje med andmarken fran skorstenens streckade centrumlinje till nocken (lodrat streck vid nocken), placerad strax ovanfor skorstenens topp eller nockens hojd sa att den inte korsar annan text, texten 'Avstånd cc skorsten–nock X,XX m' intill linjen; langd = varde x 10 mm (1:100). F4: valmat — nockzonen och 'nock'-sneddragning galler bara inom nocklinjens x-intervall (avstandet till nocksegmentet < d/2 + fri); i valmningen ar orsak None och ingen A-punkt-rad om ingen flytt behovs. Gavelvyn (B) och langsidan ritar skorstenen fran takbelaggningen vid (px, py) till toppen, synlig framfor taket (vit fyllning bakom), aldrig inne i takfallet; texten 'Skorsten' over toppen. Samma kontroll for pulpettak och sadeltak nara gavlarna. F5: fasadsteg-bilden tas av steg 4 i webblasaren (Playwright, KUNDFLODE=1, dator 1440x900) med NVI-raden, A-punkt-raden och cc-raden synliga. Nyckelord: overlapp.

## MB — tester
tests/test_rattning_411.py: for sadeltak (nock, mitt, takfot, vagg), valmat (x=0,3 och 6,2), pulpettak och platt — (1) INGA textrutor pa sidan overlappar varandra (alla par, PyMuPDF get_text dict-bbox, tolerans 0,5 pt); (2) inga textrutor overlappar planskissens rektangel, titelrutan, skalstocken eller pilarna (get_drawings); (3) cc-mattets linje har langd varde*10 mm (±0,3) och ligger vid skorstenens centrumlinje och nocken; (4) valmat x=0,3: ingen 'nock'-sneddragning, skorstenens nedre kant = takbel vid (px,py) och toppen ovanfor takkonturen i bada vyerna; (5) skala 1:100 (409-testerna grona). Kor: tests/test_rattning_411.py, tests/test_genomforing_410.py, tests/test_skala_ritningar_409.py, tests/test_fasad_nvi3000_408.py, tests/test_nvi3000_407.py, alla fasadritningstester (grep 'fasadritning' i tests/, lista dem, kor bara dem), test_regelregister, test_frontend_kontrakt, test_docs_storlek, med lokal server: 0 failed, 0 skipped. Nyckelord: cc.

## MC — bilder och avslut
Bilder EFTER -> output/e2e_411/: fasadritning for sadeltak nock / mitt / takfot, valmat x=0,3 och x=6,2 (150 dpi ur zippen) + steg 4 dator. Oppna ALLA med Read och beskriv allt, aven det som ser fel ut; namn uttryckligen F1-F5 for varje bild (lost / inte lost). Commit med STATUS.md i SAMMA commit ('## Session 411 (2026-11-05) — Rättning efter 410: textblock, mått, cc-mått, valmat' overst, 'Senast uppdaterad: 2026-11-05 (session 411)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 411 --bas <HEAD fran LZ, alla 40 tecken> sist; rapporten aven till output/korningar/411/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
