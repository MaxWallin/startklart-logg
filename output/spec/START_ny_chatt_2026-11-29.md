StartKlart — startfil for ny chatt (skriven 2026-11-29 21:30 av Claude, dagchatten 2026-11-29; ersatter START_ny_chatt_2026-11-28.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. NY REGEL (LAGE.md): inloggad kartlaggning - en ansokan skickas ALDRIG in (BankID bara Legitimera, knappskript, stopp fore Skicka).

NATTEN (2026-11-29)
- 685: skordaren for alla 290 + regel 0117 (153 eldstadssidor, 120 niva 1-kandidater). Ihopslaget 686.

MINA BESLUT 2026-11-29 (alla i beslutsloggen med 'Angras')
- MAX: 1c A-matt-servervalidering hogst upp; 2 Godkanns (120 niva 1, 170 niva 0 med varning - varningstext EJ vald); 3 Godkanns (larmtest - levererat TEST-688 i inkorgen).
- 687 + 689 (matt fran oklampad placering; 689/690 STOPP av live_server/Neon-miljofel, 691 gron 4588/0) -> deploy 699 PRODUKTION b7752e0 (Max Godkanns), 701 efterkontroll OK (env + (a)-(bg)). Angras: docker tag fore699.
- GitHub-token gick ut -> Max fornyade, ny post i Nyckelhanteraren + git-credential-osxkeychain i behorighetsstyrningen.
- 693 kartlaggning 290 i formularet (plan N1-N4 i output/kartlaggning_693/plan.md; pilotprofilerna behaller niva). Ej startad - Max prioriterade kartlaggning/backup.
- MAX: inloggad kartlaggning: forst de 11 helt klara, sedan norra Sthlm + Uppsala, sedan efter smahus (0180 exkluderad). Plan output/spec/plan_kartlaggning_inloggad.md. 694 inventering (luckor per kommun), 695 pilotkontroll 7/11 (0123/0163/0186/2380 saknar etjanst_falt i data/byggr), 696 7 testfastigheter. Blankettkommuner kartlaggs av Claude utan BankID (Godkanns).
- MAX: Macen kan ga sonder -> backup hogsta prio. output/ var helt gitignorerad. Nu: textpaket i claude.ai-projektet backup_2026-11-29/ + privat repo startklart-logg (34eafdb) + skript f7ea16f; nattligt jobb enligt output/spec/mall_backup_natt.md.

LAGE 2026-11-29 21:30
- PRODUKTION b7752e0. main f7ea16f (= origin). Ko tom. Nasta nummer 705, beteckning BHU.

PIPELINE (output/natt/backlog.md)
1. [Claude natt] Nattlig backup (mall_backup_natt.md) - varje natt, sist.
2. [Max + Claude] Inloggad kartlaggning fas A (Taby hela; Vallentuna, Osteraker, Lidingo, Lulea, Danderyd, Sollentuna, Norrtalje, Ostersund, Jarfalla till sidan fore Skicka; Are e-post) - Max sager 'start'.
3. [Max] Full kopia av Macen (binart + hemligheter) + paminnelse token.
4. [Claude dag] etjanst_falt for 0123/0163/0186/2380 efter kartlaggningen (Max ser texten) -> pilotkontroll 11/11.
5. [Claude + Max] 290 i formularet N1-N4 (varningstexter av Max).

LARDOMAR 2026-11-29
- Skriv promptar med kvoterad heredoc ('EOF') och diffa serverrader mot senaste fungerande prompt (699: \$ tappades -> env-kontroll pa fel maskin).
- Push kan ta > 120 s: timeout 600000 ms i promptar.
- Stor forsta push over HTTPS: lokal http.postBuffer 500 MB.
- live_server-timeouter = miljo (Neon/natverk), inte kod; kor om senare.
- Sakerhetskontroll fore backup fangade Chrome-natloggar (output/natdiagnos) - exkluderas for alltid.
