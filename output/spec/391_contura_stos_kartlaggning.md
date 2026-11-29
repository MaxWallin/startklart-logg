# Session 391 — Kartlaggning (ingen skrivning till Neon): stosmatt for de 68 Contura utan rokrorsdiameter. Dagtid pa main. Ingen deploy.

Max 2026-11-04: 'fyll i sa mycket som mojligt' for Contura. Contura bekraftar (inbox/dop/contura_svar_2026-11-04.md): rokror innerdiameter 150 mm for alla modeller med 150 mm stos. Efter 386/388 har 124 av 192 verifierade Contura rokror 150 mm. Kvar (urval C i output/korningar/385/dryrun_output.txt): 68, varav 6 med annat stos (210 x2 och i5 x2 = 125 mm, i10/i20 = 200 mm) och 62 utan stosmatt i registret.

Las om den har filen efter varje kontextsammanfattning. Rapportera under JE, JF, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/rokror_contura_invandigt.md och docs/ref/rokror_dop_tackning.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/391_kartlaggning_resultat.md (+ hjalpskript och CSV under output/kartlaggning_391/). Mot Neon bara SELECT. Ingen natverkshamtning utanfor det som redan finns lokalt, UTOM Conturas egen webbplats for installationsanvisningar (bara lasning, ingen inloggning; nas den inte: redovisa). Inga mejl, ingen deploy, inget mot startklart.ai eller servern. Ingen testsvit. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## JE — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. SELECT de 68 (Contura, verifierad eldstad, rokror_diameter_mm saknas): id, modell, en_standard, dop_nummer, stos_ytterdiameter_mm, flaggor, dokument-url/fil. For VARJE modell: leta stosmattet (anslutningsstos, rokgasutlopp, 'Ø', 'mm') i lokala kallor (inbox/dop/contura*, inbox/dop/contura/, inbox/dop/contura_iav_281/, jsonl-filerna, produktens dokument i registret) och vid behov Conturas installationsanvisning. Ange per modell: stos (mm), utvandigt/invandigt, kalla (fil + sida/rad eller URL), citat (hogst 15 ord). Gruppera: G1 stos 150 utvandigt (far 150 enligt Contura-svaret), G2 annat matt (lista), G3 ingen uppgift hittad, G4 modell som inte ar en eldstad med rokror (t.ex. kassett/insats med annan anslutning) — motivera. Skriv CSV output/kartlaggning_391/contura_68.csv och sammanfattning med antal per grupp i output/spec/391_kartlaggning_resultat.md, plus forslag pa skript (som scripts/skriv_rokror_388.py) for G1 med kalla 'Contura 2026-11-04 (stos enligt anvisning)'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## JF — avslut
STATUS.md: '## Session 391 (2026-11-04) — Kartläggning: stosmått för 68 Contura' overst, 'Senast uppdaterad: 2026-11-04 (session 391)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 391 --bas <HEAD fran JE, alla 40 tecken> sist; rapporten aven till output/korningar/391/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
