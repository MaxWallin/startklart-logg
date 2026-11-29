# Session 209 — Läs in 13 hämtade vikter i registret (Neon). Godkänd av Max i chatten 2026-10-19.

Max beslut 2026-10-19: de 13 vikterna från session 202 (inbox/vikt/forslag_202.csv; tabellen i docs/ref/eldstad_vikt_saknas.md avsnitt 'Hämtning 2026-10-19': Contura 51, 510, 52, 620S, 620T, 660T, 810 Classic, i8 Cosi Low, i8 FS R; Jøtul F 163 C, F 176, F 520 HT, I 320 FRL) skrivs till registret. Detta är en skrivning i produktionsdatabasen: exakt dessa 13 rader, bara fältet vikt_kg (och källfält som verktyget redan sätter), inget annat. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IV, IW, IX, IY, exakt de och inga andra.

## IV — baslinje och kontroll före
git switch main, git pull --ff-only, ren arbetskatalog, HEAD = origin/main. output/ko/205/KLAR ska finnas. python3 scripts/baslinje.py --head <HEAD>. Visa inbox/vikt/forslag_202.csv: exakt 13 rader med status FORSLAG, och att de 13 (produkt-id, modell, vikt) stämmer mot tabellen i docs/ref/eldstad_vikt_saknas.md. Avvikelse i antal eller värden: STOPP. SELECT: nuvarande vikt_kg och kalla-fält för de 13 produkt-id:na (ska vara tomma). Spara som återställningsfil output/korningar/209/fore.json (id, modell, nuvarande specs-värden för vikt och källa). Skriv BASLINJE.

## IW — torrkörning
python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv (utan --apply): visa att exakt 13 rader skulle skrivas och vilka fält. Stämmer det inte: STOPP.
Nyckelord: torrkörning.

## IX — skrivning och kontroll
- Kör kommandot under IX i prompten (ordagrant, en gång).
- SELECT efteråt: de 13 har vikt_kg enligt tabellen och källa satt; inga andra produkter ändrade (räkna verifierade eldstäder med vikt före/efter: ska öka med exakt 13; saknar vikt: 73 → 60).
- Kör scripts/eldstad_matt_tackning.py och visa ny täckning för vikt.
- Visa att ingen av de 13 passerar 400 kg (konstruktionshandling påverkas inte).
Nyckelord: vikt_kg.

## IY — avslut
- Hela sviten (standardserver). Faller ett test på grund av den nya datan: ändra inte testet, redovisa exakt vilket och varför (Max beslutar).
- docs/ref/eldstad_vikt_saknas.md: rad 'Inläst i registret 2026-10-19 (session 209)' under Hämtning-avsnittet. Commit med STATUS.md i SAMMA commit ('## ✅ Session 209 (2026-10-19) — 13 vikter inlästa i registret' överst, 'Senast uppdaterad: 2026-10-19 (session 209)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 209 --bas <HEAD från IV> --inga-arkiv sist, rapporten efter och även till output/korningar/209/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
- Återställning (bara om något blivit fel): sätt tillbaka värdena ur fore.json för de 13 id:na — redovisa, gör det inte på egen hand utan att något fel visats.
