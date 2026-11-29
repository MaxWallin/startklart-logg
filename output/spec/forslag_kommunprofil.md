# Förslag: kommunspecifik tjänst via kommunprofiler (Claude 2026-11-19 ca 20:45, efter Max: "fundera på hur vi bäst gör handlingarna och hela tjänsten kommunspecifik")

Princip: ETT flöde och EN ritmotor. Allt som skiljer mellan kommuner ligger i en kommunprofil per kommun (data/kommuner/<kod>.json, granskad data, inte kod). Ny kommun = ny profil + kartläggning + tester, ingen ny kod.

Profilens innehåll (exempel från 0162/2380/2580):
1. E-tjänst: namn, URL, inloggning (BankID/Freja/Norrbottens e-nämnd), plattform (minut/BlockPage | Open ePlatform flow), steg i ordning med exakta rubriker och val vi ska svara (t.ex. 2380 "Installation av eldstad eller rökkanal", "Påverkas fasad ...? Nej").
2. Fastighetsval: autocomplete | fritext (2580) | adress förkryssad eller inte (2380 inte) | kartpunkt krävs (2380, alternativ "Jag har inte möjlighet ...").
3. Byggnadstyper: vår typ -> kommunens alternativ (fritidshus: 0162 saknar, 2380 har, 2580 har).
4. Förifyllbara fält: vad kommunen frågar och var vi har svaret (2380: märke/modell eldstad + rökkanal, vikt, underlag, installatör, förbränningsluft, grannars tilluftsintag; 2580: våning, rum, ny/befintlig skorsten).
5. Bilagor: kommunens rubriker i ordning -> vilken av våra filer som laddas upp där, krav (ensidig PDF 2380, bara PDF 2580, max storlek), filnamn med kommunens rubrik (t.ex. "Planritning_MASEN6.pdf"). Extra handlingar per kommun: 2380 "Karta som redovisar sökt byggnad" (vår situationsplan/karta med markerad byggnad), CE-intyg/DoP för både eldstad och rökrör.
6. Kontrollplan: uppladdning | kryssruta sotarprotokoll (2380) | inget (2580, sotningsintyg vid slutbesked). Vi genererar bara det kommunen tar emot.
7. Krav och varningar: kommunens egna texter som visas för montören bredvid NVI-resultatet, med ordval ("bör"/"ska"). 2580: "bör mynna över nock" -> varning. 2380: "lägst upp till nock" (ska-formulering) -> varning, starkare. Skala (2580 1:100) -> varning om vi ritar 1:50.
8. Övrigt: fakturareferens obligatorisk (2580), "bifoga bilaga eller kommentar" (2380), avgift/taxa-länk, handläggningsinfo (startbesked 2 år, 2580).

Det montören får per ärende: kommunanpassad zip (rätt filer, rätt namn), en kommunanpassad steg-för-steg-guide (vad som ska klickas i just den kommunens e-tjänst, med förifyllda svar att kopiera), varningar där kommunen avviker från NVI.

Fas 2 (ombud): samma profil styr automatiseringen av inskicket.

Ordning: 568 (kodkartläggning) -> 569 profilformat + flytta de fem pilotkommunerna till profiler utan beteendeändring (spärrtest: samma zip/guide som i dag) -> 570 profiler 2380/2580 + varningar -> deploy.
