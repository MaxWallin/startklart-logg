# Session 296 — Deploy av data: rokrorsdiameter 150 mm for de 11 Jotul utan varde, enligt tillverkarens mejlsvar. Godkand av Max i chatten 2026-10-27.

Max beslut 2026-10-27 (klickfragor): (1) 150 mm for F 200 V2, F 205 V2, F 164, F 166 och I 320 FRL Godkanns, kalla tillverkarens uppgift (mejl fran Jotul 2026-10-27); (2) F 100 ECO.2 (Ø125 invandigt eller Ø150 utvandigt, valfritt enligt Jotul): forifyll 150 + Justera. Kallan ar inbox/dop/jotul_svar_2026-10-27.md (Jotuls svar ordagrant). Texten i steg 2 for F 100 ('125 mm gar ocksa') gors i en separat kodsession, inte har.

Exakt dessa 11 produkt_id (fran inbox/dop/rokror_232.csv) far specs.rokror_diameter_mm = 150:
b1c1c214-5a70-4783-921c-56a0c255bfc5 F 100 ECO 2 LL
74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f F 100 ECO 2 LL SE
ab255dd2-c278-46da-9526-b7d6a7c95724 F 100 ECO.2 LL
78ca984a-aa1a-4d72-b90b-ad599b38984c F 100 ECO.2 LL SE
2955b3c9-48f3-4c0f-8415-c2a65771d06b F 200 V2
c6ab6691-b0ec-441f-9300-8994bdcb6f2f F 200 V2
48918c45-af7c-4cec-9839-e832d6ea789f F 205 V2
a5e7f3c9-7533-4c41-8889-d5cd330419b7 F 205 V2
16095a64-f7a3-4028-ba25-56512db4142f F 164
db2e01bc-3253-47f5-becc-f19278646020 F 166
660e1cab-b183-44e4-8382-aba9588e56af I 320 FRL

Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller lasande ssh), ingen webbhamtning.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WQ, WR, WS, WT, exakt de och inga andra.

## WQ — baslinje och kontroll fore
git switch main, git pull --ff-only, HEAD = origin/main (visa). Smutsig arbetskatalog eller opushade commits som inte ar sessionens egna: STOPP. inbox/dop/jotul_svar_2026-10-27.md finns (visa). SELECT for de 11 produkt_id: varumarke, modell, specs.rokror_diameter_mm, kalla_falt.rokror_diameter_mm, stos_ytterdiameter_mm. Alla 11 ska finnas, vara Jotul och sakna rokror_diameter_mm; annars STOPP. SELECT antal produkter med rokror_diameter_mm totalt och per varumarke (fore; vantat Jotul 61). Spara output/korningar/296/fore.json. Visa med grep vilka varden kalla_falt.rokror_diameter_mm har i dag i koden och vilken text varje varde ger i steg 2 (t.ex. 'anvisning' -> '(enligt installationsanvisningen)'). Valj det befintliga varde som ger '(tillverkarens uppgift)'; finns inget sadant varde: STOPP (ny kalla = Claude fragar Max). Skriv BASLINJE.

## WR — skript med torrkorning
scripts/skriv_rokror_296.py med samma monster som scripts/skriv_rokror_234.py (jsonb-merge, inget annat falt rors): de 11 id:na hardkodade, varde 150, kalla enligt WQ, kall-referens 'jotul_svar_2026-10-27' om monstret har ett sadant falt (annars inte). Utan skrivflagga bara utskrift; med --apply kravs --bekrafta 11 och att alla 11 saknar varde. Nytt test tests/test_skriv_rokror_296.py med patchad DB (ingen Neon): exakt 11 id, 150, fel --bekrafta avbryter, satt varde avbryter. Torrkorning: exakt 11.
Nyckelord: torrkorning.

## WS — skrivning och kontroll
Kor kommandot under WS i prompten (ordagrant, en gang). SELECT efterat: de 11 har 150 och kallan fran WQ; totalt = fore + 11; Jotul 72 med varde (0 utan); stos_ytterdiameter_mm orord.
Nyckelord: rokror_diameter_mm.

## WT — avslut
Hela sviten: 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_296.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Faller ett test pa grund av ny data: andra inte testet, redovisa. docs/ref/rokror_dop_tackning.md: rad 'Inlast i registret 2026-10-27 (session 296): 11 Jotul 150 mm enligt tillverkarens mejlsvar (inbox/dop/jotul_svar_2026-10-27.md); F 100 ECO.2 valfritt 125/150, 150 forifyllt.' Commit med STATUS.md i SAMMA commit ('## ⏳ Session 296 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 296)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 296 --bas <HEAD fran WQ> sist; rapporten aven till output/korningar/296/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
