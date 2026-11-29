# Session 529d — Deploy av data: yttermatt for 2 skorstenar i Neon, efter liten skriptrattning. Max B-529-data 2026-11-14 08:20 Godkanns. 529c STOPP: scripts/yttermatt_529.py ar hardkodat till output/ko/529b/DEPLOY_GODKAND (rad 21, 232-233), och kon dopper om DEPLOY_GODKAND till DEPLOY_GODKAND.anvand nar sessionen startar.

Rapportera under AED, AEE, AEF, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Bara scripts/yttermatt_529.py och ny tests/test_yttermatt_529_skript.py andras. Mot Neon bara SELECT utom de ordagranna kommandona i prompten.

## AED — skriptrattning
Krav output/ko/530/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main.
scripts/yttermatt_529.py: nytt argument --session (default '529b'); KO_DIR och utmappen byggs av det. --apply godtar output/ko/<session>/DEPLOY_GODKAND ELLER DEPLOY_GODKAND.anvand. Inget annat andras (samma 2 id, samma varden, samma --aterstall). Ny test: --apply utan godkannandefil ger fel; med .anvand godtas; --session styr mappen (mocka DB, ingen Neon-skrivning i testet). Kor testet. Commit + push main.
Nyckelord: --session.

## AEE — data
1. Kor dry-run-kommandot ur prompten; jamfor med output/korningar/529b/plan.md: exakt samma 2 id och varden. Avviker: STOPP.
2. Kor apply-kommandot ur prompten exakt en gang.
3. SELECT for de 2 id:na: specs.yttermatt_bredd_m = 0.224 resp. 0.265, yttermatt_form = 'rund', kalla_falt finns. SELECT count(*) av skorstensrader med yttermatt_bredd_m: exakt 2. Ovriga falt i de 2 raderna oforandrade mot output/korningar/529b/fore.json.
4. Starta lokal server (KUNDFLODE=1), hamta skorstenslistan lokalt (endpoint enligt routes/produkter.py): NVI 3000 har yttermatt_bredd_m 0.224. Stoppa servern.
Nyckelord: yttermatt_bredd_m.

## AEF — avslut
Rapporten aven till output/korningar/529d/rapport.md. Skriv ordet granska.
Nyckelord: granska.
