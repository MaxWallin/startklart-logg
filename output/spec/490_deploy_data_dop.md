# Session 490 — Deploy av data: skorstenarnas DoP till Neon + PDF:er till R2 (dry-run 489b, 23 rader). Godkand av Max i chatten 2026-11-11 06:45 (klickfragor: B-487 DoP-listan till Neon + PDF till R2 'Godkanns'; NVI 3000 T450 + Combi 'Godkanns'; Smooth AIR 120-200 'Satt utkast').

Underlag: output/dop/dryrun_489.md/.csv, scripts/skriv_dop_489.py, output/korningar/489b/ (fore.json, aterstall.py, rapport.md). Claude granskade dry-run: 3 oforandrade (specs), 5 uppdatera:en_standard, 9 nya (7 Permeter 25 + 2 NVI), 6 utkast = 23.
Claudes andring (sakerhet, inom granskningen): PERMETER 25 DN (80-700) Bet.5 ar T200-P1-W-V2-L50050-O00 — ingen sotbrandsbestandighet (O00), T200 — passar inte fastbransleeldstad. Den laggs in med status 'utkast' (nar inte kunden), ovriga 8 nya som 'verifierad'. Antalet rader oforandrat: 23.
Kosmetiskt fel i 489b: specs.produktbeteckning for Premodul 150/200 ar delad fel (posten 'T600-...; Premodul 150 TL: ...' innehaller tva beteckningar). Ratta delningen sa att varje post ar exakt en beteckning (med prefix for varianten, t.ex. 'Premodul 150 TL: T450-...').

Las om den har filen efter varje kontextsammanfattning. Rapportera under XK, XL, XM, exakt de och inga andra.

## Regler
Som output/spec/392_deploy_data_contura37.md ## Regler (las den). Skrivning mot Neon och upload till R2 bara med kommandot under XL i prompten, en gang. Ingen deploy av kod, inga mejl, inga kommandon mot servern. Inga befintliga tester andras. data/regler, docs/regler, data/byggr, .claude/ rors inte.
Tillatna testandringar: tests/test_skriv_dop_489.py (bara nya testfall for --utkast-modell och delningen; befintliga testfall oforandrade).

## XK — baslinje, rattning, torrkorning
Krav output/ko/489b/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (cd342c3 eller senare, alla 40 tecken). SELECT som i 489b XH: ska vara identiskt med output/korningar/489b/fore.json (19 rader; diff 0) — annars STOPP. scripts/skriv_dop_489.py: (1) ny flagga --utkast-modell <modell> (kan upprepas) som satter status 'utkast' pa en ny rad; (2) ratt delning av produktbeteckning (en beteckning per post). Nya testfall i tests/test_skriv_dop_489.py. Kor den + test_docs_storlek. Kor --dry-run --utkast-modell 'PERMETER 25 DN (80-700) Bet.5' till output/dop/dryrun_490.md/.csv: exakt 23 rader, Bet.5 status 'utkast', ovriga 8 nya 'verifierad', Premodul 150/200 en beteckning per post. Avviker: STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XL — skrivning och kontroll
Kor kommandot under XL i prompten (ordagrant, en gang). SELECT efterat: 22 rader (19 + 9 nya - 0) for Premodul/Schiedel-skorstenar/NVI; status per rad enligt dryrun_490; Schiedel-eldstaderna (typ eldstad) oforandrade mot fore.json (diff 0); dokument-tabellen har en dop-rad per ny produkt med ratt sha256 och storage_key; storage.exists for de 3 nya R2-nycklarna = True. python3 scripts/kontrollera_integritet.py (redovisa). output/korningar/489b/aterstall.py --dry-run ska nu visa exakt de 23 andringarna (bara --dry-run).
Nyckelord: verifierad.

## XM — avslut
docs/ref/rokror_dop_tackning.md (eller motsv. dokument for skorstensregistret): rad 'Inlast 2026-11-11 (session 490): DoP Premodul 3 + Schiedel Permeter Smooth 5 + Permeter 25 7 (Bet.5 utkast) + NVI 3000 2; Smooth AIR 120-200 utkast (ingen DoP), Max 2026-11-11'. STATUS.md '## Session 490 (2026-11-11) — Skorstenarnas DoP i registret' overst, 'Senast uppdaterad: 2026-11-11 (session 490)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 490 --bas <HEAD fran XK, alla 40 tecken> sist; rapporten aven till output/korningar/490/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
