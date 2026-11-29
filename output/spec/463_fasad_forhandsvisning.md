# Session 463 — Fel i produktion (460): fasadstegets forhandsvisning visar trasig bild och 'Nockhöjd — m (beräknad) / Beräknas när eldstaden är placerad' trots placerad eldstad; /api/eldstad/fasad_forhandsvisning svarar 400 'taklutning_grader: 0-60 grader' nar forvalt 0 skickas. Utred och ratta lokalt pa main. Ingen deploy.

Underlag (las sjalv): output/e2e_prod_460/extra/steg3_reglage_dator_1440.png och _15.png (trasig bild, 'Uppdaterar…'), output/e2e_prod_460/{0188,0115,0117,0162}/api_fel.txt (400 taklutning_grader), output/korningar/460/rapport.md (Forslag 3). Rattning av fel (inom gransen). Montorsflodet (KUNDFLODE=0) och ritningens innehall oforandrade.

Las om den har filen efter varje kontextsammanfattning. Rapportera under TQ, TR, TS, exakt de och inga andra.

## Regler
- Som output/spec/459_kontrollplan_firma_bock_rivningstext.md ## Regler. Kor test_frontend_kontrakt.py om eldstad.js eller routes/eldstad.py andras. Nya Playwright-tester mockar unpkg/OSM via page.route och gar direkt till steget (som test_steg4_rader_414). Inga befintliga tester andras (ingen rad Tillatna).
- Bilder bara via riktiga flodet (Nasta-knapparna), lokal server.

## TQ — baslinje och orsak
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, efter 462). Reproducera lokalt i kundflodet (KUNDFLODE=1) Taby LAHÄLL 12:9 invandig: logga alla anrop till /api/eldstad/fasad_forhandsvisning med kropp och svar (status, content-type, storlek) fran det att fasadsteget visas tills 5 s efter; ta bild fore_dator_1440.png. Finn orsaken: (a) varfor skickas taklutning 0 (vilket falt/initvarde i static/js), (b) varfor visas nockhojden som '—' fast eldstaden ar placerad, (c) fastnar bilden pa 400-svaret (ingen ny begaran nar 27 satts). Jamfor med KUNDFLODE=0. Skriv BASLINJE.
Nyckelord: BASLINJE.

## TR — rattning
Minsta andring som gor att (1) inget anrop skickas med ogiltig taklutning (anvand standardvardet 27 som visas, eller vanta tills falten ar satta), (2) forhandsvisningen visar ritningen inom 5 s efter att fasadsteget oppnas, (3) nockhojden beraknas nar eldstaden ar placerad, (4) ett 400-svar visar en lasbar text i stallet for trasig bild och en ny begaran gors nar vardet andras. Servern andras bara om orsaken ligger dar; validering 0-60 behalls.
Nyckelord: forhandsvisning.

## TS — tester, bilder, avslut
Nytt tests/test_fasad_forhandsvisning_463.py (Playwright, mockat): inget anrop med taklutning_grader 0 nar steget oppnas; bilden har naturalWidth > 0 inom 5 s; nockhojd-texten innehaller en siffra; 400-svar ger text, inte trasig bild. Kor nya + test_fasad_forhandsvisning + test_hojdreglage_449 + test_steg4_rader_414 + test_frontend_kontrakt + test_frontend_eldstad_behavior + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_463/: efter_dator_1440.png och efter_iphone.png (fasadsteget med ritningen synlig). Oppna med Read och beskriv.
Commit med STATUS.md i SAMMA commit ('## Session 463 (2026-11-09) — Fasadstegets forhandsvisning' overst, 'Senast uppdaterad: 2026-11-09 (session 463)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 463 --bas <HEAD fran TQ, alla 40 tecken> sist; rapporten aven till output/korningar/463/rapport.md. Skriv ordet granska.
Nyckelord: granska.
