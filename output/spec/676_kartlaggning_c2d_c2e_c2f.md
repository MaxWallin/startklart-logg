# Session 676 — Kartlaggning Skydd C2d/C2e + C2f (ELD_KOMMUNKRAV-paloaden). Las-bart, inga commits.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEU, BEV, exakt de och inga andra.

## Bakgrund
C2a+C2b+C2c i produktion (bec139b). Kvar enligt output/kartlaggning_649/rapport.md (las den): C2d (A-matt-grans 6,0 m, innervaggssteg 0,05-0,95, befintlig hojd 0,3-5,0), C2e (skorstenbredd-markering justerat / tillverkarens uppgift / standardmatt). 671-forslaget (output/korningar/671/rapport.md): ELD_KOMMUNKRAV i static/js/eldstad.js lases inte langre av nagon JS (bara satts rad 6/67/72) men /api/actions/kommunkrav/<kod> levererar fortfarande fasadritning_niva_per_rokkanal, fasad_rokkanal_typer, fasad_text (vitlista startklart/skydd/urval.py).

## BEU — inventering
1. git status ren pa main, git pull --ff-only. Ingen fil andras i denna session (bara output/korningar/676/).
2. C2f: grep -rn efter ELD_KOMMUNKRAV, kommunkrav, fasadritning_niva_per_rokkanal, fasad_rokkanal_typer, fasad_text i static/, startklart/, scripts/, tests/, docs/kundguide* (om finns). Tabell: fil:rad | laser eller skriver | behovs faltet (ja/nej, skal). Sarskilt: vilka e2e-skript vantar pa kommunkrav-svaret (STATUS Kanda rester) och vilka nycklar de laser.
3. C2d/C2e: nuvarande rader i eldstad.js for ELD_AMATT_MAX_M, ELD_INNERV_AVST_*, 0.3/5.0 befintlig hojd, sbMark/_eldSkorstenYtterMatt. Finns samma granser som min/max i static/index.html (DOM)? Validerar servern samma varden (fil:rad)?
4. Lista testfiler som berors av respektive delsteg (fullstandiga filnamn).
Nyckelord: inventering.

## BEV — plan och rekommendation
For C2f, C2d, C2e var for sig: (a) vad som flyttas/tas bort, (b) facit-metod (som 638/663), (c) testfiler for raden 'Tillatna testandringar', (d) risk, (e) skyddsvarde lag/medel/hog med motivering (syns grans/text anda i DOM eller natverk?), (f) uppskattad storlek. Avsluta med rekommenderad ordning och om C2d/C2e ar vart att gora fore minifiering.
Skriv rapporten till output/korningar/676/rapport.md.
Nyckelord: SAMLAT.
