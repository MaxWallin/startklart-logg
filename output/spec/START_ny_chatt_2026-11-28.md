StartKlart — startfil for ny chatt (skriven 2026-11-28 07:45, uppdaterad 20:05 av Claude, dagchatten 2026-11-28; ersatter START_ny_chatt_2026-11-27.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och START_ny_chatt_2026-11-25.md (roll, regler, StartKlart OS-rutin, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut (deploy, pengar, juridik, inloggning, nya kommuner, texter kunden/kommunen ser, data/regler). Testmandat (Max 2026-11-27, LAGE.md) galler.

NATTEN (2026-11-28)
- 673 skordaren (PDF-filnamn, 2380 BAST/CITAT): 69,4 %. 674: parkerat_670/671 arkiverade. Ihopslaget 675, i produktion via 679.

MINA BESLUT 2026-11-28 (alla i beslutsloggen med 'Angras')
- MAX: 1a (skydd forst -> samlad deploy); 2 Godkanns (skordarmal 70 % ersatt av 'inget samre + avvikelser till Max'); 3 Godkanns (0117: 'fasadritning' raknas aven som sektionsritning i skordarens kalibrering); 5 Godkanns (C2d/C2e utgar); 6 Godkanns (C2f); 7 deploy 679 Godkanns.
- 675 ff natt -> main 4f4bf8c. 676 kartlaggning (C2d/C2e lagt varde). 677 parkerat_* bevisat inne, arkiverade.
- 678 C2f: VITLISTA = (), kommunkrav-routen {} (routen kvar som sync-punkt). Svit 4556/0.
- 679 deploy -> PRODUKTION 08e81a3. (bc) {} / (bd) 404 OK. Angras: docker tag fore679.
- MAX: 8 minifiering Godkanns, 9 niva 1 for 290 Godkanns, 10 deploy 682 Godkanns.
- 680 STOPP (78 kallkodstester foll med minifierade filer i repot) -> 681 klassning 78 KALLKOD / 0 BETEENDE, Dockerfile-bygget pa main 353c876 (svit 4563/0).
- 682 deploy -> PRODUKTION 353c876, VPS fd177e3. Serverade js minifierade (1 radbrytning). Angras: docker tag fore682.
- MAX: larm = mejl direkt, halva sparren (6 kommuner / 20 gen per dygn / >10 anrop per minut), mottagare info-adressen, LARM_MEJL_TILL i mejl.env Godkanns, deploy 684 Godkanns.
- 683 larm KLAR a743ab7 (svit 4572/0). 684 deploy -> PRODUKTION a743ab7, VPS da6f0af. Angras: docker tag fore684 + mejl.env.fore684.

LAGE 2026-11-28 20:05
- PRODUKTION a743ab7 (Skydd C2a+C2b+C2c+C2f + minifiering + larm). main = VPS da6f0af (docs). Ko tom.
- Nasta nummer 685, beteckning BFX.

PIPELINE (output/natt/backlog.md)
1. [Claude natt] Niva 1 for alla 290 (Max Godkanns): skordaren for alla kommuner, gren natt/<datum>, rapport med avvikelser till Max. + 0117 fasad=sektionsritning (Godkant).
2. [deploy Max] Alla 290 i formularet (Max valjer varningstext) efter niva 1.
3. [Claude] A-matt-servervalidering prio 2 (eget facit). Larmet otestat mot riktig leverans - foresla kontrollerat test (Max).
4. [Max] Pilotstart Taby/Norrtalje; Mariebergs-mote (Gmail-utkast osant).
5. Migration 006 (produktblad) okord sedan 600 - Max beslutar.

LARDOMAR 2026-11-28
- Morgonchattens dubbelstartskontroll: nattchattens rader/ko-filer med dagens datum raknas inte som dubbelstart.
- Kartlagg skyddsvarde (syns det anda i DOM/natverk?) innan ett skyddssteg specas.
- Minsta andring forst: tom vitlista gav samma skydd som att ta bort routen, utan testdiff (678).
- Deploy tar ca 70 min (svit + e2e); kontroller var 20 min racker.
- Minifiering: tester som strangsoker kallkod faller med minifierade filer i repot - minifiera bara i bygget; klassa fel KALLKOD/BETEENDE (680/681).
- Bryggan kan ge 'upload failed' i timmar; listning fungerar - forsok igen per timme, en notis racker.
