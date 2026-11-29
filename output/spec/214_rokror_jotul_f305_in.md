# Session 214 — Rökrörsdiameter 150 mm för 8 Jøtul F 305 in i registret (Neon). Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20: de 8 rader i inbox/dop/rokror_212.csv med status FORSLAG (alla Jøtul F 305-varianter, 150 mm, källrad 'Røykrørsdimensjon: Ø 150 mm' ur monteringsanvisningen på cdn.byggtjeneste.no) får specs.rokror_diameter_mm = 150 med kalla_falt.rokror_diameter_mm = 'anvisning'. Skrivning i produktionsdatabasen: exakt 8 rader, bara dessa två fält. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KD, KE, KF, KG, exakt de och inga andra.

## KD — baslinje och kontroll före
git switch main, git pull --ff-only, HEAD = origin/main. output/ko/212/KLAR ska finnas. Ospårade filer: redovisa och fortsätt. Visa ur inbox/dop/rokror_212.csv exakt 8 rader med status FORSLAG, alla varumärke Jøtul, modell som börjar med 'F 305', föreslaget 150; annars STOPP. SELECT nuvarande specs.rokror_diameter_mm och kalla_falt för de 8 id:na (ska vara tomma; redan satt med annat värde: STOPP). SELECT totalt antal produkter med rokror_diameter_mm (före). Spara output/korningar/214/fore.json. Skriv BASLINJE.

## KE — skript med torrkörning
Skriv scripts/skriv_rokror_214.py med samma mönster som scripts/skriv_rokror_210.py (jsonb-merge, inget annat fält rörs): läser rokror_212.csv, filtrerar exakt raderna ovan, utan skrivflagga bara utskrift av vad som skulle ändras; med skrivflagga kräver det --bekrafta 8 och att antalet stämmer. Nytt test tests/test_skriv_rokror_214.py med patchad DB (ingen Neon). Kör torrkörningen: exakt 8.
Nyckelord: torrkörning.

## KF — skrivning och kontroll
- Kör kommandot under KF i prompten (ordagrant, en gång).
- SELECT efteråt: de 8 raderna har rokror_diameter_mm = 150 och kalla 'anvisning'; totalt antal med rokror_diameter_mm = före + 8 (ingen annan ändrad); stos_ytterdiameter_mm orörd.
Nyckelord: rokror_diameter_mm.

## KG — avslut
- Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Faller ett test på grund av den nya datan: ändra inte testet, redovisa.
- docs/ref/rokror_dop_tackning.md: rad 'Inläst i registret 2026-10-20 (session 214): 8 Jøtul F 305, 150 mm (NOBB-anvisning)'. Commit med STATUS.md i SAMMA commit ('## ✅ Session 214 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 214)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 214 --bas <HEAD från KD> --inga-arkiv sist; rapporten även till output/korningar/214/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
