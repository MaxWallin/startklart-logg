# Session 346 — Kartlaggning (ingen andring): ett falt 'Nummer' (t.ex. '3:68' eller '9') i stallet for Block + Enhet i steg 1. Dagtid pa main. Ingen deploy, ingen kodandring.

Max 2026-10-31: kunden ska inte behova veta vad som ar block och enhet. 'Norrtälje Rävsnäs 68:3' skrivet fran vanster till hoger hamnar som Enhet 68 / Block 3 (faltordningen fran 341). Beslut: Trakt + ETT falt 'Nummer' som skrivs som beteckningen. Plan for byggsessionen (347): de befintliga inputs eld-block/eld-enhet (och rv-, kb-, sol-) blir type=hidden och fylls av JS som tolkar det nya faltet ('a:b' -> block a, enhet b; 'a' -> block tom, enhet a; mellanslag tillats i stallet for kolon); serverns API, fd.append och 339-fallbacken oforandrade. Denna session kartlagger bara vad som berors, sa att 347 kan fa en exakt lista over tillatna testandringar.

Las om den har filen efter varje kontextsammanfattning. Rapportera under DE, DF, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md och output/spec/346_kartlaggning_resultat.md. Hela sviten kors inte, inga tester behover koras. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## DE — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. grep -rnE '(eld|rv|kb|sol)-(block|enhet)' static/ tests/ scripts/ startklart/ (visa alla traffar med fil:rad). For varje testfil: ange om den (a) fyller faltet via Playwright fill/type/press (bryts nar inputen blir hidden), (b) laser/kontrollerar synlighet eller ordning (bryts), (c) bara skickar block/enhet till API:t direkt (bryts inte). Samma for scripts/ (e2e_prod.py, kor.py m.fl.: vilka rader maste fylla det nya faltet i stallet). Lista i static/js var block/enhet lases (vilka funktioner) och om nagon validering/felmeddelande namner Block eller Enhet (texten ordagrant). Lista texter i guiden/kundguiden/resultatsidan som namner 'block' eller 'enhet' (inte andra). Skriv resultatet som tabell till output/spec/346_kartlaggning_resultat.md: fil | rad | typ a/b/c | vad som maste andras. Sist: exakt rad 'Tillatna testandringar: <filer med typ a eller b, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## DF — avslut
STATUS.md: '## Session 346 (2026-10-31) — Kartläggning: ett nummerfält i steg 1' overst, 'Senast uppdaterad: 2026-10-31 (session 346)', under 20000 byte (rotera aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'docs(session346): kartlaggning nummerfalt' + push main. spegla_docs.py. granska.py --session 346 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/346/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
