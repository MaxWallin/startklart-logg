# Session 221 — Rökrörsdiameter för 24 Jøtul in i registret (Neon) ur rokror_217.csv. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 09:40: de förslag som 217 bekräftar läses in direkt om kontrollen är grön. Claudes granskning av 217 (d9752b3): grön — 24 FORSLAG, 0 OSAKER, 40 SAKNAS; varje FORSLAG har källrad med mm-värde och varianten funnen i dokumentets titel eller typlista. De 24: F 162 (2), F 163 (2), F 163 C, F 230, F 232, F 233, F 370 Advance, F 371 Advance, F 371 Advance HT, F 373 Advance, F373 Advance, F 377 Advance, F 377 Advance HT, F377 Advance, F 378 Advance, F 378 Advance HT, F 400 ECO (2), F 400 ECO SE (2) à 150 mm och F 602 ECO (2) à 125 mm. Skrivning: specs.rokror_diameter_mm = värdet och kalla_falt.rokror_diameter_mm = 'anvisning', exakt 24 rader, inga andra fält. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KV, KW, KX, KY, exakt de och inga andra.

## KV — baslinje och kontroll före
git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/217/KLAR ska finnas. Ospårade filer: redovisa och fortsätt. Visa ur inbox/dop/rokror_217.csv exakt 24 rader med status FORSLAG, alla Jøtul, 22 med 150 och 2 (F 602 ECO) med 125, alla med kalla_rad som innehåller värdet och 'mm'; annars STOPP. SELECT nuvarande specs.rokror_diameter_mm, kalla_falt och stos_ytterdiameter_mm för de 24 id:na (rokror_diameter_mm ska vara tomt; satt med ett värde: STOPP). SELECT totalt antal produkter med rokror_diameter_mm (före, väntat 70). Spara output/korningar/221/fore.json. Skriv BASLINJE.

## KW — skript med torrkörning
Skriv scripts/skriv_rokror_221.py med samma mönster som scripts/skriv_rokror_214.py (jsonb-merge, inget annat fält rörs), som läser rokror_217.csv och filtrerar exakt FORSLAG-raderna; utan skrivflagga bara utskrift; med skrivflagga kräver det --bekrafta 24 och att antalet stämmer. Nytt test tests/test_skriv_rokror_221.py med patchad DB (ingen Neon), inkl. att 125 skrivs som 125. Kör torrkörningen: exakt 24.
Nyckelord: torrkörning.

## KX — skrivning och kontroll
- Kör kommandot under KX i prompten (ordagrant, en gång).
- SELECT efteråt: de 24 raderna har rätt värde (22 × 150, 2 × 125) och kalla 'anvisning'; totalt med rokror_diameter_mm = före + 24; stos_ytterdiameter_mm orörd; per varumärke: Contura 48, Jøtul 32.
Nyckelord: rokror_diameter_mm.

## KY — avslut
- Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Faller ett test på grund av den nya datan: ändra inte testet, redovisa.
- docs/ref/rokror_dop_tackning.md: rad 'Inläst i registret 2026-10-20 (session 221): 24 Jøtul ur rokror_217.csv (22 × 150 mm, F 602 ECO 125 mm)'. Commit med STATUS.md i SAMMA commit ('## ✅ Session 221 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 221)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 221 --bas <HEAD från KV> --inga-arkiv sist; rapporten även till output/korningar/221/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
