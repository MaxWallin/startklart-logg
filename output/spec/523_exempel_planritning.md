# Session 523 — Exempel-planritning Lahall 12:9 till kommunmejlet + bildkontroll av 522 genom riktigt flode. Bara lokalt (lokal server), inget mot produktionen. Ingen kodandring, inga commits utom output/.

Bakgrund: Max ska skicka mejl till pilotkommunerna med en exempel-planritning (Lahall 12:9, Taby). Produktionens e2e-ritning (output/e2e_prod_520/paket_g.zip, 2_Planritning.pdf) visar eldstaden 0,0 m och 0,1 m fran ytterväggen i ett hörn, med brandavstandscirkeln over väggen — duger inte som exempel. 522:s skarmbilder (output/e2e_522/) visar steg 1-falten ovanfor resultatbannern och tomma 'Genererade handlingar' — tagna utan riktigt flode.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ADB, ADC, exakt de och inga andra. Resultat i output/exempel_523/.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inget i startklart/, static/, data/, tests/, scripts/ andras. Mot Neon bara SELECT. Inga mejl. Ingen ssh, inget mot startklart.ai. Egna hjalpskript under output/exempel_523/.

## ADB — exempel-planritning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken; a9bf157 eller senare). Starta lokal server med KUNDFLODE=1 (scripts/server.sh). Utga fran Lahall-payloaden i output/e2e_prod_520/kor.py men mot lokal server (pilotkod enligt lokal konfiguration, aldrig utskriven). Placera eldstaden invandigt vid en ytterväg sa att avstanden till de tva narmaste väggarna ar 0,6-1,0 m (las i routes/eldstad.py och eldstad.js vilka falt som styr placering och avstand). Inga innerväggar ritade. En vaning, invandig ny rokkanal ur registret (NVI 3000, sk_produkt_id 5d2268ef-2d06-467a-b86d-269decc8b6a1) eller befintlig skorsten — valj det som ger renast ritning, redovisa valet. Generera via /api/generate/eldstad, spara 2_Planritning.pdf som output/exempel_523/Planritning_exempel_Lahall_12_9.pdf, rendera 150 dpi PNG, oppna med Read och beskriv: matt pa avstanden (ska visa 0,6-1,0 m), brandavstandscirkeln far inte korsa nagon vägg, titel, skala, fastighetsbeteckning med a. Uppfylls inte: justera placeringen (hogst 4 forsok), annars AVVIKELSE med bild.
Nyckelord: Planritning_exempel_Lahall_12_9.

## ADC — 522 genom riktigt flode
Med samma lokala server (KUNDFLODE=1): Playwright genom riktiga Nasta-knappar (mocka unpkg/OSM via page.route som test_steg4_rader_414), manuell eldstad utan vikt, invandig, till sista steget med riktig generering. Skarmbild dator (1440x900) och iphone (390x844) av sista steget till output/exempel_523/banner_dator.png och banner_iphone.png. Oppna varje bild med Read och beskriv: den gula texten 'Om eldstaden väger mer än 400 kg måste du bifoga en konstruktionshandling till din ansökan till kommunen.' synlig, inga steg 1-falt pa sidan, genererade handlingar listade, ingen uppladdningsknapp for konstruktionshandling, och i steg 2 fanns ingen uppladdning av konstruktionshandling (skarmbild steg2_dator.png). Stoppa servern. granska.py --session 523 --bas <HEAD fran ADB> sist; rapporten aven till output/korningar/523/rapport.md. Skriv ordet granska.
Nyckelord: granska.
