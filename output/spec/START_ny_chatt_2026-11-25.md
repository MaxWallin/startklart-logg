StartKlart — startfil for ny chatt (skriven 2026-11-25 ca 17:50, uppdaterad 22:15 av Claude, dagchatten 2026-11-25; ersatter START_ny_chatt_2026-11-24.md)

DU AR
Som i START_ny_chatt_2026-11-16.md (roll, regler, LARDOMAR galler). Spara tokens. Attefallshus utanfor scope. Max vill bara ha STORA beslut (deploy, pengar, juridik, inloggning, nya kommuner); resten tar Claude och loggar. Max jobbar mest i mobilen och ofta UTAN atkomst till Macen.

NYTT: STARTKLART OS (https://claude.ai/artifact/GeE6KcmCGPax564HH7jdBK, privat, db)
- Max primara fonster. Flikar: Vantar pa dig (beslut Godkanns/Godkanns inte), I dag, Kommentera sajten, Kommuner, Byggstenar, Backlog.
- RUTIN for varje chatt (natt/morgon/dag), vid start OCH vid varje kontroll: las med ArtifactData collection 'beslut' (status vantar/godkanns/godkanns_inte + besvarad), 'andringar' (status ny -> skriv forslag + status 'forslag'; godkand -> session som andrar texten), 'backlog' (max='stryk' -> flytta raden till arkivet). Logga Max svar i beslutslogg som 'Max (StartKlart OS <tid>)'.
- PRIO = ORDNINGEN I OS-BACKLOGGEN (Max 2026-11-25): Max drar rader upp/ned; falt 'ordning' (lagst = hogst prio). Valj alltid nasta arbete efter lagsta 'ordning' bland klass aktiv/vantar_max som Claude kan gora (natt: bara nattbart). Nya rader laggs med ordning efter sista aktiva och Max informeras; klara rader far klass 'klar'. Spegla ordningen i output/natt/backlog.md vid brytpunkt.
- Efter varje granskning: uppdatera lage/idag (rader: status pagar/vantar/klar/nasta, vad, detalj i klarsprak) och vid behov byggstenar/lage/kommuner. Nya stora beslut laggs som dokument i 'beslut' (status vantar) + PushNotification.
- Kommentera sajten bygger pa sajt.json (index.html + main.css + JS-texter ur main ffc360d). Byggs om med scratchpad-skriptet bygg_sajt.py nar static/ andras (finns inte efter ny session: skriv om efter monster i beslutsloggen 2026-11-25 09:30).

NATTEN (2026-11-25)
- 627/627b skordare 3b (9/11 verifierad) -> ihopslagen i 628 morgonen.

MINA BESLUT 2026-11-25 (alla i beslutsloggen med 'Angras')
- Max: prio 1 = kopieringsskydd. 630 kartlaggning -> 631/632/632b -> deploy 633 STOPP (svit 39 fel: request-parameter + cacheversion) -> 633b/633d rattning -> 633c STOPP (min spec missade 0d3cb2e) -> 633e PRODUKTION 0bec146 (Max Godkanns i OS).
- Max: plan 290 steg 2 -> 635/635b/635c -> deploy 636 PRODUKTION aadd9ec (Max Godkanns i OS 17:24). Kommunfiler 30-41 rader, alla 11 oforandrade.
- Max: StartKlart OS v2 byggd i dag; backlog stadad 370 -> 38 rader (Godkanns i OS), gamla i output/arkiv/backlog_klara.md.
- Max: repot startklart-logg ar PUBLIKT (629 STOPP korrekt) - Max gor det privat i kvall; 629b kors forst nar Max sagt 'privat'. R2: avvakta.

LAGE 2026-11-25 17:50
- PRODUKTION aadd9ec (+ docs), VPS = main efter 636 docs. Ko tom. Nasta nummer 637, beteckning BAF.
- Miljo pa servern: SPAR_SALT + TAK_UNDANTAG (e2e-pilotkodens id) i /opt/startklart-secrets/mejl.env. [spar]-logg per generering finns nu -> anvandning per testare kan raknas (las-bara i nasta deploy).

KVALLEN 2026-11-25 (efter 17:50)
- 637 + 637b skordaren: eldstadsspecifik sida 8/10 (0163 robots), bilagetraff 72 %. Kvar: 0186 Lidingo (las aven h2/h3 i ar_eldstadsspecifik), 2380 Ostersund (ingen eldstadslank - leta kandidat). NATTBART, gren natt/<datum>.
- 638 + 638b Skydd C1 pa main (402a4cd): rivningens klassning pa servern (/api/rivning/klassificera), facit 84/84, svit 4441 gron sa nar som tva test som 638b ratade.
- Deploy 639 SKRIVEN (output/ko/639, prompt sha256 51764fc74775f5168b050d13aac2a6dab78d529b9b6a8425211ed4d97ddb70ab) UTAN DEPLOY_GODKAND/KOR. Beslut b-2026-11-25-639 i StartKlart OS. Godkanns -> kontrollera sha pa Macen, skriv DEPLOY_GODKAND (sha256 + tid) + KOR (efter 07:00 om kon kraver dagfonster). INGA commits pa main fore 639 (commitregel '638' eller docs:).
- Andringar i OS: a-bya-1 GODKAND (Max 17:48) och amwwedral (Vald byggnad: bara byggnadstyp + byggnadsarea; forslag skrivet, vantar Max). Efter deploy 639: en session som andrar index.html (sbc-bya-hint + eld-sel-bya-hint enligt forslaget; ev. Vald byggnad-rutan om Godkanns), satt andringarna till status 'infort' efter deploy.
- Max prioriterade om backloggen 19:15: 1 Skydd del C (C2 avstand efter 639), 2 Are inloggat (Max BankID), 3 Anvandning per testare (las-bart i 639), 4 pilotkontroll 2380/2580 (scripts/pilotklart.py MATRIS ar hardkodad och config/testfastigheter.csv far inte roras - foresla datadriven MATRIS ur las_profil), 5 niva 2-val (Max), 6 skordaren.
- Nasta nummer 640, beteckning BAW.

OBESVARADE FRAGOR TILL MAX (i StartKlart OS)
- BYA-texten (andring a-bya-1, forslag: 'Byggnadsarea (BYA) ar husets yta pa marken. Den kan skilja sig nagot fran boarean.' i index.html sbc-bya-hint + eld-sel-bya-hint).
- R2-backup (vantar). startklart-logg privat (Max klick i kvall).

PIPELINE (output/natt/backlog.md, samma i OS)
1. [Claude natt] Skordare: Lulea pressrum, Sollentuna robots, bilagerubriker per profil (mal 11/11).
2. [Claude] Plan 290 steg 3: niva 1 for fler kommuner; steg 4 alla 290 i formularet (deploy Max).
3. [Claude] Skydd del C: regellogik till servern + minifiering; larm vid onormal anvandning; kod-id i kundguiden (bara via chatten, CLAUDE.md).
4. [Claude] Anvandning per testare i OS (las [spar]-raderna las-bart i nasta deploy).
5. [Max] Pilotstart Taby/Norrtalje - riktiga anvandare saknas.

LARDOMAR 2026-11-25
- Andras route-signaturer: kor ALLA testfiler for de routes (mejl/kundflode), inte bara riktade (633: 39 fel).
- FastAPI: 'request: Request' utan default; Depends-yield med ContextVar gar inte i threadpool - satt contextvar inline.
- Deployspec: lista V..HEAD med regel (t.ex. '635' i meddelandet eller docs:) i stallet for uppraknade hashar ur minnet (633c).
- Kartlaggning/omskrivning kan fa 'Status OK' utan att na malet (635): ange matbart mal i specen (t.ex. under 40 rader).
- Bevakaren skriver AVBRUTEN efter fullbordade sessioner (633b, 633e, 635b, 635c) - las rapport.md, inte ko-filen.
- Koordningen ar lexikografisk: 633c kors fore 633d - lagg inte KOR pa en senare deploy innan dess forutsattning ar KLAR.
