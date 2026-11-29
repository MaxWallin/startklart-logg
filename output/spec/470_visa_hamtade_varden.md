# Session 470 — Kundflodet: visa automatiskt hamtade varden for kunden (utan att kunden kan justera) — fastighetstyp fran Lantmateriet och avstand till narmaste bostadshus. Rattning av 469 enligt nytt besked fran Max. Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-09 15:0x: 'Vi vill skryta med att vi hämtar data automatiskt. Därför ska vi visa fastighetstypen för kunden (men inte låta kunden justera).' 469 (main ee0fc3b) doljer fastighetstypen helt i kundflodet — den ska i stallet visas som las-text. Samma princip for avstandet till narmaste bostadshus (10-metersregeln, varde fran LM). Montorsflodet (KUNDFLODE=0) oforandrat. Payload, e-tjanstfalt och regler oforandrade.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UT, UU, UV, exakt de och inga andra.

## Regler
- Som output/spec/469_fastighetstyp_lm_tilluft.md ## Regler (las den). Nya texter med å/ä/ö som unicode-escapes + test for stavningen. Inga nya regeltexter: avstandstexten ar ett matvarde, inte en bedomning.
- Testandringar bara i filerna pa promptens rad och bara dar andringen kraver det (fil:rad gammal -> ny med beslutet).

## UT — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, ee0fc3b eller senare). Visa 'Vald byggnad'-kortet i steg 1 (static/index.html, static/js/eldstad.js eldOnBldgSelected) och var narmaste_bostad_m finns i klienten efter sok (svaret fran /api/eldstad/search eller /api/fastighet/search). Visa etiketterna for fastighetstypens alternativ (de som kunden sag fore 469). Skriv BASLINJE.
Nyckelord: BASLINJE.

## UU — andring (KUNDFLODE=1)
I 'Vald byggnad'-kortet, under nuvarande rad, tva las-rader med samma stil som kortets ovriga text (ingen knapp, ingen lank, ingen 'Justera'):
1. 'Fastighetstyp: <etikett som kunden sag fore 469, t.ex. Villa>' — bara nar andamalet mappas (469:s andamal_till_byggnadstyp). Reservfallet (ingen mappning) som i 469: valjfaltet visas.
2. 'Närmaste bostadshus på annan fastighet: ca <N> m' nar avstandet ar kant (samma avrundning som i e-tjanstfaltet); utelamnas nar okant.
Under raderna en liten gra rad: 'Hämtat automatiskt från Lantmäteriet.'
Samma i dator och iPhone. Fastighetstypen kan inte andras av kunden.
Nyckelord: Lantmäteriet.

## UV — tester, bilder, avslut
Uppdatera tests/test_fastighetstyp_tilluft_469.py (dold -> synlig las-text, inget valjfalt) och nytt tests/test_visa_hamtade_470.py: raderna och kallraden syns, inga input/knappar for fastighetstyp, stavning med å/ä, reservfallet visar valjfaltet, avstandsraden utelamnas vid okant. Kor nya + Tillatna-filerna + test_paket_a_466 + test_kundflode_falt + test_etjanst + test_frontend_kontrakt + test_steg1_353 + test_byggval_272 + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Bilder via riktiga flodet -> output/e2e_470/: steg1_vald_byggnad_dator.png och _iphone.png (Taby LAHÄLL 12:9). Oppna med Read och beskriv kortet ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 470 (2026-11-09) — Visa hamtade varden fran Lantmateriet' overst, 'Senast uppdaterad: 2026-11-09 (session 470)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 470 --bas <HEAD fran UT, alla 40 tecken> sist; rapporten aven till output/korningar/470/rapport.md. Skriv ordet granska.
Nyckelord: granska.
