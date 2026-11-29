# Session 188 — Utredning: vilka mått om den valda eldstaden har vi god täckning på

Max 2026-10-18 11:45: gör det tydligare att vi har information om den valda eldstaden; föreslå mått att visa när man valt en eldstad (t.ex. verkningsgrad), bara mått med god täckning. Utredning, ingen kodändring i appen. Körs på main. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under GA, GB, GC, exakt de och inga andra.

## GA — läget
Baslinje enligt CLAUDE.md (HEAD = origin/main, visa hashen). Visa med grep var eldstadens data hämtas i steg 2 och vad som visas i dag när man valt modell (static/js/eldstad.js, startklart/routes/produkter.py eller motsvarande; rå utdata). Visa vilka fält DoP-utdraget i handlingarna använder (grep i startklart/generators). Skriv BASLINJE.

## GB — täckning per mått (bara SELECT)
- Nytt skript scripts/eldstad_matt_tackning.py (bara SELECT mot Neon via den vanliga db-modulen, skriver inget). Urval: produkt med typ='eldstad' och status='verifierad' (samma urval som listan i steg 2 använder; visa villkoret ur koden).
- Lista alla nycklar i specs (jsonb_object_keys) med antal produkter där nyckeln finns och värdet inte är null/tom sträng, andel i procent, och tre exempelvärden. Sortera efter andel. Visa hela tabellen rå.
- För de nycklar som betyder något för en kund eller montör (t.ex. nominell effekt kW, effektområde, verkningsgrad %, CO-utsläpp, partiklar/OGC/NOx, rökgastemperatur, vikt kg, avstånd till brännbart material, rökrörsdiameter, anslutning topp/bak, standard EN 13240/EN 16510, Ekodesign, vedlängd, svanenmärkt, utgåva/datum för DoP): ange enhet, rimlighetskontroll (min/max/median, antal värden utanför rimligt intervall: effekt 2-20 kW, verkningsgrad 60-95 %, vikt 30-3000 kg, rökrör 100-200 mm) och om värdet kommer ur DoP eller annan källa (kolumnen kalla / specs-nyckel för källa om sådan finns).
- Räkna också andelen produkter med ett DoP-dokument i tabellen dokument.
Nyckelord: jsonb_object_keys.

## GC — förslag och avslut
- Skriv docs/ref/eldstad_matt_tackning.md: tabellen ur GB, och ett förslag på 4-6 mått att visa i steg 2 efter modellval, bara mått med minst 90 % täckning och utan orimliga värden, med exakt svensk etikett och format (t.ex. 'Nominell effekt 6 kW', 'Verkningsgrad 80 %'), samt hur ett saknat värde visas ('uppgift saknas' eller att raden döljs). Ange källa per mått ('enligt prestandadeklarationen'). Implementera inget.
- Commit 'docs(session188): tackning for eldstadens matt' + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. STATUS.md: rubriken '## ✅ Session 188 (2026-10-18) — ...' överst, 'Senast uppdaterad: 2026-10-18 (session 188)'; test_docs_storlek ska passera (kör bara den testfilen, inte hela sviten).
- spegla_docs.py. granska.py --session 188 --bas <HEAD från GA> sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
