# Session 521 — Kartlaggning: konstruktionshandling i kundflodet (KUNDFLODE=1). Max 2026-11-13: ta bort kravet pa uppladdad konstruktionshandling efter eldstadsvalet; gul paminnelse i sista steget for varje eldstad utan vikt ('Om eldstaden vager mer an 400 kg maste du bifoga en konstruktionshandling till din ansokan till kommunen.'). Bara lasning. Inget andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ACW, ACX, exakt de och inga andra. Resultat i output/kartlaggning_521/resultat.md.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Mot Neon bara SELECT. Ingen fil i startklart/, static/, data/, tests/, scripts/ andras. Montorsflodet (KUNDFLODE=0) ska vara oforandrat i kommande bygge — kartlagg bada lagen.

## ACW — nulage
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Kartlagg med fil:rad:
(1) static/index.html #eld-konstruktionshandling-sec och static/js/eldstad.js eldUpdateKonstruktionshandling: nar visas den, ar den obligatorisk (req, valideringen som blockerar Nasta/Handlingar — hitta exakt var), skillnad KUNDFLODE=1/0.
(2) Servern: startklart/routes/eldstad.py och resolvern — var bestams documents 'konstruktionshandling' (vikt > troskel, utanpaliggande, EN 15250 utan vikt)? Var kommer troskeln 400 ifran (data/regler, config; citera)? Blockerar /api/generate/eldstad eller pilotklart om konstruktionshandling saknas? Vad star i kundguiden/resultatsidan/zip om den saknas?
(3) Sista steget: #eld-banner-konstruktion och _eldRenderObservera (gul ruta, eldstad.js ca rad 3180) — vilka villkor och texter finns, kommer texterna fran regelfil eller kod (frusen lista/regelgaranti-test)?
(4) Hur vet klienten att vikt saknas (registrerad eldstad utan vikt_kg, manuell utan vikt)?
Nyckelord: konstruktionshandling.

## ACX — tester och forslag
grep -rln 'konstruktionshandling' tests/: lista varje test som laser (a) uppladdningsfaltet i kundflodet, (b) bannerns texter, (c) servervalidering. Forslag till bygget 522: exakta andringar (fil:rad), ny text med unicode-escapes, villkor 'vikt saknas' (alla eldstader, inte bara EN 15250), att paminnelsen visas i KUNDFLODE=1 och montorsflodet ar oforandrat, vilka befintliga tester som maste fa ny forvantan (exakta filer och testnamn), nya tester, och om texten ror regelgarantin (regelexpert). Ingen andring gors.
Nyckelord: 522.
Avslut: inga commits i repot. granska.py --session 521 --bas <HEAD fran ACW> sist; rapporten aven till output/korningar/521/rapport.md. Skriv ordet granska.
