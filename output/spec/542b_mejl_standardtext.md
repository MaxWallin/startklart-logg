# Session 542b — Kundmejlet: standardtexten utan meddelande ('Hej ,' och ', StartKlart') + filfilter. Pa main. Ingen deploy, inga riktiga mejl.

Underlag: output/korningar/542/rapport.md, output/e2e_542/mejl.txt. Rapportera under AGE, AGF, AGG, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

Granskning 542 (Claude 2026-11-15 13:15): BILAGOR-listan och amnet godkanda. Men nar kunden inte skriver nagot meddelande blir standardtexten 'Hej ,' (tomt namn) och ', StartKlart' (tom montor). Bilagorna i testet ar 86 byte (fixtur), inte ett riktigt generate som specen 542 sa.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. INGA RIKTIGA MEJL: MEJL_TRANSPORT=mock.
- Tillatna andringar: startklart/mejl/byggare.py (bara kundlage-grenen), startklart/routes/mejl.py, tests/test_mejl_kund_542.py. Montorflodets mejl far inte andras: befintliga mejltester grona utan andring. Faller ett annat befintligt test: STOPP.
- HELA SVITEN KORS INTE.

## AGE — rattning
Krav output/ko/542/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Kundvagen utan meddelande: standardtext med halsning 'Hej!' (aldrig 'Hej ,'), samma brodtext om Taby kommuns e-tjanst/BankID/10-15 minuter, avslutning 'Vanliga halsningar' + ny rad 'StartKlart' (aldrig rad som borjar med ', '). Med meddelande: meddelandet ersatter standardtexten som i 541b. Inga tomma platshallare i nagon rad (test: ingen rad matchar '^, ' eller ' ,$' eller 'Hej ,').
2. routes/mejl.py _las_dokument: bara .pdf-filer raknas som handlingar (fasadritning_meta.json och liknande aldrig med); redovisa fil:rad.
3. tests/test_mejl_kund_542.py: fall utan meddelande (punkt 1), fall med meddelande, och ett fall med RIKTIGT generate via lokal server (KUNDFLODE=1, MEJL_TRANSPORT=mock; Lahall 12:9, Taby, NVI 3000, fasad) dar bilagorna ar riktiga PDF:er (storlek > 5 kB var) och BILAGOR-texten = bilagorna exakt. Ingen monkeypatch av generate.
Skriv output/e2e_542b/mejl_utan_meddelande.txt (fran riktigt generate) och citera den ORDAGRANT i rapporten med bilagornas storlekar.
Kor test_mejl_kund_541.py, test_mejl_kund_542.py, test_mejl_kund_541_playwright.py, alla befintliga mejltester fran 542-rapporten och test_cacheversion_519, med lokal server KUNDFLODE=1. 0 failed, inga nya skipped.
Commit + push main.
Nyckelord: Vanliga halsningar.

## AGF — dokument
STATUS.md: en rad under Session 542 '542b: standardtext utan meddelande + bara PDF i _las_dokument', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AGG — avslut
spegla_docs.py. Servern stoppad. granska.py --session 542b --bas <HEAD fran AGE, 40 tecken> sist; rapporten aven till output/korningar/542b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
