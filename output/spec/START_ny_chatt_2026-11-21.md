StartKlart — startfil for ny chatt (skriven 2026-11-21 ca 18:30 av Claude, dagchatten 2026-11-21; ersatter START_ny_chatt_2026-11-20.md)

DU AR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FORST I VARJE NY CHATT, LARDOMAR galler oforandrat). Max 2026-11-15: spara tokens.

NATTEN (fore dagchatten 2026-11-21)
- 576 KLAR pa natt/2026-11-21 (e2e_prod --befintlig-hojd, PID-las svit.sh). Ihopslagen i 577 (merge 2cc3c85), i produktion via 585.

MINA BESLUT 2026-11-21 (alla i beslutsloggen med 'Angras')
- Max 08:12: prio 1 = genomforing i tak (forslag A); deploy 575 Godkanns -> 575 STOPP i AOT (574 hojde inte ?v=) -> 578 ?v= -> Max 09:05 deploy 579 Godkanns -> PRODUKTION e25eb69 (8 pilotkommuner).
- Max 08:25: Lidingo 0186 'Produktinformation' = tillverkarens produktblad + monteringsanvisning (eldstad + skorsten) -> 586.
- 577 genomforing i tak som eget steg (eldstad last, gummiband, 'X m mot <vaderstreck>', Rakt ovanfor, stora Ja/Nej). 580 bredd 375/valt lage/hjalptext; 581 sex steg alltid (580 doljde fasadsteget - aterstallt); 582 bara aktiv stegetikett pa mobil; 583/584 testrattningar (KUNDFLODE-lacka, floden via nya steget).
- Max 17:08 deploy 585 Godkanns -> PRODUKTION f90089d, svit 4088/0, (a)-(ab) OK.

LAGE 2026-11-21 18:30
- Produktion f90089d. Ko: tom. 586 STOPP (produktblad finns inte i registret; monteringsanvisning bara Premodul 130/150/200 skorsten). Nasta nummer 587, beteckning AQE.

OBESVARADE FRAGOR TILL MAX
- Lidingo produktinformation: migration (doktyp produktblad eller anvand manual) + skordning av produktblad/monteringsanvisningar fran tillverkare - Godkanns? Annars behalls konstruktionshandling.
- Geotorget-scope Ostersund/Lulea - inte verifierat.

PIPELINE (oppet, prio)
1. [Max] Lidingo produktinformation: migration + skordning (se output/korningar/586/rapport.md Forslag).
2. [Claude, Max ser] Fasadvarningen visar varfor (NVI-fall, lutning, avstand till nock).
3. [Claude, Max ser] Fasad: A-matt-etikett nar genomforingen ligger vinkelratt mot fasaden (projicerat matt).
4. [Claude] Kommunprofiler steg 3-4: Ostersund 2380, Lulea 2580.
5. [Claude natt prio 2] svit.sh: egen server KUNDFLODE=0, vagra annars; granska.py --bas pa natt-gren.
6. [Max] Output-volym i docker-compose (AVVIKELSE varje deploy); sparrhooken lang Tillatna-lista; Mina ombud; pilotstart.

LARDOMAR 2026-11-21
- Andras stegflodet: kor ALLA testfiler som anvander eldWizStep/#eld-btn-gen/#eldp4f/stegmataren i granskningen, inte bara de som namns i specen (577 brot 20 tester som syntes forst i svit).
- Svit kan smittas av en kvarstaende lokal server med KUNDFLODE=1 (583: 17 fel). Deployspecen 585 kontrollerar KUNDFLODE fore sviten.
- Varje andring i static/js|css kraver ?v=-hojning i samma session (575 STOPP).
- Bryggan till Macen tappar ibland (09:40, 12:55): en retry, sedan PushNotification; Max startar om appen/datorn.
- Specar for UI: lagg alltid till 375x812-skarmbild och scrollWidth-test.
