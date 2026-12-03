# Session 756 - LAS-BAR jamforelse inloggad kartlaggning Fas C (Stockholms lan, 7 kommuner, 2026-12-02) mot _grund/skordad niva + kundguide. Inga andringar i kod/profiler/data/tester, inga commits. Underlag for profiler (som 737 -> 742-745).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BNM, BNN, exakt de och inga andra.

## Bakgrund
Max 2026-12-02: Fas C = resten av Stockholms lan. Kartlaggningar (inga personuppgifter): output/spec/kartlaggning_{0126,0182,0136,0120,0127,0138,0125}_2026-12-02.md (Huddinge, Nacka, Haninge, Varmdo, Botkyrka, Tyreso, Ekero). Profiler: startklart/data/kommuner/<kod>.json om de finns, annars _grund.json + skordad niva (output/kartlaggning_706/samlat/ eller 685). Monster: output/kartlaggning_737/diff.md + forslag_<kod>.json och de fardiga Fas B-profilerna (0184 Solna = Botkyrka/Tyreso-liknande Sokigo, 0183 Sundbyberg = Haninge-liknande medborgarservice). Regelgranskningar Fas B: output/granskning_regel/744.md, 745.md, 747.md, 749.md - samma fel far inte upprepas (pahittade citat, 'bekraftelse via e-post', Aganderatt, fasadritning dar kommunen kraver den, obligatoriska val).

## BNM - jamforelse
1. Per kommun: las kartlaggningen och profilen/_grund. Generera kundguiden for standardfallet (ny braskamin + ny invandig skorsten, enbostadshus) med befintlig kod utan att skriva till produktionsdata (som 737); gar det inte: skriv varfor. Spara output/kartlaggning_756/guide_<kod>.txt.
2. output/kartlaggning_756/diff.md: per kommun tabell Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse ja/nej | Forslag (exakt JSON-nyckel/varde eller guidetext). Markera (T) text kunden ser, (D) data/regel, (N) ny funktion i koden.
3. Kontrollera sarskilt: plattform och sista knapp; automatiskt beslut (Huddinge val, Nacka robot, Varmdo) och vad det kraver av paketet (obligatoriska bilagor, intyg, kontrollplan); Varmdo egen e-tjanst service.varmdo.se/ELDSTAD (5 obligatoriska bilagetyper, ingen komplettering i efterhand, avgift enligt kartlaggningen - skriv bara belopp som star i kartlaggningen); sektionsritning (Haninge, Tyreso) - markera samma kand lucka som 0114 (del b ritmotor); Ekero Intygan-steget och ingen byggstart; byggnadstyper exakt, bilagerubriker exakt och vilka som ar tvingande, filregler, kartpunkt, byggstartsdatum, kontaktfalt (E-post*/Mobil*), 'Paverkas fasad'.
4. output/kartlaggning_756/forslag_<kod>.json: utkast till profil (bara skillnad mot _grund, samma form som Fas B-profilerna). Citat bara ordagrant ur kartlaggningen med dess URL; annars 'kalla_saknas'. Skrivs ENDAST under output/, aldrig i startklart/data/.
5. Sammanfattning overst i diff.md: avvikelser per kommun; vad som kraver kodandring (kundguide.py, pilotklart.py MATRIS, ny plattform Varmdo) och vad som bara ar JSON; forslag pa ordning och vilka som kan bli valbara utan ritmotor del b.
Nyckelord: diff.md.

## BNN - avslut
git status: inga andringar utanfor output/. HEAD main = origin/main, oforandrade fran start. Redovisa filerna i output/kartlaggning_756/.
Nyckelord: SAMLAT.
