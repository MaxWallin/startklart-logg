# Session 696 - 7 testfastigheter in i config/testfastigheter.csv. Lokal commit, ingen push.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGZ, exakt den och ingen annan.

## Bakgrund
Max 2026-11-29: en testfastighet per kommun ur output/kartlaggning_694/testfastigheter_forslag.csv; Claude valde (undvek ':1'-fastigheter och prastgard som troligen ar stora/flera byggnader).

## BGZ - CSV
1. Lagg till exakt dessa 7 rader sist i config/testfastigheter.csv (semikolon, UTF-8, samma kolumner kommun_kod;fastighet;adress;godkand_av;datum, tom adress):
0191;SJUDARGÅRDEN 1:102;;max (Claude valde ur 694);2026-11-29
0139;FINNSTA 1:232;;max (Claude valde ur 694);2026-11-29
0184;PRÄSTKRAGEN 2;;max (Claude valde ur 694);2026-11-29
0183;LÖVSÅNGAREN 6;;max (Claude valde ur 694);2026-11-29
0114;GRIMSTA 26:6;;max (Claude valde ur 694);2026-11-29
0187;SKARPÖ 1:86;;max (Claude valde ur 694);2026-11-29
0380;STORVRETA 56:2;;max (Claude valde ur 694);2026-11-29
2. Kontrollera att filen har 19 datarader och att befintliga 11 rader ar oforandrade (git diff visar bara 7 tillagda rader).
3. Kor riktat: tests/test_pilotklart.py tests/test_pilotkontroll_657.py. Falls ett test pa grund av att pilotkontrollen nu laser kommuner utan profil: STOPP, ingen commit, git checkout -- config/testfastigheter.csv, redovisa.
4. Grona: lokal commit 'Ko 696: testfastigheter for 7 kommuner (norra Stockholm + Uppsala)'. Ingen push.
Nyckelord: SAMLAT.
