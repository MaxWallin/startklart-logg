# Session 722 - Natt: skordarens andra pass - skarpare vinnarvillkor (forslag 709). Gren natt/2026-12-01. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJT och BJU, exakt dem och inga andra.

## Bakgrund
709 (main via 710) gav 6 vinnare i output/kartlaggning_706/andra/: 0562, 0885, 1277, 1287, 2023, 2560. Stickprov: 0562 Finspang (raddningstjanstens eldningssida) och 2023 Malung-Salen (generisk 'Bygg och plan') troligen falska. andra_pass.py godkanner med bara ar_eldstadsspecifik (h1/tidig text/sektion). sok.innehall_ar_eldstad_anmalan (eldstadsord + anmalansord inom 600 tecken) ar strangare och anvands redan i forsta passet. Bara scripts/skordare_290/, tests/test_skordare_621.py (bara nya tester) och output/kartlaggning_706/ samt cachen output/kartlaggning_621/cache/ (via hamta.py) far andras. config/ och output/kartlaggning_685/ lases bara. sok.py, hamta.py och kor.py andras inte.

## BJT - skarpare villkor
1. git status (smutsigt utanfor output/: STOPP), git fetch, git checkout natt/2026-12-01, git pull --ff-only. Grenen saknas: STOPP. Skriv raden 'gren natt/2026-12-01'.
2. _pass2_lib.py: ny funktion pass2_godkand(html, url) = ar_eldstadsspecifik(html) OCH innehall_ar_eldstad_anmalan(html) OCH varken url eller sidans title matchar RADDNING_MON = raddningstj|r\u00e4ddningstj|brandskydd|/brand (re.I).
3. andra_pass.py: alla fyra stallen dar en vinnare godkanns (lage A kandidater, lage B navsida och kandidater) anvander pass2_godkand i stallet for ar_eldstadsspecifik. Ovrigt oforandrat (navsidor, rangordning, tak 15, markor).
4. Nya tester utan natverk: pass2_godkand sant for eldstadssida med anmalan i narheten; falskt for eldningssida utan anmalansord, for sida med /raddningstjanst/ i url och for generisk byggsida utan eldstadsord nara anmalan.
Nyckelord: pass2_godkand.

## BJU - omprovning, samling, kalibrering och avslut
1. Nytt skript scripts/skordare_290/omprova_pass2.py: for varje <kod>.json i output/kartlaggning_706/andra/: hamta radens url (eldstad_url i raden) via hamta.py (cache forst, annars las-bar GET med hamta.py-reglerna), kor pass2_godkand. Falskt: flytta json till andra/.avvisad/<kod>.json och skriv markor .gjort/<kod>. Skriv per kod: kod, url, title, godkand ja/nej, och forsta 200 tecken av huvudinnehallet.
2. Kor omprova_pass2.py, sedan samla_706.py, rapport_290.py --dir output/kartlaggning_706/samlat och kalibrera.py --dir output/kartlaggning_706/samlat. Kontrollera att samlat/ for avvisade koder ar 685-raden igen (samla skriver over; annars AVVIKELSE).
3. Mal: (a) 0562 och 2023 avvisade, (b) 0885, 1277, 1287, 2560 kvar, (c) kalibreringen inte lagre an 27/40 och ingen pilot lagre, (d) eldstadsspecifik och niva 1-kandidat fore/efter (fore 159/122). Status OK bara om alla fyra nas; annars AVVIKELSE med siffror och de 200 tecknen, ingen ytterligare regelandring.
4. pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
5. Commit 'Skordare 722: skarpare vinnarvillkor i andra passet' (bara scripts/skordare_290/ och tests/test_skordare_621.py), push till natt/2026-12-01. Rapport till output/korningar/722/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-12-01, origin/natt/2026-12-01, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
Nyckelord: SAMLAT.
