# Session 725 - Natt: rattning av 722 (pass2_godkand). Gren natt/2026-12-01. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJX och BJY, exakt dem och inga andra.

## Bakgrund
722 (f8172fb pa natt/2026-12-01) avvisade 0562 (ratt) men ocksa 0885 Borgholm (title 'Eldstader', url /eldstader/) och 2560 Alvsbyn (url .../bygganmalan/eldstad/, title 'Eldstad'; main domineras av script) som ar riktiga eldstadssidor, och godkande 2023 Malung-Salen (hubbsida 'Bygg och plan'). Samma filgranser som 722: bara scripts/skordare_290/ (ej sok.py, hamta.py, kor.py, hjalp.py), tests/test_skordare_621.py (bara nya tester), output/kartlaggning_706/ och cachen output/kartlaggning_621/cache/. De fyra tester som 722 lade till andras inte; faller nagon: AVVIKELSE, redovisa.

## BJX - nytt villkor
1. git status (smutsigt utanfor output/ och logs/server.pid: STOPP), git fetch, git checkout natt/2026-12-01, git pull --ff-only. HEAD ska vara f8172fb (annat: STOPP). Skriv raden 'gren natt/2026-12-01'.
2. _pass2_lib.py, pass2_godkand(html, url):
   a. ren = html med alla <script>...</script>, <style>...</style> och <noscript>...</noscript> borttagna (re.I | re.S). Allt nedan anvander ren.
   b. RADDNING_MON som i 722 mot url och title: traff = falskt.
   c. ar_eldstadsspecifik(ren) kravs.
   d. STARK_MON = eldstad|kamin|skorsten|r\u00f6kkanal|rokkanal|braskamin|kakelugn|vedeldning (re.I). stark = traff i title, h1 eller url-sokvagen (urlsplit(url).path).
   e. Sant om stark, annars sant bara om innehall_ar_eldstad_anmalan(ren) OCH sok.eldstadssektion(ren) inte ar None.
3. Nya tester (utan natverk): script-tung sida med title 'Eldstad' och url /eldstad/ -> sant; hubbsida med title 'Bygg och plan', text 'anmalan om eldstad' men ingen eldstadssektion -> falskt; sida med title 'Eldstader' utan anmalansord -> sant.
Nyckelord: STARK_MON.

## BJY - omprovning och avslut
1. omprova_pass2.py: prova bade andra/*.json och andra/.avvisad/*.json. Godkand fran .avvisad: flytta tillbaka till andra/<kod>.json och ta bort .gjort/<kod>. Avvisad fran andra/: som i 722. Skriv per kod: kod, url, title, godkand ja/nej, stark ja/nej.
2. Kor omprova_pass2.py, samla_706.py, rapport_290.py --dir output/kartlaggning_706/samlat, kalibrera.py --dir output/kartlaggning_706/samlat.
3. Mal: (a) 0562 och 2023 avvisade, (b) 0885, 1277, 1287, 2560 godkanda, (c) kalibreringen inte lagre an 27/40 och ingen pilot lagre, (d) eldstadsspecifik och niva 1-kandidat redovisade fore (156/121) och efter. Status OK bara om alla fyra nas; annars AVVIKELSE med siffror, ingen ytterligare regelandring.
4. pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
5. Commit 'Skordare 725: pass2_godkand med stark signal och script bort' (bara scripts/skordare_290/ och tests/test_skordare_621.py), push till natt/2026-12-01. Rapport till output/korningar/725/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-12-01, origin/natt/2026-12-01, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
Nyckelord: SAMLAT.
