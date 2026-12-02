# Session 737 - Natt: jamfor inloggad kartlaggning fas B (7 kommuner, 2026-12-01) mot profiler + kundguide. LAS-BAR, inga andringar i kod/profiler/tester. Gren natt/2026-12-02. Underlag for dagchattens genomforande (som 716 -> 717).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BLI, BLJ, BLK, exakt de och inga andra.

## Bakgrund
Backlog prio 1: Fas B profiler + kundguide for 0380, 0191, 0184, 0183, 0139, 0187, 0114. Kartlaggningar (inga personuppgifter): output/spec/kartlaggning_{0380,0191,0184,0183,0139,0187,0114}_2026-12-01.md. Profiler: startklart/data/kommuner/<kod>.json (skillnad mot _grund.json) + den byggr-/etjanst-fil profilen pekar pa. Kundguiden: startklart/generators/kundguide.py. Monster: output/kartlaggning_716/diff.md (fas A). Har en kommun ingen egen profil: jamfor mot _grund och skordad niva (output/kartlaggning_706/samlat/ eller 685) och skriv det.

## BLI - gren
1. git -C /Users/max/StartKlart status --porcelain: andringar utanfor output/ = STOPP. git fetch, git checkout main, git pull --ff-only, git checkout -b natt/2026-12-02, git push -u origin natt/2026-12-02 (EN gang). Finns grenen redan: git checkout natt/2026-12-02 och git pull --ff-only.
2. Skriv raden 'gren natt/2026-12-02' och HEAD.
Nyckelord: natt/2026-12-02.

## BLJ - jamforelse
1. Per kommun: las kartlaggningen, profilen (eller _grund) och etjanst-filen. Generera kundguiden for standardfallet (ny braskamin + ny invandig skorsten, enbostadshus) med befintlig kod via befintligt test/skript utan att skriva till produktionsdata; gar det inte for koden: skriv varfor. Spara i output/kartlaggning_737/guide_<kod>.txt.
2. output/kartlaggning_737/diff.md: per kommun tabell Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse ja/nej | Forslag (exakt JSON-nyckel/varde eller guidetext). Markera (T) text kunden ser, (D) data/regel, (N) ny funktion i koden.
3. Kontrollera sarskilt: plattform och sista knapp (Slutfor / Ga till signering / Signera och skicka in / Ansok), skalor (Uppsala situationsplan 1:400, Sigtuna 1:500 eller 1:1000), sektionsritning (0114), kontrollplan-falt saknas (0191), eldstadsfalt och fritext, byggnadstyper exakt, bilagerubriker exakt och vilka som ar tvingande, filregler (en handling per fil, bara pdf, maxstorlek), kartpunkt, byggstartsdatum, kontaktfalt, 'Paverkas fasad'.
4. output/kartlaggning_737/forslag_<kod>.json: utkast till profil (bara skillnad mot _grund, samma form som befintliga profiler). Skrivs ENDAST under output/, aldrig i startklart/data/.
5. Sammanfattning overst i diff.md: avvikelser per kommun och omrade; vad som kraver kodandring i kundguide.py/pilotklart.py (MATRIS) och vad som bara ar JSON; ordning for genomforande.
Nyckelord: diff.md.

## BLK - avslut
Inga andringar i kod, profiler, data eller tester; git status ren utom output/ (gitignorerad). Sist: git checkout main (ren), git branch --show-current (main), HEAD main, origin/main, origin/natt/2026-12-02. Redovisa filerna i output/kartlaggning_737/.
Nyckelord: SAMLAT.
