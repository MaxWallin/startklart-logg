# Session 490b — Deploy av data (omtag av 490): skorstenarnas DoP till Neon. 490 STOPP i XL: produkt_status_check tillater bara 'skelett','kandidat','verifierad' — 'utkast' finns inte. Neon rullades tillbaka (diff 0 mot 489b/fore.json); 3 PDF:er ligger redan i R2 (exists True). 490:s skriptandringar (--utkast-modell, _split_produktbeteckning, 6 nya testfall) ar EJ committade — de finns i arbetskatalogen.

Claudes beslut (inom Max riktning 'Satt utkast' = nar inte kunden; ingen schemaandring): anvand befintlig status 'kandidat' i stallet for 'utkast' — for de 6 SMOOTH AIR 120-200 och for PERMETER 25 Bet.5. Ingen migration.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XN, XO, XP, exakt de och inga andra.

## Regler
Som output/spec/490_deploy_data_dop.md ## Regler (las den, och output/korningar/490/rapport.md). Skrivning mot Neon bara med kommandot under XO i prompten, en gang. Ingen schemaandring (ALTER/migration forbjudet).
Tillatna testandringar: tests/test_skriv_dop_489.py (bara nya testfall och de testfall som 490 lade till; de 7 fran 489b oforandrade utom ordet utkast->kandidat dar de testar statusvardet — redovisa varje sadan rad).

## XN — baslinje, rattning, torrkorning
git status: visa 490:s ocommittade andringar (scripts/skriv_dop_489.py, tests/test_skriv_dop_489.py, output/dop/dryrun_490.*). git pull --ff-only, HEAD = origin/main (cd342c3 eller senare, 40 tecken). SELECT som i 489b XH: diff 0 mot output/korningar/489b/fore.json, annars STOPP. Visa produkt_status_check. Grep i startklart/ och static/ efter hur produkt.status filtreras for kunden/montoren (registret, sok, DoP-lankar, admin): kandidat-rader far INTE visas for kund eller montor i eldstads-/skorstensflodet — visa raderna med filtret (t.ex. status = 'verifierad'). Visas kandidat nagonstans for kund: STOPP och redovisa. Andra skriptet: status 'kandidat' i stallet for 'utkast' (bade UPDATE for Smooth AIR och --utkast-modell for nya rader; flaggan far heta --kandidat-modell, 'utkast' ska inte finnas kvar som statusvarde i skriptet). Test: tests/test_skriv_dop_489.py + test_docs_storlek. Dry-run --kandidat-modell 'PERMETER 25 DN (80-700) Bet.5' till output/dop/dryrun_490b.md/.csv: 23 rader, Bet.5 + 6 Smooth AIR = 'kandidat', 8 nya 'verifierad', R2-steget visar 3 x finns redan. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XO — skrivning och kontroll
Kor kommandot under XO i prompten (ordagrant, en gang). SELECT efterat: 28 rader (19 + 9 nya) for skorsten/Premodul/Schiedel/NVI (inkl. 5 Schiedel-eldstader); status enligt dryrun_490b; Schiedel-eldstaderna diff 0 mot fore.json; dokument-tabellen en dop-rad per ny produkt med ratt sha256/storage_key. python3 scripts/kontrollera_integritet.py (redovisa). output/korningar/489b/aterstall.py --dry-run visar de 23 andringarna (bara --dry-run).
Nyckelord: kandidat.

## XP — avslut
docs/ref/rokror_dop_tackning.md (eller motsv.): rad 'Inlast 2026-11-11 (session 490b): DoP Premodul 3 + Schiedel Permeter Smooth 5 + Permeter 25 7 (Bet.5 kandidat) + NVI 3000 2; Smooth AIR 120-200 kandidat (ingen DoP), Max 2026-11-11'. STATUS.md '## Session 490b (2026-11-11) — Skorstenarnas DoP i registret' overst, 'Senast uppdaterad: 2026-11-11 (session 490b)', under 20000 byte; test_docs_storlek passerar. Commit (skript, test, dryrun_490/490b, docs) + push main. spegla_docs.py. granska.py --session 490b --bas <HEAD fran XN, alla 40 tecken> sist; rapporten aven till output/korningar/490b/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
