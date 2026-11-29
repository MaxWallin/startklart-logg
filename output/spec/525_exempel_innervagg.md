# Session 525 — Exempel-planritning med innerväggar (Lahall 12:9) till kommunmejlet. Bara lokalt, inget mot produktionen. Ingen kodandring, inga commits utom output/.

Bakgrund: 523 tog fram output/exempel_523/Planritning_exempel_Lahall_12_9.pdf (eldstad vid västra ytterväggen, 0,7 m till väggarna, 'Ingen innervägg inom 1 m'). Max vill ha ett andra exempel dar innerväggar inom 1 m fran eldstaden (det markerade omradet) ar ritade och deras avstand anges.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ADI, ADJ, exakt de och inga andra. Resultat i output/exempel_525/.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inget i startklart/, static/, data/, tests/, scripts/ andras. Mot Neon bara SELECT. Inga mejl, ingen ssh, inget mot startklart.ai. Egna hjalpskript under output/exempel_525/ (utga fran output/exempel_523/kor_lokalt.py och pw_523.py).

## ADI — exempel med innerväggar
Krav output/ko/524/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Lokal server KUNDFLODE=1. Samma Lahall-fall och eldstadsplacering som 523 (0,7 m till ytterväggarna). Lagg till tva innerväggar enligt kundflodets innerväggsfalt (las routes/eldstad.py och eldstad.js for falten, som i 523): en innervägg 0,8 m fran eldstaden parallellt med en ytterväggs riktning och en vinkelrat mot den 1,5-2 m bort (ska INTE markeras som inom 1 m). Generera via /api/generate/eldstad. Spara 2_Planritning.pdf som output/exempel_525/Planritning_exempel_innervagg_Lahall_12_9.pdf, rendera 150 dpi PNG, oppna med Read och beskriv: innerväggen inom 1 m ritad, avstandet 0,8 m utsatt, det markerade omradet synligt, brandavstandscirkeln korsar ingen vägg, texten om innervägg ar ratt, titel/skala/fastighetsbeteckning med a. Uppfylls inte: justera (hogst 4 forsok), annars AVVIKELSE med bild.
Nyckelord: Planritning_exempel_innervagg_Lahall_12_9.

## ADJ — avslut
Stoppa servern. sha256 av PDF:en i rapporten. granska.py --session 525 --bas <HEAD fran ADI> sist; rapporten aven till output/korningar/525/rapport.md. Skriv ordet granska.
Nyckelord: granska.
