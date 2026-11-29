# Session 207 — Rökrörsdiameter 150 mm för 48 Contura-produkter in i registret (Neon). Godkänd av Max i chatten 2026-10-19.

Max beslut 2026-10-19: (1) de 48 Contura-produkter där installationsanvisningen anger diametern (inbox/dop/rokror_204.csv, kalla = 'anvisning (contura jsonl)', alla 150 mm) får specs.rokror_diameter_mm = 150 med kalla_falt.rokror_diameter_mm = 'anvisning'. (2) Stosens ytterdiameter används INTE för förifyllning (bara ledtext som i dag) — inga skrivningar för de 82 med bara ytterdiameter. Skrivning i produktionsdatabasen: exakt 48 rader, bara dessa två fält. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IZ, JA, JB, JC, exakt de och inga andra.

## IZ — baslinje och kontroll före
git switch main, git pull --ff-only, HEAD = origin/main. output/ko/206/KLAR ska finnas. Arbetskatalogen ren (ospårade skript från 203 ska vara hanterade av 205; finns de kvar: redovisa och fortsätt utan baslinje.py, gör inget annat med dem). Visa ur inbox/dop/rokror_204.csv exakt 48 rader med kalla 'anvisning (contura jsonl)' och föreslaget 150, alla varumärke Contura; annars STOPP. SELECT nuvarande specs.rokror_diameter_mm och kalla_falt för de 48 id:na (ska vara tomma; redan satt med annat värde: STOPP). Spara output/korningar/207/fore.json. Skriv BASLINJE.

## JA — skript med torrkörning
Finns inget befintligt verktyg för att skriva specs-fält ur en CSV: skriv scripts/skriv_rokror_207.py som läser CSV:n, filtrerar exakt raderna ovan, och utan --apply bara skriver ut vad som skulle ändras; med --apply kräver det --bekrafta 48 och att antalet stämmer, och uppdaterar specs/kalla_falt med samma mönster som scripts/hamta_saknad_vikt.py (jsonb-merge, inget annat fält rörs). Nytt test tests/test_skriv_rokror_207.py med patchad DB (ingen Neon). Kör torrkörningen: exakt 48.
Nyckelord: torrkörning.

## JB — skrivning och kontroll
- Kör kommandot under JB i prompten (ordagrant, en gång).
- SELECT efteråt: 48 rader har rokror_diameter_mm = 150 och kalla 'anvisning'; totalt antal produkter med rokror_diameter_mm = 48 (ingen annan ändrad); stos_ytterdiameter_mm orörd.
Nyckelord: rokror_diameter_mm.

## JC — avslut
- Hela sviten. Faller ett test på grund av den nya datan: ändra inte testet, redovisa.
- docs/ref/rokror_dop_tackning.md: rad 'Inläst i registret 2026-10-19 (session 207): 48 Contura, 150 mm; ytterdiametern används bara som ledtext (Max 2026-10-19)'. Commit med STATUS.md i SAMMA commit ('## ✅ Session 207 ...' överst, 'Senast uppdaterad: 2026-10-19 (session 207)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 207 --bas <HEAD från IZ> --inga-arkiv sist; rapporten även till output/korningar/207/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
