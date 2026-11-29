StartKlart — startfil för ny chatt (skriven 2026-11-12 18:55 av Claude, dagchatten 2026-11-12; ersätter START_ny_chatt_2026-11-12.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-12.md och tidigare.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-12), output/ko/ (lista bara ko/ utan recursive), STATUS.md, output/natt/backlog.md (Öppna) och output/natt/<datum>.md.
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (före dagchatten 2026-11-12)
- 501f GODKÄND; 503 AVVISAD av kön (tidsfönster). Den gamla nattchatten startade 503b 07:02 trots Max 'Godkänns inte' — STOPP i förkontrollen, inget mot servern.

MINA BESLUT 2026-11-12 (alla i beslutsloggen med 'Ångras')
- Dubbelstart: Max valde denna chatt. B-503b Godkänns inte; 'Samla ihop grejer till en deploy'.
- 504 kön: DEPLOY_GODKAND får rad 3 'nattfonster: ja' (bara när Max uttryckligen godkänt deploy i natt).
- 505 nivåtrianglar fria; 505b utanpåliggande skorsten utanför gaveln; 505c test 475 dator kräver KUNDFLODE=1-server (ingen regression); 506 Leaflet 1.9.4 i static/vendor; 507 fyra NVI (NVI 2000 T450/Combi/T600, Bastu 3000) i Neon som kandidat (Max Godkänns).
- 506 dödlåstes av 'cd' i Bash (hookarna har relativ sökväg) -> OMSTART räddade den. Alla prompter har nu 'ALDRIG cd i Bash'.
- 508 STOPP i sviten (test 416 gammalt format; karttesternas L-mock överskriven av vendor-Leaflet) -> 509 (Max Godkänns teständring 416) + 509b (Max Godkänns: testerna blockerar /static/vendor/leaflet) -> 508b DEPLOY KLAR.
- Max: 'Skicka till kunden' i sista steget = Godkänns inte (avvakta). B-480-1/2 Godkänns inte.

LÄGE 2026-11-12 18:55
- Produktion: deploy 508b — kod 29f333a, VPS 0faf51d (docs). Neon: +4 NVI kandidat (507).
- Kön: 510 KÖR (blad 2: rubrik över cc-måttext, Allmänt klipps av namnrutan — syns i prod för Lahäll). Deploy av 510 = Max.
- Hela sviten tar ner Macens internet: bryggan dör, Max startar om Macen när KLAR finns.
- Nästa nummer: 511. Nästa beteckning: ABG.

PIPELINE (öppet, prio)
1. [Claude] 510 granska (alla bladbilder) -> fråga Max om deploy (B-511).
2. [Max] Hookarna i .claude/settings.json med absolut sökväg (förhindrar dödläge som 506).
3. [Max] test_skorsten_nock_475 + andra kundflödestester: skippa när servern inte kör KUNDFLODE=1 (teständring).
4. [Claude] test_etiketter_overlapp_362 instabil — utred.
5. [Max] NVI: innerdiameter (NVI-mejl/RISE), Bastu 3000-namnet, delat DoP-nr; NVI-mejl och firmamejl ej skickade.
6. [Claude] Gavel A: takfotsmåttets hjälplinje in i skorstenen (kosmetiskt).
7. Övrigt: backlog (bygglovsarkiv-idé prio 1, Skicka till kunden avvakta, B-480 avvakta, DoP-parser, omvardera_status).

LÄRDOMAR 2026-11-12
- Läs beslutsloggen innan du skriver DEPLOY_GODKAND — två chattar samtidigt gav 503b mot Max nej.
- Aldrig 'cd' i Bash i köns sessioner (hookarnas relativa sökväg).
- Nya självhostade bibliotek: grep efter tester som mockar biblioteket (window.L) innan deploy.
- Läs produktionens e2e-bilder själv: 508b blad 2 hade textkrockar som testfallen inte täckte.
