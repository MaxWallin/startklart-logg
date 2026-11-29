# Session 530 — Exempelbilaga till kommunmejlet: planritning Lahall 12:9 med innervagg (exakt matt) + kontroll av riktningen 'framfor'. Bara lokalt, ingen kod andras (utom om riktningsfel: bara rapport). Max 2026-11-14 10:05: utkasten vantar pa denna bilaga.

Underlag: output/korningar/528b/rapport.md, output/e2e_528b/bilder.py och planritning_lahall_12_9_framfor_0_80.png. Las om den har filen efter varje kontextsammanfattning. Rapportera under AEB, AEC, exakt de och inga andra.

Problem i 528b-bilden (granskad av Claude): eldstaden star ca 0,9 m fran vastra ytterväggen, rotation 0, innervagg 'framfor' 0,80 m -> innervaggen hamnar ca 0,1 m innanfor ytterväggen, mellan eldstaden och ytterväggen, och eldstadens framsida pekar mot ytterväggen. Det ser orimligt ut i ett myndighetsexempel. Yttervaggspilen vasterut ('0,8 m' i 523/525) saknas nu.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Ingen kod, inga tester, ingen data andras; bara filer under output/. Mot Neon bara SELECT. Ingen deploy, inga mejl.

## AEB — riktning och exempel
git switch main, git pull --ff-only (HEAD 661d711 eller senare).
1. Kartlagg kort: vad betyder 'framfor/bakom/vanster/hoger' i steg 3 och i planritningen (relativt eldstadens rotation och lucksida)? Vilken riktning ar framsidan vid rotation 0, 90, 180, 270? Stammer canvas-forhandsvisningen och PDF:en? Redovisa med funktion och rad. Ar det fel: STOPP for andring, beskriv felet och foreslag.
2. Generera via samma vag som exempel_523/525 (riktigt flode eller samma generator som e2e_528b/bilder.py) for Taby LAHALL 12:9: eldstad vid vastra ytterväggen 0,7 m fran ytterväggen, framsidan in mot rummet (oster), innervagg till hoger (norr) om eldstaden pa 0,60 m. Krav pa bilden: innervaggen ritad inne i rummet, en pil '0,60 m' till innervaggen, yttervaggspil till vastra ytterväggen med sitt matt, brandavstandscirkeln korsar ingen vagg, ingen text overlappar. Filnamn: output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.pdf + PNG. sha256 i rapporten.
3. Oppna PNG:en och beskriv: varje vagg, varje pil med etikett, cirkeln, texten under ritningen.
Nyckelord: exempel_530.

## AEC — avslut
Inga commits. Rapporten aven till output/korningar/530/rapport.md. Skriv ordet granska.
Nyckelord: granska.
