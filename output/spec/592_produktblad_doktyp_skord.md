# 592 — Lidingo produktinformation steg 1: doktyp 'produktblad' (migrationsfil) + skordare for produktblad/monteringsanvisningar till lokal manifest. Inget skrivs till databasen. Ingen deploy.

Dagsession 2026-11-22. Max 2026-11-22: ny doktyp produktblad i registret + skordning av produktblad/monteringsanvisningar (eldstad + skorsten) fran tillverkare Godkanns. Underlag: output/korningar/586/rapport.md ## Forslag. Gren main. Ingen deploy, inga mejl, inget mot produktionen eller VPS. Mot Neon: INGENTING (inga INSERT, ingen migration kors, inga SELECT). data/regler, docs/regler, data/byggr och data/kommuner rors inte (0186.json andras forst i steg 2). Natverk: bara tillverkarnas publika webbplatser (GET, robots.txt respekteras, minst 1 s mellan anrop, User-Agent som i katalog.py).

## AQW — Migrationsfil
1. git status ren, git pull --ff-only. Las migrations/ (senaste nummer, format) och CHECK-constrainten pa dokument.doktyp.
2. Ny migrationsfil (nasta nummer) som utokar constrainten med 'produktblad'. Idempotent, med nedmigration som kommentar eller egen fil enligt befintligt format. scripts/migrate.py --dry-run KORS INTE mot Neon; prova bara syntax lokalt (python3 -c som laser filen, eller sqlparse om det finns).
3. Test tests/test_migration_produktblad_592.py: filen finns, innehaller 'produktblad' och alla gamla doktyper (dop, manual, monteringsanvisning, ce).

## AQX — Skordare (bara lokal manifest)
1. Las startklart/dop/katalog.py (hamta_anvisningar, _KALLOR) och scripts/granska_dop.py.
2. Ny funktion hamta_produktblad(tillverkare) i katalog.py analog med hamta_anvisningar, och nytt skript scripts/skorda_produktinfo.py som for varje tillverkare i registret med kand kalla laddar ner produktblad och monteringsanvisningar for eldstader och skorstenar till output/produktinfo/<tillverkare>/ och skriver output/produktinfo/manifest.json: per fil {tillverkare, modell (matchad mot registrets modellnamn om mojligt, annars null), doktyp ('produktblad'|'monteringsanvisning'), typ ('eldstad'|'skorsten'), url, sha256, bytes, sidor}. Inget till databasen; skriptet far ingen DB-anslutning.
3. Kor skriptet for Contura och Schiedel (kallor finns), sedan for ovriga tillverkare med publika sidor som gar att hitta utan inloggning. Hogst 400 filer, hogst 500 MB totalt; nas gransen: STOPP for resten och redovisa.
4. Rapportera: antal filer per tillverkare/doktyp/typ, hur manga som matchar en modell i registret (las registrets modellnamn ur befintliga lokala data/exporter, INTE ur Neon - finns ingen lokal kalla: redovisa och matcha bara pa filnamn), och 5 stickprov (oppna PDF:ens forsta sida och beskriv kort att det ar ratt slags dokument).
5. Tester tests/test_skorda_produktinfo_592.py med mockat natverk (ingen riktig HTTP i testet): manifestformat, sha256, doktyp-klassning pa filnamn/rubrik.

## AQY — Avslut
output/produktinfo/ committas INTE (lagg till i .gitignore om den inte redan ignoreras); manifest.json kopieras till output/korningar/592/manifest.json. Commit 'Produktinfo: doktyp produktblad + skordare (592)' + push main. Kor testfilerna for katalog/dop (grep -rl 'katalog\|granska_dop' tests/) plus de nya. granska.py --session 592 --bas <HEAD fore>. Rapport output/korningar/592/rapport.md: AQW-AQX, siffror, stickprov, forslag till steg 2 (migration + inlasning i Neon vid deploy, 0186.json, bilagor.py, eldstad.py) sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
