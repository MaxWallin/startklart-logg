# Session 688 - Kontrollerat larmtest i produktion: ETT testlarm till LARM_MEJL_TILL. Ingen Deploy, ingen kodandring.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGF, BGG, BGH, exakt de och inga andra.

## Bakgrund
Max 2026-11-29 (chatten, fraga 3 Godkanns): larmet (683, i produktion a743ab7 via 684) ar otestat mot riktig mejlleverans. Ett enda testlarm skickas fran produktionscontainern med larm._skicka (samma vag som ett riktigt larm: _bygg_mejl + skicka_mejl). Pilotkod-id i mejlet = TEST-688 (finns inte, ingen riktig kod paverkas). Inget annat skickas. Max kontrollerar inkorgen.

## BGF - forkontroll (las-bar)
Kor kommandona under BGF i prompten, i ordning. MEJL_TRANSPORT ska vara rest och LARM_MEJL_TILL=finns. Annars: STOPP, inget mer mot servern, bara BGH.
Nyckelord: forkontroll.

## BGG - testlarm (EN gang)
1. Kor BGG-kommandot EXAKT EN GANG. Aldrig om, aven vid fel eller timeout.
2. Redovisa utdata (adresser ar maskerade av sed i kommandot). Raden anrop=klart ska finnas. Rader med '[larm] fel' eller Traceback: redovisa som AVVIKELSE, forsok inte igen.
3. Kor kontrollkommandot under BGG (ERROR/Traceback senaste 10 min) och redovisa.
Nyckelord: testlarm.

## BGH - avslut
Inga commits behovs. Skriv rapporten. Forslag: vad Max ska titta efter i inkorgen (amne 'StartKlart larm: onormal anvandning (pilotkod TEST-688)').
Nyckelord: granska.
