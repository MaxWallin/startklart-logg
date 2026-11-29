# Session 189 — Rutan med eldstadens mått under modellvalet i steg 2

Max 2026-10-18 19:15: Godkänns (1) fem rader under modellvalet: Nominell effekt, Verkningsgrad, Rökgastemperatur, Provad enligt, Prestandadeklaration; (2) Vikt visas när värdet finns, annars döljs raden. Underlag docs/ref/eldstad_matt_tackning.md (session 188). Körs på main. Ingen deploy (kräver Max), inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under GD, GE, GF, GG, exakt de och inga andra.

## GD — baslinje och källan för rökgastemperaturen
- Baslinje enligt CLAUDE.md; HEAD = origin/main (de5e200 väntas), visa hashen. Hela sviten med lokal server: förväntat 2248 passed 1 skipped. Skriv BASLINJE.
- Visa med grep vad kalla_falt 'stos' betyder (docs/ref, scripts som läser in DoP, startklart). Kontrollera med SELECT för 10 slumpvisa produkter att rokgas_temp_c är lika med rokgas_temp_stos_c och visa raderna. Redovisa om värdet kommer ur prestandadeklarationen. Kommer det INTE ur DoP: raden Rökgastemperatur visas ändå men får tillägget '(tillverkarens uppgift)'. Vikt får alltid tillägget '(tillverkarens uppgift)' eftersom källan är katalog/återförsäljare.

## GE — rutan
- Visa med grep vad GET /api/eldstad/modeller returnerar per modell (startklart/routes/produkter.py) och vad steg 2 visar i dag efter modellval (eldSetReadonly för eld-effekt, eld-verkningsgrad m.fl.). Saknas en_standard eller dop_nummer i svaret: lägg till dem (bara läsning av befintliga fält, ingen ny SQL-tabell).
- Ny ruta direkt under modellvalet i steg 2, båda flödena (KUNDFLODE=1 och 0), med designsystemets befintliga klasser och färger. Den visas när en modell valts och byts när modellen byts. Innehåll i denna ordning, en rad per mått, etikett till vänster och värde till höger:
  'Nominell effekt' — '{effekt_kw} kW' (decimalkomma, utan onödiga nollor: 5,5 kW, 5 kW)
  'Verkningsgrad' — '{round(verkningsgrad*100)} %'
  'Rökgastemperatur' — '{rokgas_temp_c} °C' (+ ev. tillägg enligt GD)
  'Vikt' — '{vikt_kg} kg (tillverkarens uppgift)', bara när värdet finns
  'Provad enligt' — en_standard (t.ex. 'EN 16510-2-1:2022')
  'Prestandadeklaration' — dop_nummer
  Under raderna, liten grå text: 'Uppgifterna kommer ur tillverkarens prestandadeklaration.'
- Rubrik på rutan: modellens visningsnamn som i listan. Saknas ett av de fem DoP-värdena (ska inte hända, 100 % täckning): dölj den raden.
- Befintliga fält och vad som skickas till POST /api/generate/eldstad ändras inte. Handlingarna (PDF) ändras inte.
- Nya tester (nya filer): Playwright KUNDFLODE=1, Täby LAHÄLL 12:9, välj en modell med vikt och en utan vikt (hitta dem med SELECT), kontrollera raderna och formatet ('kW', '%', '°C'), att Vikt-raden finns respektive saknas, och att rutan byts vid modellbyte. Samma kontroll en gång med KUNDFLODE=0. Skärmbild output/e2e_189/matt_ruta.png (kundflödet, modell med vikt) och matt_ruta_mobil.png (390 px bred); öppna båda med Read och beskriv.
Nyckelord: Nominell effekt.

## GF — svit
Hela sviten: 2248 passed + nya, 1 skipped, inga ändrade tester. Kör scripts/e2e_prod.py mot http://localhost:8000 för 0160 och 0162 (utan --skicka) till output/e2e_189/; zip.txt och falt_steg4.txt ('forhandsvisning: ok').
Nyckelord: passed.

## GG — avslut
Commit 'feat(session189): eldstadens matt under modellvalet' + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. STATUS.md: rubriken '## ⏳ Session 189 (2026-10-18) — ...' överst, ej deployad, 'Senast uppdaterad: 2026-10-18 (session 189)'; test_docs_storlek ska passera. pilotklart.py, sok_personnummer.py, kontrollera_integritet.py, spegla_docs.py. Servern stoppad. granska.py --session 189 --bas <HEAD från GD> sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
