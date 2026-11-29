# 634 - Steg 3 backlogstadning: klassning med bevis (LAS-BARA)

Bakgrund: plan v2 steg 3 (output/spec/plan_skydd_moln_arbetssatt.md). Max 2026-11-25: StartKlart OS v2 (live-sida) byggs i dag efter kopieringsskyddet; den ska visa en stadad backlog som Max godkanner. output/natt/backlog.md har ~290 'oppna' rader, manga egentligen klara (KLAR/deploy-markering inne i raden). Ingen andring i backlog.md, kod eller git - bara filer under output/backlog_634/.

## AYC - klassning
For VARJE rad under '## Oppna' och '## Dagtid' i output/natt/backlog.md (radnummer i filen = id):
- klass: KLAR (gjort; bevis kravs), ERSATT (overtagen av annan rad/beslut; ange vilken), AKTIV (ska goras), IDE (Max ide/utredning utan beslut), VANTAR_MAX (kraver Max: beslut, klick, BankID, mejl han skickar), UTANFOR_SCOPE (t.ex. attefall).
- bevis for KLAR/ERSATT: commit-hash i git log main, session med KLAR i output/ko/<NNN>/ och rad i output/korningar/<NNN>/rapport.md, eller produktion enligt STATUS.md. Utan bevis: inte KLAR.
- byggsten (en): Formular, Ritmotor, Kommunprofiler, Plan290/skordare, Produktregister, Kundflode/mejl, Skydd, Server/drift, Ko/verktyg/tester, Affar/juridik.
- titel: klarsprak for Max, hogst 80 tecken, utan sessionsnummer.
- prio 1-3 (behall radens prio; hogst 15 AKTIV far prio 1 - valj efter Max mal: manga kommuner, skydd, overblick).
- dubbletter: samma sak i flera rader -> en AKTIV, ovriga ERSATT med hanvisning.

## AYD - utdata
1. output/backlog_634/klassning.json: lista av {id, klass, byggsten, prio, titel, bevis, ersatt_av, vantar_max_vad}. Giltig JSON (python3 -m json.tool).
2. output/backlog_634/aktiv.md: AKTIV + VANTAR_MAX grupperat per byggsten, sorterat pa prio, hogst 60 AKTIV-rader (fler: flytta lagst prio till IDE och redovisa).
3. Stickprov: 10 slumpade KLAR - kontrollera beviset en gang till (git show --stat <hash> eller rapportrad) och redovisa.
4. Siffror: antal per klass och per byggsten.

## AYE - avslut
Inga andringar utanfor output/backlog_634/ och output/korningar/634/. HELA SVITEN KORS INTE. Rapport enligt CLAUDE.md till output/korningar/634/rapport.md. Sist: HEAD main, git status, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
