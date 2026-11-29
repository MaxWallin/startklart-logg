# Session 490d — Deploy av data: NVI 3000 T450 och NVI 3000 T450 Combi till status 'kandidat' (saknar obligatoriskt rokror_diameter_mm; DoP anger ingen innerdiameter, 125 mm star bara i norskt RISE-dokument). Godkand av Max i chatten 2026-11-11 10:55 (B-490d 'Godkanns'). Max mejlar NVI om diametrarna.

Exakt 2 rader: varumarke 'NVI', typ 'skorsten', status 'verifierad', modell IN ('NVI 3000 T450', 'NVI 3000 T450 Combi'). Bara kolumnen status andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XY, XZ, YA, exakt de och inga andra.

## Regler
Som output/spec/490c_deploy_data_permeter25_kandidat.md ## Regler (las den). Skrivning mot Neon bara med kommandot under XZ i prompten, en gang. Ingen schemaandring, ingen R2.
Tillatna testandringar: tests/test_satt_kandidat_490c.py (bara nya testfall for NVI-urvalet; befintliga oforandrade).

## XY — baslinje, skript, torrkorning
Krav output/ko/491/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (888befc eller senare, 40 tecken). SELECT de 28 raderna (som 490c), spara output/korningar/490d/fore.json. scripts/satt_kandidat_490c.py: ny flagga --urval nvi (standard oforandrat = permeter25) med WHERE varumarke = 'NVI' AND typ = 'skorsten' AND status = 'verifierad' AND modell = ANY(<2 namn>); --apply kraver --bekrafta 2 och exakt 2 traffar for nvi. Nya testfall. Kor testfilen + test_docs_storlek. --dry-run --urval nvi: exakt 2, annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XZ — skrivning och kontroll
Kor kommandot under XZ i prompten (ordagrant, en gang). SELECT efterat: 28 rader; de 2 NVI = kandidat; ovriga 26 diff 0 mot fore.json. python3 scripts/kontrollera_integritet.py: felet 'obligatoriska falt saknas i verifierade' ska vara helt borta (redovisa ovriga kanda). KOR INTE omvardera_status.py.
Nyckelord: kandidat.

## YA — avslut
docs/ref/rokror_dop_tackning.md: rad 'Andrat 2026-11-11 (session 490d): NVI 3000 T450 + Combi kandidat (DoP anger ingen innerdiameter), Max B-490d'. STATUS.md '## Session 490d (2026-11-11) — NVI 3000 som kandidat' overst, 'Senast uppdaterad: 2026-11-11 (session 490d)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 490d --bas <HEAD fran XY, 40 tecken> sist; rapporten aven till output/korningar/490d/rapport.md. Skriv ordet granska.
Nyckelord: granska.
