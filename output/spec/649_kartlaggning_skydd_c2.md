# Session 649 — Kartlaggning Skydd C2: vilka regler och vilken logik som fortfarande ligger i webblasaren, och plan for att flytta dem till servern (Max 2026-11-26 21:00: hogsta prio). Las-bara, ingen kodandring, ingen commit.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBQ, BBR, BBS, exakt de och inga andra.

## Bakgrund
Skydd A+B (633e) och C1 (639d: rivningens klassning via POST /api/rivning/klassificera, facit 84 kombinationer, output/korningar/638/ och 638b/) ar i produktion. Kvar: regellogik i static/js/ (framfor allt eldstad.js) som en testare kan kopiera.

## BBQ — inventering
1. For varje fil i static/js/: storlek (bytes, rader). Lista funktioner/block som innehaller REGELLOGIK (beslut om krav, hojder, avstand, klassning, vilka handlingar/texter som kravs, BFS/NVI/PBL-hanvisningar, kommunberoende val) - fil:rad, funktionsnamn, vad den avgor, vilka indata, om servern redan raknar samma sak (sok i startklart/ efter motsvarighet).
2. Skilj pa (a) regler som ocksa finns pa servern (dubblering - klienten kan bara visa serverns svar), (b) regler bara i klienten, (c) ritning/forhandsvisning (geometri, ej regel), (d) UI.
3. Sok efter kundsynliga konstanter som avslojar kunskap (tabeller, gransvarden, produktdata, kommunlistor) i JS och i svar fran /api/* som klienten far (lista route + nycklar).
Nyckelord: regellogik.

## BBR — plan
1. Foreslagen uppdelning i sessioner (C2a, C2b, ...) med samma metod som 638: facit ur oforandrad klientlogik (alla kombinationer eller representativ matris), servermodul + route, klienten anropar servern, facit-test. Per session: filer, uppskattad storlek, risk, vad kunden ser (ska vara inget), om ny route kraver pilotkod (som 631).
2. Minifiering: hur static/ serveras i dag (Dockerfile, FastAPI StaticFiles), alternativ (t.ex. esbuild/terser i Docker-bygget vs. forminifierade filer i repot), paverkan pa tester (Playwright, cacheversion), vad som kraver Max godkannande (Dockerfile/byggsteg).
3. Larm vid onormal anvandning ([spar]-loggen): enklaste sattet (t.ex. daglig sammanstallning i deploy-/nattsession eller endpoint for StartKlart OS), utan att skriva ut IP/pilotkod i klartext.
4. Rangordna efter skydd per insats.
Nyckelord: plan.

## BBS — avslut
git status ren (inget andrat). Rapport output/kartlaggning_649/rapport.md och output/korningar/649/rapport.md.
Nyckelord: SAMLAT.
