# Session 281 — Contura: invandigt rokrorsmatt for de 48 med bara utvandigt stosmatt (lasning, ingen skrivning)

Bakgrund: 48 Contura har i registret rokrorsdiameter 150 mm ur anvisningen ('Anslutningsstosens diameter ar/mater 150 mm utvandigt', session 204/210). Max 2026-10-25 (273): bara utvandigt matt raknas som saknat, sa kunden far faltet. kontrollera_integritet visar 1 FEL (48 Contura endast_ytterdiameter). Max 2026-10-26: 'Utveckla 4. Kan vi hitta alla 48 invandiga matt?' Detta ar steg A: las och klassa. Ingen skrivning till Neon (steg B = Max), ingen frontendandring, ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UK, UL, UM, exakt de och inga andra.

## UK — baslinje
git switch main, git pull --ff-only, arbetskatalogen ren, HEAD = origin/main. python3 scripts/baslinje.py --head <HEAD>. Ta fram de 48 med SELECT (Contura, rokrorsdiameter kalla anvisning, endast_ytterdiameter eller motsvarande; redovisa fragan) och jamfor mot inbox/dop/rokror_204.csv (48 rader 'anvisning (contura jsonl)'). Avvikande antal: redovisa, fortsatt med SELECT-listan. Skriv BASLINJE.

## UL — lasning och klassning
- Kallor i denna ordning: (1) lagrade anvisningstexter inbox/dop/contura_anvisning*.jsonl och inbox/dop/contura/*.pdf, (2) Conturas svenska installationsanvisning (iav_*_se.pdf) pa contura.eu eller assetstorecontura.nibe.se: bara GET, respektera robots.txt, minst 2 s mellan anrop, spara till inbox/dop/contura_iav_281/ (samma hamtningsregler som 202, Max Godkanns 2026-10-19). Ingen annan doman.
- Extrahera per produkt ALLA rader om rokror/stos/anslutning/diameter, inklusive figurtexter som 'ID', 'OD', 'innerdiameter', 'invandig', 'passar rokror', 'tillbehor', med sida.
- Klassa per produkt: A = invandigt matt for rokroret uttryckligen angivet (t.ex. 'rokror med invandig diameter 150 mm', 'ID 150'); B = figur med ID/OD dar ID kan lasas entydigt; C = bara stosens utvandiga matt; D = motstridigt (olika varden i olika kallor eller sprakversioner); E = ingen anvisning hittad. Gissa aldrig: forslag bara for A och B.
- Skriv inbox/dop/rokror_281.csv: produkt_id, modell, nuvarande_mm, klass, invandigt_mm, kalla (fil/URL + sida), kalla_rad (ordagrann), anmarkning.
- Tackning A/B/C/D/E. Rimlighet: varden utanfor 100-200 mm flaggas; samma serie med olika varden flaggas; skillnad mot nuvarande 150 flaggas.
- Tio stickprov: visa kallraden ordagrant, minst ett per klass som finns.
- Skriv docs/ref/rokror_contura_invandigt.md: sammanfattning overst (hur manga av 48 som far invandigt matt), tabell, flaggor, och forslag till steg B (vilka rader, vilken specs-nyckel/kalla, hur kontrollera_integritet da blir 0 FEL for dessa).
Nyckelord: rokror_281.csv.

## UM — avslut
- Inga befintliga tester andras, tas bort eller skippas. Nya hjalpskript under scripts/ far finnas med nya tester; kor da hela sviten med nohup + disown och sleep 500 + tail i forgrunden.
- Commit 'docs(session281): contura invandigt rokrorsmatt, provlista (ej inlast)' med STATUS.md i SAMMA commit ('## Session 281 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 281)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. Radera inget som specen inte namner (gallra_lokalt.py enligt CLAUDE.md ar tillaten). granska.py --session 281 --bas <HEAD fran UK> --inga-arkiv sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
