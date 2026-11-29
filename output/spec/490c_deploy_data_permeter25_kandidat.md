# Session 490c — Deploy av data: PERMETER 25 Bet.1-4, 6, 7 till status 'kandidat' (saknar obligatoriskt rokror_diameter_mm; DoP anger bara DN 80-300). Godkand av Max i chatten 2026-11-11 10:30 (B-490c 'Godkanns').

Underlag: output/korningar/490b/rapport.md (kontrollera_integritet: 'FEL: 8 obligatoriska falt saknas i verifierade'). Exakt 6 rader: varumarke 'Schiedel', typ 'skorsten', status 'verifierad', modell IN ('PERMETER 25 DN (80-300) Bet.1', '... Bet.2', '... Bet.3', '... Bet.4', '... Bet.6', '... Bet.7'). Bara kolumnen status andras. Inget annat rors.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XV, XW, XX, exakt de och inga andra.

## Regler
Som output/spec/490b_deploy_data_dop.md ## Regler (las den). Skrivning mot Neon bara med kommandot under XW i prompten, en gang. Ingen schemaandring, ingen R2. Inga befintliga tester andras.
Tillatna testandringar: inga befintliga; ny fil tests/test_satt_kandidat_490c.py.

## XV — baslinje, skript, torrkorning
Krav output/ko/490b/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (8a061ba eller senare, 40 tecken). SELECT de 28 raderna som i 490b XO, spara output/korningar/490c/fore.json. Nytt skript scripts/satt_kandidat_490c.py (mall scripts/skriv_rokror_392.py): WHERE varumarke = 'Schiedel' AND typ = 'skorsten' AND status = 'verifierad' AND modell = ANY(<6 namn>); --dry-run standard (id | modell | fore | efter); --apply kraver --bekrafta 6 och exakt 6 traffar, en transaktion, rowcount 1 per rad. Test med fejkade rader. Kor test + test_docs_storlek. --dry-run: exakt 6, annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XW — skrivning och kontroll
Kor kommandot under XW i prompten (ordagrant, en gang). SELECT efterat: 28 rader; de 6 = kandidat; ovriga 22 diff 0 mot fore.json. python3 scripts/kontrollera_integritet.py: felet 'obligatoriska falt saknas i verifierade' for Permeter 25 ska vara borta (redovisa ovriga kanda: Smooth AIR omvardera, NVI DoP-nr-format). KOR INTE omvardera_status.py.
Nyckelord: kandidat.

## XX — avslut
docs/ref/rokror_dop_tackning.md: rad 'Andrat 2026-11-11 (session 490c): Permeter 25 Bet.1-4/6/7 kandidat (rokror_diameter_mm saknas, DoP anger DN 80-300), Max B-490c'. STATUS.md '## Session 490c (2026-11-11) — Permeter 25 som kandidat' overst, 'Senast uppdaterad: 2026-11-11 (session 490c)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 490c --bas <HEAD fran XV, 40 tecken> sist; rapporten aven till output/korningar/490c/rapport.md. Skriv ordet granska.
Nyckelord: granska.
