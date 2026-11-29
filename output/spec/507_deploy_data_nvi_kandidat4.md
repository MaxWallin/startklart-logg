# Session 507 — Deploy av data: de fyra NVI-skorstenarna ur 502 (NVI 2000 T450, NVI 2000 T450 Combi, NVI 2000 T600, Bastu 3000) in i registret som 'kandidat'. Godkand av Max i chatten 2026-11-12 (502 NVI 'Godkänns'). Ingen koddeploy, ingen R2.

Underlag: output/dop/dryrun_502.md/.csv, output/dop/nvi/ (skarmbilder, manifest.csv), output/korningar/502/rapport.md. Format som 490d/490f (scripts/nvi_diameter_490e.py, scripts/skriv_dop_489.py).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAG, AAH, AAI, exakt de och inga andra.

## Regler
Som output/spec/490f_deploy_data_nvi_diameter.md ## Regler (las den). Skrivning mot Neon bara med kommandot under AAH i prompten, en gang. Ingen schemaandring, ingen R2, inga dokument-rader (DoP:erna ar skarmbilder, ingen PDF). Status 'kandidat' for alla fyra — aldrig 'verifierad' (ingen innerdiameter i DoP:en). Inga varden ur minnet: bara dryrun_502.csv.
Tillatna testandringar: inga befintliga; ny fil tests/test_nvi_kandidat_507.py.

## AAG — baslinje, skript, torrkorning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). SELECT alla skorstensrader (varumarke NVI, Premodul, Schiedel), spara output/korningar/507/fore.json; de fyra modellerna far inte redan finnas, annars STOPP. Visa att kandidat-rader inte visas for kund eller montor (filtret, som 490b XN). Nytt skript scripts/nvi_kandidat_507.py som laser dryrun_502.csv och skriver exakt 4 nya rader med status 'kandidat', specs och kalla som i csv:n. --dry-run standard; --apply kraver --bekrafta 4 och exakt 4 rader, en transaktion. Test med fejkade rader. Kor testet + test_skriv_dop_489 + test_docs_storlek. --dry-run: exakt 4 och identiskt med dryrun_502.csv, annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## AAH — skrivning och kontroll
Kor kommandot under AAH i prompten (ordagrant, en gang). SELECT efterat: tidigare rader diff 0 mot fore.json, 4 nya 'kandidat'. python3 scripts/kontrollera_integritet.py (redovisa). Visa att kundflodets skorstenslista (lokalt) INTE visar de fyra. KOR INTE omvardera_status.py.
Nyckelord: kandidat.

## AAI — avslut
docs/ref/rokror_dop_tackning.md: rad 'Inlast 2026-11-12 (session 507): NVI 2000 T450, T450 Combi, T600, Bastu 3000 som kandidat (DoP ur visaren, ingen innerdiameter), Max 2026-11-12'. STATUS.md '## Session 507 (2026-11-12) — Fyra NVI som kandidat' overst, 'Senast uppdaterad: 2026-11-12 (session 507)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. granska.py --session 507 --bas <HEAD fran AAG, 40 tecken> sist; rapporten aven till output/korningar/507/rapport.md. Skriv ordet granska.
Nyckelord: granska.
