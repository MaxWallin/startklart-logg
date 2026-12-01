# Session 716 - Jamfor inloggad kartlaggning 2026-11-30 (10 kommuner) mot kommunprofiler + kundguide. LAS-BAR, inga andringar. Underlag for 717 (genomforande).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BIV, BIW, exakt de och inga andra.

## Bakgrund
Max 2026-11-30 (klickfraga): "Profiler + kundguide" nasta. Kartlaggningar till granska-sidan (inga personuppgifter): output/spec/kartlaggning_{0160,0115,0188,0117,0162,0123,0163,0186,2380,2580}_2026-11-30.md. Profiler: startklart/data/kommuner/<kod>.json (skillnad mot _grund) + den byggr-/etjanst-fil profilen pekar pa (nyckeln "byggr"; leta upp var filen ligger, t.ex. startklart/data/byggr/ eller data/byggr/). Kundguiden genereras av startklart/generators/kundguide.py.

Viktigaste fynden att kontrollera per kommun:
- Eldstadsfalten (0-7 st obligatoriska: marke/modell (ev. eldstad + rokkanal separat i 2380), vikt, konstruktion, installator, forbranningsluft, tilluftsintag grannhus) och fritextfaltet (namn + obligatoriskt ja/nej).
- "Paverkas fasad av installationen eller andringen? *" (finns i 0160, 0115, 0117, 0162, 0123, 0163, 0186, 2380; saknas i 0188).
- Byggnadstyper (exakta alternativ).
- Bilagerubriker exakt + vilka som ar tvingande (2580: planritning, fasadritning vid ny skorsten, teknisk beskrivning/prestandadeklaration; 2380: bilaga eller kommentar).
- Regler for filer: 0162 en ritning per fil (ingen Multi-PDF); 0188 samlad PDF bara under Ovriga bilagor; 2380 ensidiga; 0163 max 100 MB totalt.
- Kartpunkt utan forval (0117, 0163, 0186, 2380); "Sok fastighet" maste kryssas nar man inte ager fastigheten.
- Onskat byggstartsdatum (0188, 0117, 0123, 0186, 2380 - tvingande i 2380).
- Kontaktfalt: Mobil vs Telefon obligatoriskt; 2580 "Referens *" tvingande; 2580 kryss "Uppdatera kontaktuppgifterna".
- Sista knappen: "Slutfor" (Sokigo) / "Signera och skicka in" (Lulea).

## BIV - jamforelse
1. For varje av de 10 kommunerna: las kartlaggningsfilen, profilen och byggr/etjanst-filen. Generera kundguiden for en standardfall (ny braskamin + ny skorsten, enbostadshus) med befintlig kod - helst via ett befintligt test eller skript; skriv INTE till produktionsdata. Spara guidetexten i output/kartlaggning_716/guide_<kod>.txt.
2. Skriv output/kartlaggning_716/diff.md: per kommun en tabell Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse (ja/nej) | Forslag (exakt JSON-nyckel/varde eller guidetext). Markera varje forslag som (T) = text kunden ser, (D) = data/regel, (N) = ny funktion i koden.
3. Sammanfattning overst: antal avvikelser per kommun och per omrade; vilka som kraver kodandring i kundguide.py (nya falttyper, t.ex. lista med eldstadsfalt med fardiga svar ur formularet) och vilka som bara ar JSON.
Nyckelord: diff.md.

## BIW - avslut
Inga andringar i kod, profiler eller tester. git status ska vara ren (output/ ar gitignorerad). Redovisa filerna i output/kartlaggning_716/.
Nyckelord: SAMLAT.
