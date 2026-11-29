# Session 641 — Kartlaggning: eldstadens invandiga placering syns inte i fasadritningen (regression i produktion). Ingen kodandring, ingen commit.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BAZ, BBA, BBB, exakt de och inga andra.

## Bakgrund
Max 2026-11-26 09:10 (mobil, startklart.ai, produktion aadd9ec eller 639d om den hunnit): Taby LAHALL 12:9, eldstad med ny invandig skorsten, forhandsvisningen 'Samma ritning som hamnar i din PDF' visar F-01 (fasad mot oster) och F-02 (fasad mot soder + planskiss). Skorstenen syns ovanfor taket, men eldstadens invandiga placering (eldstad + rokkanal inne i byggnaden, streckad, se 562c/574) syns INTE. Skarmdump: /Users/max/StartKlart/output/spec/641_max_skarmdump.png (las den med Read).

## Regler
INGEN kod andras, INGET committas eller pushas, ingen merge, ingen gren. Arbetskatalogen /Users/max/StartKlart lamnas oforandrad (git status ska vara ren fore och efter). Aldre versioner laddas bara som git worktree under /tmp/sk641_<hash> (git worktree add --detach), tas bort sist (git worktree remove). Inga kommandon mot servern/VPS, inget mot produktionen, inga skrivningar mot Neon, inga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server). Lokal server bara pa port 8041. Hela sviten kors INTE. Bara output/kartlaggning_641/ far skrivas.

## BAZ — aterskapa och hitta forsta commit
1. Ta reda pa hur eldstadens invandiga placering ritades nar den fungerade: las output/korningar/562c/ och output/korningar/574/rapport.md samt e2e-bilder i output/e2e_prod_573/ eller output/e2e_prod_565j/ (Read pa PNG). Beskriv i en mening vad som ska synas.
2. Skapa samma fall som Max: Taby (0160), LAHALL 12:9, eldstad, ny invandig skorsten, rum Vardagsrum bottenvaning (payload: utga fran befintliga e2e-skript under output/e2e_prod_636/ eller tests/; inga pilotkoder i klartext). Generera fasadritningen (forhandsvisningens SVG och PDF) i worktrees for deploy-commits i ordning: aadd9ec, 0bec146, fb207d8, cbdd0c2, 1b9edf2, c9f9202, 7ed4ec6. For varje: syns eldstad/rokkanal invandigt ja/nej (bevis: element/strang i SVG + PNG-rendering, spara under output/kartlaggning_641/<hash>/).
3. Hitta forsta deploy-commit dar det saknas, sedan forsta commit inom intervallet (manuell bisect, git log --oneline A..B -- static/ startklart/).
Nyckelord: forsta.

## BBA — orsak och forslag
Orsak med fil:rad och commit. Forslag till rattning som diff i output/kartlaggning_641/forslag.diff (INTE tillampad), vilka tester som tacker omradet och om nagon testforvantning maste andras. Ange om felet ocksa finns i PDF:en (inte bara forhandsvisningen) och for vilka kommuner/fall.
Nyckelord: orsak.

## BBB — avslut
git status ren, worktrees borttagna, port 8041 fri. Rapport output/kartlaggning_641/rapport.md och output/korningar/641/rapport.md.
Nyckelord: SAMLAT.
