StartKlart — startfil for ny chatt (skriven 2026-11-27 ca 17:15, uppdaterad 22:00 av Claude, dagchatten 2026-11-27; ersatter START_ny_chatt_2026-11-26.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och START_ny_chatt_2026-11-25.md (roll, regler, StartKlart OS-rutin, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut (deploy, pengar, juridik, inloggning, nya kommuner, texter kunden/kommunen ser, data/regler).
NYTT MANDAT (Max 2026-11-27, LAGE.md): testforvantningar som foljer en godkand andring eller en andring inom gransen andras utan att fraga. Faller ett test av annat skal = regression -> ratta koden. Tester tas aldrig bort/hoppas over for gront. Varje testandring redovisas med diff.

NATTEN (2026-11-27)
- 653 skordaren (sok_kommun.py, bilagetraff 69,4 %), 654/655 vakt.py-regex for suffix-sessioner. Ihopslaget i 656 (main 3b1769e).

MINA BESLUT 2026-11-27 (alla i beslutsloggen med 'Angras')
- Max: 'Samla deploy, prioritera kopieringsskydd'. Testandringar C2a + 647/648 Godkanns; 21 extra registret-tester Godkanns; testmandatet ovan.
- 657 pilotkontroll datadriven (11 kommuner). 658/660/662 STOPP (testlistor) -> 664 KLAR (647/648). 659/661 STOPP -> 663 KLAR (C2a; test_sidnamn_532 instabilt, vantan i testet).
- Deploy 669 (C2c) Godkanns -> PRODUKTION 73badda.
- Deploy 665 AVVISAD (forsta raden saknade 'Deploy') -> 665b Godkanns -> PRODUKTION d65af5a (C2a, Vald byggnad/BYA, inget registret, skordare, vakt, pilotkontroll). Svit 4509/0, prodkontroller (aw)/(ax) OK.
- 666 C2c STOPP (regelsparren) -> Max Godkanns kanda_forekomster -> 667 STOPP (fel godkannande-id) -> 668 KLAR main 73badda.
- Deploy 672 (C2b) Godkanns -> PRODUKTION bec139b.
- Gmail-utkast till mattias@mariebergs.com: digitalt mote mandag 30/11, onsdag 2/12 eller torsdag 3/12 kl 11.00 (ej skickat; Max skickar).

LAGE 2026-11-27 22:00
- PRODUKTION bec139b (deploy 672 Skydd C2b, Max Godkanns 21:04; svit 4550/0, prodkontroller OK). VPS 80f71c6 (docs). Skydd C2a + C2b + C2c i produktion.
- Ko tom. main = produktion (+ docs).
- Nasta nummer 673, beteckning BEN.

PIPELINE (output/natt/backlog.md)
1. [Claude] HOGST PRIO kopieringsskydd: C2d (granser), C2e (skorstenbredd-text), ovriga ELD_KOMMUNKRAV-konsumenter i JS (671 forslag).
2. [Max] Minifiering (esbuild i Dockerfile) efter C2d/C2e; [Claude] larm vid onormal anvandning.
4. [Claude natt] Skordaren: PDF-filnamn som bilageindikation, 2380 via sok_kommun.py; mal 70 % omprovas.
5. [Claude + Max] Niva 1 for alla 290; [deploy Max] alla 290 i formularet.
6. [Max] Pilotstart Taby/Norrtalje; Mariebergs (Mattias: mote nasta vecka; Sollentuna-utkast).
7. [Claude natt] Stada output/parkerat_647_648/, parkerat_651/, parkerat_666/ (allt inne i main).

LARDOMAR 2026-11-27
- Granska alltid att sviten kordes EXAKT EN GANG och att inga reservvagar/dynamiska nycklar kringgar sparrtester (670).
- Deployprompt: forsta raden MASTE innehalla 'Deploy' (versal), annars AVVISAD.
- 'Tillatna testandringar:' = fullstandiga filnamn (tests/x.py); hooken laser inte hanvisningar till specen.
- 'Regelandring godkand: _kanda_forekomster' - id ar filnamnsbaserat, inte sessions-id.
- Parkerade patchar: git diff origin/main (inte delta mot tidigare patch).
- Skriv aldrig 'Max Godkanns' i en spec/prompt fore Max svar (verktygsspärren nekar).
- Fragan om testandringar behovs inte langre (mandat), men regelfiler (data/regler) kraver fortfarande Max.
