StartKlart — startfil for ny chatt (skriven 2026-12-03 01:15 av Claude, dagchatten 2026-12-02 som fortsatte i natt; ersatter START_ny_chatt_2026-12-02.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. Inloggad kartlaggning: aldrig skicka in. PRODUKTBLAD- och DEPLOYPROMPT-regler i LAGE.md. Regelexpert (433) fore kon for allt som ror regler/kundtext/handlingar.
RATTELSE: ko-prompt maste BORJA med "Session NNN —" (bevakaren avvisar annars, 754). Deploy-ordet star efter, som 730: "Session 730 — Deploy av ...". ssh-jobb kraver DEPLOY_GODKAND (sha256 av prompt.md) + ordagranna kommandon.
OBS: koade sessioner skriver ibland tillbaka beslutslogg.md/backlog.md fran gammal kopia -> skriv loggarna bara nar ingen PAGAR ar aktiv och kontrollera efterat.

MINA BESLUT 2026-12-02 kvall (i beslutsloggen med 'Angras')
- Fas B: profiler + valbara (747-749b, fac9d6c). 0114 Upplands Vasby "Vanta pa ritmotor" -> 753 pilot false (78e2d5f, 17 pilotkommuner).
- Max Godkanns deploy 754 (sha d8554a5a) - AVVISAD av bevakaren pga forsta raden (mitt fel). Rattad prompt output/spec/754_prompt_rattad.md sha c854531b... -> MAX MASTE GODKANNA IGEN.
- 750 utredning: gavelfasad med skorsten over nock finns (fasad blad 2). (a) taktackningsmaterial = 755 klar att koa efter 754. (b) sektionsritning for eldstad 3-4 sessioner (regelrunda forst) - blockerar 0114, 0136 Haninge, 0138 Tyreso.
- 751 mejlpaket underkant (platshallar-PDF, fel kommunnamn). 7 Gmail-UTKAST skapade med Max riktiga bilagor (Ostersund/Danderyd-mejlen), texter regelgranskade, EJ skickade. Solna saknar e-post -> utkastet till info@, Max byter mottagare.
- Fas C (Sthlms lan, 7 kommuner) kartlagd; 756 diff klar; 757 profiler 0127+0138 (pilot false) skriven + regelgranskad.

LAGE 2026-12-03 01:15
- PRODUKTION c56428e (deploy 730). main 78e2d5f. Ko: 754 AVVISAD (KOR kvar, ny prompt inte inlagd), 755 och 757 forberedda utan KOR. Nasta nummer 758, beteckning BNT.
- Ordning: Max Godkanns 754 rattad -> lagg rattad prompt i output/ko/754 (ta bort AVVISAD/KOR forst, eller nytt nummer 758 om bevakaren inte tar om) + DEPLOY_GODKAND -> KOR -> 755 -> 757.

PIPELINE (output/natt/backlog.md)
1. [Max] Godkann rattad deployprompt 754 (sha c854531b).
2. [Max] Skicka/justera 7 Gmail-utkast (Solna: byt mottagare).
3. [Max] Fas C-fragor: Huddinge auto-beslut i guiden ja/nej; Varmdo 'en eldstad per arende'; Nacka-intyget (skorsten >=1 m over taktackning + over nock) - vanta pa ritmotor b?
4. [Claude] 755 taktackning -> 757 Fas C profiler -> 0136/0125/0126/0182/0120.
5. [Claude] Ritmotor del b: sektionsritning eldstad (regelrunda forst).
6. [Claude] Skalor per kommun (Uppsala sit 1:400/fasad 1:100).
7. [Max + Claude] Ko-servern etapp 2 steg 1.

LARDOMAR
- Ko-promptens forsta rad: "Session NNN —" forst, alltid (754).
- Exempelpaket till kommuner ska tas ur riktig generering for ratt fastighet/kommun, aldrig pilotklart-mock (751).
- Kommunmejl: inga skalor/krav som inte stammer med bilagorna (fasad 1:50, sit 1:500).
