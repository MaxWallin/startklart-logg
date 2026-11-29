# 591 — Entreprenor: bara foretagsnamnet. Org.nr, kontaktperson, telefon och e-post bort fran formularet och handlingarna. Max ser. Ingen deploy.

Dagsession 2026-11-22. Max (skarmbild 589, eldstadsformularet, sektionen ENTREPRENOR): 'Nu ligger gamla kontaktuppgifter till firman. Ta bort. Bara namnet racker.' Gren main. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon. data/regler (inkl. _sparrar), docs/regler, data/byggr rors inte. Startar nar 590 ar KLAR.

## AQS — Kartlagg
1. git status ren, git pull --ff-only. Hitta sektionen ENTREPRENOR i static/index.html och alla id/namn for foretagsnamn, org.nr, kontaktperson, telefon, e-post och knappen 'Rensa uppgifter'.
2. grep -rn pa dessa id/faltnamn i static/ startklart/ tests/ scripts/. Redovisa: var falten sparas (localStorage/sessionStorage, nyckel), vilka API-falt de skickas som, var de anvands i genererade handlingar (PDF, ritningarnas namnruta, kontrollplan, mejl, zip) och vilka tester som pastar dem. Redovisa ocksa om kundflodet (KUNDFLODE=1) eller nagon kommuns krav (data/byggr) kraver nagot av falten - kravs det: STOPP for det faltet och redovisa.

## AQT — Ta bort
1. Formularet: bara 'Foretagsnamn' kvar (obligatoriskt som i dag). Ovriga fyra falt bort fran HTML och JS-validering. 'Rensa uppgifter' rensar foretagsnamnet.
2. Sparade gamla varden: vid sidladdning tas org.nr/kontaktperson/telefon/e-post bort ur webblasarlagringen (samma nyckel som i dag); foretagsnamnet behalls.
3. Backend: falten blir valfria i API:t (gamla klienter ska inte fa 422) men skrivs aldrig ut. Alla genererade handlingar, ritningar och mejl visar bara foretagsnamnet dar firmans uppgifter stod. Ingen tom rad eller etikett ('Telefon:') kvar.
4. Hoj ?v= i static/index.html (ny version 20261122b).

## AQU — Tester och bilder
1. Andra befintliga tester som pastar de borttagna falten sa att de pastar att falten INTE finns/skrivs ut. Lista varje andrad testfil i rapporten med skal. Inga andra testandringar.
2. Ny tests/test_entreprenor_bara_namn_591.py: (a) formularet har bara foretagsnamn i sektionen; (b) gamla sparade varden rensas vid laddning, namnet kvar; (c) API med gamla falt ger 200 och falten finns inte i nagon genererad fil (sok i zip-innehallet/PDF-text); (d) Playwright 375x812: sektionen, scrollWidth <= 375, skarmbild output/korningar/591/entreprenor_375.png.
3. Kor alla testfiler som innehaller nagot av de borttagna id/faltnamnen, 'eldWizStep', '#eld-btn-gen', '#eldp4f' eller 'cacheversion' plus den nya. Playwright-tester som kraver KUNDFLODE=1 kors mot en sadan server, ovriga mot KUNDFLODE=0. Starta en egen server bara om ingen lyssnar, och stang den du startade innan sessionen slutar. Allt gront. Hela sviten kors inte.

## AQV — Avslut
Commit 'Entreprenor: bara foretagsnamn (591)' + push main. granska.py --session 591 --bas <HEAD fore>. Rapport output/korningar/591/rapport.md: AQS-AQU, andrade testfiler med skal, bildens sokvag, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, lsof -ti:8000 -sTCP:LISTEN, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
