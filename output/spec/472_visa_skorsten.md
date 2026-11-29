# Session 472 — Kundflodet: visa den information vi har om skorstenen ('skryt-principen'), utan att kunden kan justera. Lika for ny invändig rökkanal, utanpaliggande och befintlig skorsten. Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-09 16:0x: 'Samma skryt-resonemang gäller för skorsten. Vi ska visa information vi har om skorstenar.' (Princip 15:00: automatiskt hamtade varden ska VISAS for kunden men inte kunna justeras.) Monster: eldstadens kompakta rad 'Ur registret: …' (466) och 'Vald byggnad' med 'Hämtat automatiskt från Lantmäteriet.' (470). Montorsflodet (KUNDFLODE=0) oforandrat. Payload, e-tjanstfalt, regler och kundens handlingar oforandrade.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VB, VC, VD, exakt de och inga andra.

## Regler
- Som output/spec/470_visa_hamtade_varden.md ## Regler (las den). Bara varden som redan finns i registret/beraknas i dag visas — inga nya regeltexter, ingen ny bedomning. Varje visat varde med kalla (fil:rad) i rapporten.
- Testandringar bara i filerna pa promptens rad och bara dar andringen kraver det (fil:rad gammal -> ny med beslutet).

## VB — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, d6cb2b2 eller senare). Lista vilka falt registret har for skorstenar (/api/skorsten/varumarken, /api/skorsten/modeller, produkttabellen — SELECT mot Neon tillatet) och hur mycket som ar ifyllt for de skorstensmodeller som finns (antal modeller, tackning per falt: innerdiameter, ytterdiameter, T-klass/temperaturklass, max rokgastemperatur, material, EN-standard/CE, DoP-nummer/utgava, isolering, vikt). Visa vad kunden ser i dag efter vald skorstensmodell (dator 1440) och vad som beraknas automatiskt i fasadsteget for skorstenen (branschstandard-fall, hojd over taktackning, avstand cc skorsten-nock) — for invandig, utanpaliggande och befintlig. Skriv BASLINJE.
Nyckelord: BASLINJE.

## VC — andring (KUNDFLODE=1)
1. Efter vald skorstensmodell: kompakt las-rad i samma stil som eldstadens 'Ur registret: …' med de falt som har varde (innerdiameter, T-klass/temperaturklass, max rokgastemperatur, material, EN-standard, DoP-nummer), utelamna led utan varde. Matchar innerdiametern eldstadens rokror (finns redan i validering): visa 'passar eldstadens rökrör <d> mm'; matchar den inte: visa befintlig varning oforandrad.
2. Befintlig skorsten: i rokkanalsektionen en las-rad som sager vad vi raknar fram automatiskt i fasadsteget (t.ex. 'Höjd över taket kontrolleras automatiskt mot branschstandard i fasadsteget.') — bara om texten redan finns i appen; annars ingen ny text, redovisa.
3. Fasadsteget: de automatiskt beraknade skorstensvardena (branschstandard-fall, krav i m over taktackning, avstand cc skorsten-nock) visas som las-rader for alla tre typer med samma kallrad som i dag; reglaget for hojd behalls dar det finns i dag (det ar kundens matt, inte ett hamtat varde).
Ingen justeringsmojlighet for registervarden.
Nyckelord: skorsten.

## VD — tester, bilder, avslut
Nytt tests/test_visa_skorsten_472.py (Playwright, mockat unpkg/OSM, riktiga Nasta-knappar): las-raden syns efter vald skorstensmodell med de falt registret har, inga input/knappar i raden, utelamnade led vid tomt varde, stavning med å/ä/ö; befintlig: ingen skorstensmodellrad men fasadstegets las-rader finns. Kor nya + Tillatna-filerna + test_paket_a_466 + test_visa_hamtade_470 + test_hojdreglage_449 + test_steg4_rader_414 + test_frontend_kontrakt + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Bilder via riktiga flodet -> output/e2e_472/: steg2 med vald skorstensmodell (invandig) och steg 4 fasad for invandig och befintlig, dator 1440 + iPhone (aktivt steg kontrolleras). Oppna med Read och beskriv las-raderna ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 472 (2026-11-09) — Visa skorstensinformation' overst, 'Senast uppdaterad: 2026-11-09 (session 472)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 472 --bas <HEAD fran VB, alla 40 tecken> sist; rapporten aven till output/korningar/472/rapport.md. Skriv ordet granska.
Nyckelord: granska.
