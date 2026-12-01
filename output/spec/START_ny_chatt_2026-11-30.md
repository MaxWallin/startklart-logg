StartKlart — startfil for ny chatt (skriven 2026-11-30 21:25, uppdaterad 23:10 av Claude, dagchatten 2026-11-30; ersatter START_ny_chatt_2026-11-29.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. Inloggad kartlaggning: aldrig skicka in (BankID bara Legitimera; knappskript stanger Skicka/Signera/Spara/Slutfor/'Signera och skicka in'; avkryssa 'Uppdatera kontaktuppgifterna'). PRODUKTBLAD-regel och DEPLOYPROMPT-regel i LAGE.md.

NATTEN (2026-11-30)
- 706+709 skordaren andra pass (159 eldstadssidor, 122 niva 1-kandidater), ihopslaget 710 (8648e8f). Backup 707/708 OK.

MINA BESLUT 2026-11-30 (alla i beslutsloggen med 'Angras')
- MAX: 1a egen server hogst upp; varningstext 290 Godkanns inte (avvakta). Hetzner CCX13 startklart-ko 37.27.46.167 bestalld.
- Server: 711c installerad (Ubuntu 24.04, ufw bara ssh, anvandare ko, Python 3.12), 712b/713/714 svit pa servern 4585/3 pa ca 14 min (Macen langsammare), 715 testsokvagar 6648d08. Kvar: 444/507 + Playwright-timeout, sedan etapp 2 (kon pa servern). ssh-jobb kraver DEPLOY_GODKAND (Max) + alla kommandon ordagrant i prompten; ordet uvicorn far inte sta i k.sh-kommandon.
- Inloggad kartlaggning (Max BankID) till granska-sidan for alla 10 e-tjanstkommuner: 0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580 (output/spec/kartlaggning_<kod>_2026-11-30.md). Lulea: tre test-PDF:er i utkast (Max Godkanns).
- 716 diff -> 717/717b/717c kundguidens 'Fyll i så här i e-tjänsten' (exakta falt, produktdata, 'Kontrollera:'-forslag, Slutfor) -> DEPLOY 718 (Max Godkanns) PRODUKTION 584a414; efterkontroll 719 OK.
- MAX: produktblad = DoP i produktbladsfaltet om inget separat DoP-falt; Lidingo monteringsanvisning i Produktinformation. Migration 006 + skord Schiedel/Nordpeis parkerade. 720 KLAR 422daa2 (regeln + en sida for alla 10); 720b: fixturdiff OK (stegtextkortningar for en sida bedomda tillatna), svit ej kord -> 720c (bara hela sviten) KOR i natt. Deploy 721 (717-720 som inte ar i produktion: 720) - prompt fran 718 men env-raden med \$ som 701 och (a)-(bg)+(bj) obligatoriska - fragas i morgonchatten.
- Lidingo-sidan: ny skorsten som paverkar yttre utseende kraver bygglov enligt kommunen -> backlog prio 1 (kontrollera).
- Macen hangde sig 15:43-16:15 (appen), Max startade om; kon startade sjalv.

LAGE 2026-11-30 21:25
- PRODUKTION 584a414 (deploy 718). main 422daa2 (720). Nasta nummer 721, beteckning BJQ.

PIPELINE (output/natt/backlog.md)
1. [Kon/Max] 720c gron (output/korningar/720c) -> skriv deploy 721 (720, 422daa2; prompt fran 718 men env-raden med \$ som 701; (a)-(bg)+(bj) obligatoriska; V 7156473 eller 584a414) -> Max Godkanns. 720c ej gron: granska, ratta inom gransen.
2. [Claude] Lidingo: bygglov for ny skorsten som paverkar yttre utseende? Kontrollera profil/formular/guide; Max beslutar.
3. [Claude] Pilotkontroll efter 717-720: etjanst_falt 0123/0163/0186/2380 -> 11/11.
4. [Claude natt] Server: 444/507 + timeout -> svit helt gron pa servern; sedan etapp 2 (kon pa servern, Max loggar in en gang).
5. [Max + Claude] Fas B inloggad kartlaggning: 0191, 0139, 0184, 0183, 0114, 0187, 0380 (kvall med BankID). 2321 Are e-post kvar.
6. [Max] 290 i formularet: varningstext (avvaktar). Pilotstart Taby/Norrtalje.

LARDOMAR 2026-11-30
- Sessioner som regenererar fixturer ska alltid kora om HELA sviten och redovisa fixturdiffen (720).
- Kon avvisar alla ssh/scp/rsync utan DEPLOY_GODKAND och 'Deploy' i forsta raden; hooken kraver kommandona ordagrant i prompten.
- Deploymall: env-raden med \$ (som 701), aldrig kopiera 699-prompten. (a)-(bg) ingar alltid.
- Sokigo: sista knappen heter Slutfor; Open ePlatform (Lulea): 'Signera och skicka in'.
- Tester far inte smalnas (717b tog bort 0188 ur en-sida-testet -> aterstallt i 717c).
