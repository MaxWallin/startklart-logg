# Session 204 — Rökrörsdiameter ur prestandadeklarationen: läsning, provlista och täckning (ingen skrivning)

Max beslut (backlog prio 1 dag, loggat 2026-10-19 16:15): rökrörsdiametern i steg 2 förifylls 1) med värdet ur prestandadeklarationen (DoP), 2) annars stosens ytterdiameter, 3) annars som i dag; visas som 'Rökrörsdiameter 150 mm (tillverkarens uppgift)' + Justera. Detta är steg A: läs DoP-dokumenten för de eldstäder där värdet går att få fram, ta fram provlista och täckning. Ingen skrivning till Neon (steg B kräver Max Godkänns på listan), ingen ändring i frontend (steg C). Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IO, IP, IQ, exakt de och inga andra.

## IO — baslinje
git switch main, git pull --ff-only, arbetskatalogen ren, HEAD = origin/main. output/ko/203/KLAR ska finnas (deployen klar eller stoppad; båda OK, inget mot servern här). python3 scripts/baslinje.py --head <HEAD>. Visa med grep var rökrörsdiametern finns i dag (specs-nycklar som rokror/stos/diameter, startklart/dop/parser, static/js/eldstad.js, knapparna 100/150/200/Annat) och vilket urval '77' avser (SELECT: verifierade eldstäder med DoP där diametern saknas i specs men finns i DoP-text, eller motsvarande — redovisa hur du kom fram till antalet). Skriv BASLINJE.

## IP — läsning och provlista
- Läs de lagrade DoP-dokumenten (befintliga läsfunktioner, lokal kopia eller R2 via befintlig kod) och extrahera rökrörs-/rökgasstutsens diameter i mm med källrad. Även stosens ytterdiameter där den finns (specs eller anvisning).
- Skriv resultatet till inbox/dop/rokror_204.csv: produkt-id, varumärke, modell, dop_varde_mm, stos_ytter_mm, föreslaget_varde_mm, källa (dokument + sida/rad), osäkerhet.
- Täckning: antal med DoP-värde, antal bara stos, antal utan något, fördelat per varumärke. Rimlighetskontroll: värden utanför 80-250 mm flaggas; samma serie med olika värden flaggas.
- Tio stickprov: visa källraden ordagrant.
- Skriv docs/ref/rokror_dop_tackning.md: sammanfattning överst, tabell, flaggor, förslag till steg B (exakt vilka rader som skulle skrivas och till vilken specs-nyckel) och steg C (vilken knapp som förväljs, avrundning till 100/150/200 eller 'Annat' med värdet).
Nyckelord: rokror_204.csv.

## IQ — avslut
- Inga tester ändras. Nya hjälpskript under scripts/ får finnas; kör då hela sviten.
- Commit 'docs(session204): rokrorsdiameter ur DoP, provlista (ej inlast)' med STATUS.md i SAMMA commit ('## ⏳ Session 204 (2026-10-19) — ...' överst, 'Senast uppdaterad: 2026-10-19 (session 204)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 204 --bas <HEAD från IO> --inga-arkiv sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
