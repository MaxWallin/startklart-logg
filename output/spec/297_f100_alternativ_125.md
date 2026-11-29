# Session 297 — Jotul F 100 ECO.2 i steg 2: 150 mm forifyllt med texten att 125 mm ocksa gar enligt tillverkaren + Justera. Ingen deploy.

Max beslut 2026-10-27 (klickval 'Forifyll 150 + Justera'): Jotul svarade att F 100 har O125 invandigt pa stosen och O150 utvandigt, valfritt (inbox/dop/jotul_svar_2026-10-27.md). Session 296 lagger in 150 mm i registret for de fyra F 100-posterna. Kunden ska se texten exakt: 'Rökrörsdiameter 150 mm (125 mm går också enligt tillverkaren)' med Justera, pa samma satt som 282:s Contura-text.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WU, WV, WW, exakt de och inga andra.

## Krav
1. Uppgiften om alternativet ligger INTE i databasen (ingen skrivning mot Neon). Lagg den i en liten datafil i repot, t.ex. startklart/data/rokror_alternativ.json: {produkt_id: 125} for exakt de fyra F 100-id:na b1c1c214-5a70-4783-921c-56a0c255bfc5, 74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f, ab255dd2-c278-46da-9526-b7d6a7c95724, 78ca984a-aa1a-4d72-b90b-ad599b38984c. routes/produkter.py exponerar falt rokror_alternativ_mm (null for alla andra) pa samma satt som 282 exponerar rokror_endast_ytterdiameter.
2. eldstad.js: nar rokror_alternativ_mm finns visas texten ovan i stallet for standardtexten; siffran 150 ur registret, 125 ur faltet. Justera fungerar som i dag. Alla andra produkter oforandrade (Contura-texten fran 282, Jotul F 305 B dold, ovriga '(tillverkarens uppgift)'/'(enligt installationsanvisningen)').
3. Bilder (lokal server, riktigt flode): steg 2 med Jotul F 100 ECO.2 LL vald, dator + iPhone 390x844 -> output/korningar/297/*.png; las och beskriv. Lokalt kan registret sakna 150 for F 100 om 296 inte speglats lokalt: redovisa och anvand en testprodukt i testerna, inte en andring i Neon.

## Regler
Som 292_rivning_varning_pilotruta.md ## Regler (las den). Inget befintligt test andras, tas bort eller skippas; nya tester i tests/test_rokror_alternativ_297.py. Mot Neon bara SELECT. Ingen deploy, inga mejl, inga kommandon mot servern.

## WU — baslinje
Krav output/ko/296/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa med grep hur 282 exponerar rokror_endast_ytterdiameter och var eldstad.js valjer text. SELECT de fyra F 100-id:na (rokror_diameter_mm, kalla). Skriv BASLINJE.

## WV — alternativet i steg 2
Krav 1-3. Nyckelord: rokror_alternativ_mm.

## WW — tester och avslut
tests/test_rokror_alternativ_297.py: API ger rokror_alternativ_mm 125 for de fyra och null for en annan Jotul och en Contura; texten visas exakt for F 100 och inte for andra; Justera andrar vardet. Hela sviten: 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_297.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Mal 0 fel; instabilt = AVVIKELSE med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 297 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 297)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 297 --bas <HEAD fran WU> sist; rapporten aven till output/korningar/297/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
