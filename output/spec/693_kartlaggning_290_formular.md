# Session 693 - Kartlaggning (las-bar): alla 290 kommuner i formularet med niva 1 (120 ur 685) och niva 0 + varning (170). Ingen kodandring, ingen commit.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGS, BGT, exakt de och inga andra.

## Bakgrund
Max 2026-11-29 Godkanns: de 120 niva 1-kandidaterna i output/kartlaggning_685/ far niva 1 i formularet, ovriga 170 niva 0 med varning; varningstexten valjer Max. Plan: output/spec/plan_290_kommuner.md (steg 4). Kommunprofilerna ar skillnader mot _grund (636). Idag visas 11 pilotkommuner. Lokal main ligger 1 commit fore origin (28aafad, push vantar pa Max token) - ror inte git.

## BGS - nulage (las-bar)
1. Var bestams vilka kommuner som ar valbara (server och klient)? Lista filer + funktioner + radnummer (PILOTKOMMUNER, kommunlista-endpoint, kommun_register.csv, data/kommunprofiler eller motsvarande).
2. Hur lagras niva per kommun i dag (falt, fil, default)? Vad hander i genereringen for en kommun utan egen profil (anvands _grund)? Ger det 400/404 nagonstans?
3. Vilka tester laser listan over pilotkommuner (grep PILOTKOMMUNER, '11 kommuner', pilotklart, test_kommunprofil)? Lista filer.
4. Spar: kopieringsskyddet (pilotsparr, tak 12 kommuner/dygn, larm 6 kommuner/dygn) - paverkas de av 290 valbara? Redovisa.
5. Hur ser 685-datat ut (output/kartlaggning_685/*.json, rapport.md): vilket falt anger niva 1-kandidat; rakna 120/170 sjalv.
Nyckelord: nulage.

## BGT - forslag (las-bar)
Skriv output/kartlaggning_693/plan.md: minsta andring for att (a) gora alla 290 valbara, (b) satta niva 1 for de 120 och niva 0 for 170 ur 685-datat (datafil, inte handskrivet), (c) visa en varningstext per niva i formularet och i PDF-forsattsbladet (platshallare VARNING_NIVA_0 / VARNING_NIVA_1 - texten valjer Max), (d) vilka tester som berors och om nagon befintlig forvantning maste andras (lista, ingen andring), (e) risker (skydd/tak/larm, kundflode, e2e), (f) uppskattad storlek och uppdelning i sessioner. Inga andringar i repot utom output/kartlaggning_693/ och output/korningar/693/.
Nyckelord: SAMLAT.
