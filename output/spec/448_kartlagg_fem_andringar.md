# Session 448 — Kartlaggning och utredning infor fem andringar fran Max 2026-11-08 (ingen kodandring, ingen deploy)

Dagtid pa main. Bara lasning, lokal server och bilder. INGEN andring i static/, startklart/, data/, tests/ eller scripts/. Max har 80 % av veckogransen kvar forbrukad: hall sessionen kort (mal under 45 min), inga onodiga omkorningar, ingen hel svit, bara de bilder som anges.

Las om den har filen efter varje kontextsammanfattning. Rapportera under RN, RO, RP, RQ, exakt de och inga andra.

## Max onskemal (2026-11-08, ordagrant i sak)
A. Faltet 'skorstenens hojd over taket' far ett likadant reglage som 'justera taklutning'. Default 100 cm.
B. Fasadritningen: flytta allt till vanster sa att texten far plats (mycket plats over).
C. Texten 'enligt NVI 3000' tas bort; i stallet 'enligt branschstandard' + en ruta 'Visa detaljer for branschstandard' som visar exempelritningen och hanvisar till NVI 3000.
D. Taby LAHALL 12:9 (0160): B-pilen gar igenom vaggen pa planskissen; eldstaden placerad pa ostra sidan men skorstenen syns pa vastra sidan. Utred.
E. Kontrollplanen (PDF) far modern design, likadan som kundguiden.
F. (Max Godkanns 2026-11-08) Rivning: byggnadsarean tas fran vald byggnad (Lantmateriet), annars tomt tvingande falt, i stallet for forifyllt 60. Plus smafel efter 443: 'PBL' fore '9 kap. 45 §'; kanda_forekomster inaktuell rad.
G. (Max Godkanns 2026-11-08) Kon: bevakaren haller Macen vaken under korning (caffeinate -i -w <pid>) och tar aven mappar NNN[b-z].

## RN — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 7df6f96 eller senare). Las CLAUDE.md, STATUS.md. Skriv BASLINJE.

## RO — kartlaggning A, B, C, E, F, G
For varje punkt: vilka filer:rader som berors (static/js, static/*.html, startklart/, data/regler, mallar), hur det ser ut i dag, och grep i tests/ efter id, attribut, synliga texter OCH PDF-ord som andringen paverkar (t.ex. 'NVI 3000', 'NVI', taklutningens reglage-id, hojdfaltets id 'befintlig_skorsten_hojd_over_tak_m' och nya skorstenens hojdfalt, 'Kontrollplan', 'rv-area', '60', '45 §', fasadritningens textpositioner). Lista varje test som laser beteendet som fil:test:rad. A: beskriv taklutningens reglage (element, min/max/steg, enhet, hur vardet visas) och vilket/vilka hojdfalt (ny och befintlig skorsten) som finns och deras nuvarande default; ar 100 cm forenligt med regelregistret (data/regler, skorstenshojd_nvi3000)? C: var kommer texten 'enligt NVI 3000' ifran (kod eller data/regler) — kraver bytet 'Regelandring godkand'? Finns exempelritningen som fil? E: kundguidens PDF-generator och stil (typsnitt, farger, rubriker) mot kontrollplanens; hur ar de byggda (samma bibliotek?). F: kan vald byggnads area las ur befintliga LM-data i rivningsflodet (falt, funktion)? G: var i scripts/ko/bevakare.py jobben valjs (rad ca 110 och 325 re.fullmatch(r'\\d+')) och startas (Popen ca 616); finns tester for bevakaren? Nyckelord: kartlaggning.

## RP — utredning D (LAHALL 12:9)
Lokal server (scripts/server.sh). Generera via riktigt flode (Nasta-knapparna, mockad karta tillats inte har — anvand riktig LM-data som e2e) for 0160 LAHALL 12:9 med eldstaden pa ostra langsidan och ny utanpaliggande skorsten; prova aven invandig. Ta ut 2_Planritning.pdf och fasadritningen ur zip. Bilder -> output/e2e_448/: steg 3 (placering) dator, planritning, fasadritning. Oppna varje bild med Read. Fastsall: (1) vilken sida skorstenen ritas pa i plan och fasad, mot vald vagg och vaderstreck; (2) var B-pilen borjar och slutar och om den korsar en vagglinje (mat med get_drawings i PDF:en). Spara orsaken med fil:rad och ett forslag till rattning (bara text, ingen andring). Ar felet generellt (andra fastigheter, annan langsida) eller bara for denna polygon? Prova en kontrollfastighet (0188 MARUM 8:32) med samma val. Nyckelord: orsak.

## RQ — avslut
Resultat i output/spec/448_kartlaggning_resultat.md: per punkt A-G: filer:rader, last tester (fil:test:rad), forslag, risk, uppskattad tid; D: orsak + forslag + bilder. Ingen commit av kod. Commit och push bara av resultatfilen och output/e2e_448/ om de ar sparade i git (annars ingen commit). Servern stoppad. granska.py --session 448 --bas <HEAD fran RN, alla 40 tecken> sist; rapporten aven till output/korningar/448/rapport.md. Skriv ordet granska.
Nyckelord: granska.
