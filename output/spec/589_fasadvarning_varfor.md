# 589 — Fasadvarningen visar varfor (NVI 3000-fall, lutning, avstand till nock). Max ser. Ingen deploy.

Dagsession 2026-11-22. Max 2026-11-22 06:5x: prio 1 i dag (backlog prio 2 'Fasadvarningen visar varfor', Max 2026-11-20 punkt 1). Gren main. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon. data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. Kommunernas krav och NVI-berakningen (krav(), skorsten_hojd()) andras inte - bara forklaringen.

Bakgrund: anvandaren ser en varning av typen 'skorstenen ska vara minst 1,5 m over taktackningen' utan att se varfor. NVI 3000 i startklart/rules/nvi3000.py: fall 1 = avstand till nock < nock_grans_m (max(tb+min_tb, nock+min_over_nock)); fall 2 = lutning > lutning_grans_grader (tb + horisontellt_m * tan(lutning)); fall 3 = annars (tb + min_over_taktackning_m).

## AQK — Kartlagg
1. git status ren, git pull --ff-only (HEAD 7034fee eller senare).
2. grep -rn 'taktäckning\|taktackning' static/ startklart/ --include=*.js --include=*.py --include=*.html | grep -v test. Redovisa ALLA stallen dar en varning/hjalptext om skorstenshojd visas for anvandaren (webb och ritningar), vilka falt den far fran API:t och vilken endpoint.
3. Las tests/ for Tabytestet (grep -rln 'Täby\|0160' tests/ | xargs grep -ln 'lutning'): redovisa vilken taklutning och takform Tabyfallet anvander och vilket NVI-fall det ger (Max bad kontrollera detta).

## AQL — Motivering i backend
1. Lagg till funktionen motivering(k, lutning_grader, avst_nock_m) i nvi3000.py som returnerar en svensk mening ur krav()-resultatet och parametrarna, utan att andra krav(). Former (siffror med decimalkomma, en decimal for m, heltal for grader):
   - fall 1: 'Skorstenen star X,X m fran nocken (narmare an G m), darfor maste mynningen na minst N m over nocken och M m over taktackningen (NVI 3000 fall 1).'
   - fall 2: 'Taket lutar L grader (mer an G grader), darfor maste mynningen na minst M m over taktackningen (H m horisontellt x tan L) (NVI 3000 fall 2).'
   - fall 3: 'Taket lutar L grader och skorstenen star X,X m fran nocken, darfor galler minsta hojden M m over taktackningen (NVI 3000 fall 3).' (platt tak: utan nockdelen)
   Siffrorna G, H, N, M ur _parametrar() och k. Texten 'NVI 3000' ur kortnamn().
2. Skicka motiveringen med i samma API-svar som varningen redan anvander (nytt falt 'motivering', inga andra falt andras).

## AQM — Visa i webben
1. Visa motiveringen direkt under den befintliga varningen, samma stil som ovrig hjalptext, ingen ny ruta. Varningstexten i sig andras inte.
2. Hoj ?v= i static/index.html (alla rader, ny version 20261122a). Varje andring i static/js|css kraver detta.
3. Nya testfilen tests/test_fasadvarning_varfor_589.py: (a) motivering() for fall 1, 2, 3 och platt tak med fasta indata - exakt text; (b) API-svaret har 'motivering'; (c) Playwright 375x812: motiveringen syns under varningen, document.documentElement.scrollWidth <= 375, skarmbild output/korningar/589/varfor_375.png; (d) samma i 1280x900, skarmbild varfor_1280.png. Fall 2 med lutning 38 grader i (c)/(d).
4. Kor alla testfiler som innehaller 'nvi3000', 'min_over_taktackning', 'eldWizStep', '#eld-btn-gen', '#eldp4f' eller 'cacheversion' (grep -rl i tests/) plus den nya filen. Allt ska vara gront. Hela sviten kors inte.

## AQN — Avslut
Commit 'Fasadvarningen visar varfor (589)' + push main. granska.py --session 589 --bas 7034fee. Rapport output/korningar/589/rapport.md: AQK-AQM, Tabyfallets lutning/fall, skarmbildernas sokvagar, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
