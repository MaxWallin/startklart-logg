# Session 529c — Deploy av data: yttermatt for 2 skorstenar i Neon (Max B-529-data 2026-11-14 08:20 Godkanns). Bara data, ingen kod.

529b (main ae20323) byggde scripts/yttermatt_529.py och korde --dry-run (output/korningar/529b/plan.md, fore.json, efter.json: exakt 2 rader, NVI 3000 id 5d2268ef-2d06-467a-b86d-269decc8b6a1 -> 0.224 rund, NVI 2000 T450 Combi id 539c9621-f2f1-4fa0-87b1-55e6e6ac654c -> 0.265 rund). --apply sparrades av hooken eftersom kommandot inte stod ordagrant i prompten. Rapportera under ADZ, AEA, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Ingen kod, inga tester andras. Mot Neon bara SELECT utom de ordagranna kommandona i prompten.

## ADZ — data
Krav: output/ko/529c/DEPLOY_GODKAND. git switch main, git pull --ff-only, HEAD = origin/main.
1. Kor dry-run-kommandot ur prompten; jamfor med output/korningar/529b/plan.md: exakt samma 2 id och varden. Avviker: STOPP.
2. Kor apply-kommandot ur prompten exakt en gang.
3. SELECT for de 2 id:na: specs.yttermatt_bredd_m = 0.224 resp. 0.265, yttermatt_form = 'rund', kalla_falt finns. SELECT count(*) av skorstensrader med yttermatt_bredd_m: exakt 2. Ovriga falt i de 2 raderna oforandrade mot fore.json.
4. Starta lokal server (KUNDFLODE=1) och hamta /api/produkter/skorsten (eller motsvarande endpoint enligt 529b-rapporten) lokalt: NVI 3000 har yttermatt_bredd_m 0.224. Stoppa servern.
Nyckelord: yttermatt_bredd_m.

## AEA — avslut
Inga commits utom om fore/efter-filer under output/ (de ar inte i git). Rapporten aven till output/korningar/529c/rapport.md. Skriv ordet granska.
Nyckelord: granska.
