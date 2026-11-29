StartKlart — startfil for ny chatt (skriven 2026-11-23 ca 00:25 av Claude, dagchatten 2026-11-22; ersatter START_ny_chatt_2026-11-21.md)

DU AR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FORST I VARJE NY CHATT, LARDOMAR galler oforandrat). Max 2026-11-15: spara tokens.

NATTEN (fore dagchatten 2026-11-22)
- 587 KLAR natt/2026-11-22 (svit.sh vagrar vid KUNDFLODE=1-server), ihopslagen (588), i produktion via 600.

MINA BESLUT 2026-11-22 (alla i beslutsloggen med 'Angras')
- Max: prio 1 fasadvarningen visar varfor (589); A-matt projicerat (590); Entreprenor bara foretagsnamn (591, kopia-mejl till montor forsvinner).
- Deploy 593 STOPP (kontraktstest -> 597), 598 STOPP (test 475 timing -> 599), Max Godkanns 600 -> PRODUKTION 7ed4ec6.
- Max: Ostersund + Lulea fore produktblad; Lulea fasad alltid 1:100. 595/595b Ostersund (officiellt_namn 'Östersunds kommun', 'Lidingö stad'), 596 Lulea, 602b/602c Lulea plan 1:100 (byggnaden roteras till huvudaxeln vid strikt skala).
- Max: kommunspecifika handlingar, 'efterfragat + nodvandigt'; kontrollplan bort 2380/2580, kvar 0117/0160/0188 (Godkanns); situationsplan behalls; Danderyd Broschyr + Ostersund Produktbeskrivning ska fa produktblad nar de finns. -> 602.
- Max Godkanns sparrhooken: tillatna testandringar slapps igenom + loggas (603).
- Max 22:05: 'kor sa langt du kan i natt, jag behover inte godkanna nagot' - Claude tolkade: allt utom deploy.
- 594 produktblad: 71 Contura (mattskisser + broschyrer), lokal modellmatchning 88 %. Avvikelse 1066 MB nedladdat.

LAGE 2026-11-23 00:25
- Produktion 7ed4ec6, VPS ae3138f. main 49e740e (594-603 ej deployade). Ko tom. Nasta nummer 605, beteckning ASZ.
- Deploy 604 SKRIVEN: output/ko/604/prompt.md sha256 a62ffa5e8930b0201e6a6f4cb01c1adb901028adc1772b0181bfc27d1789986b, UTAN DEPLOY_GODKAND/KOR. Kontrollera sha och att main fortfarande ar 49e740e (eller bara docs) innan Max fragas.
- Visa Max Lulea-planritningen (output/korningar/602c/planritning.png) och Ostersund fasad (output/korningar/595b/bilder/2_Fasadritning_blad_01.png) med fragan.

OBESVARADE FRAGOR TILL MAX
- Deploy 604 Godkanns? (594-603: Ostersund, Lulea, kommunspecifika handlingar, sparrhook, produktbladsverktyg)
- Ar Conturas mattskisser ratt som 'produktblad' (Ostersund Produktbeskrivning, Danderyd Broschyr, Lidingo Produktinformation)?
- Attefall-routen skriver ut montorens namn/telefon/e-post - samma som 591?
- Output-volym (601, Godkanns 2026-11-22): las-bara inspektion av docker-compose forst.

PIPELINE (oppet, prio)
1. [Max] Deploy 604.
2. [Claude] 601 output-volym: las-bara serverinspektion -> andring (Max Godkanns redan).
3. [Claude] Produktblad steg 2: Schiedel, Nordpeis (EPREL), Jotul; sedan migration 006 + inlasning i Neon (Max) och koppling 0186/2380/0162.
4. [Claude] Produktion: 1 ERROR/Traceback efter deploy 600 - las raden.
5. [Claude natt] dod kod test_etjanst/test_karta_byggnader_255, teckenforklaring planritning klipps, eldFasadStegOppnas dubbelanrop, granska.py natt-gren, MEJL_TRANSPORT-fixture.

LARDOMAR 2026-11-22
- Deployspecens STOPP-regel listar kanda instabila tester (362, 475) som far koras om seriellt EN gang.
- Tas formularfalt bort: kor test_frontend_kontrakt i granskningen.
- Kommunsessioner: bilder med riktig Lantmateriklient (595/596 mockade = 'Testdokument'/ej verifierat).
- Strikt skala kan ge 'ryms inte' for vridna byggnader -> rotation (602c).
- AVBRUTEN 'processen finns inte' efter fardig session = bevakarbugg; las rapporten.
- Commits pa main efter att deployspecen skrivits gor dess commitlista inaktuell -> uppdatera spec + sha.
- Macen onabar 17:33-17:54: en retry, PushNotification, ny kontroll.
