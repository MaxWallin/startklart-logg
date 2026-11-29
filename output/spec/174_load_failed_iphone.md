# Session 174 — Utredning (ersätter 173, som kön avvisade): 'Fel: Load failed' när kunden trycker Handlingar i iPhone/Safari

Max 2026-10-17 ca 13:40 svensk tid: i produktionen, iPhone Safari, inga uppladdade filer. På fasadsteget (steg 4) händer inget när han trycker Handlingar, sedan visas 'Fel: Load failed'. 'Load failed' är Safaris TypeError när fetch tappar anslutningen (avbruten anslutning, timeout, för stort svar, 413/502 utan CORS-huvuden eller liknande). Max har godkänt att serverns loggar läses (bara läsning). Ingen kodändring, ingen deploy, inga mejl i den här sessionen.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under DS, DT, DU, exakt de och inga andra.

## DS — serverns loggar (bara läsning)
Kör kommandona under DS i prompten, ordagrant, i ordning. Visa rå utdata (inga hemligheter; maskera allt som liknar token/nyckel/e-post/personnummer). Leta efter anrop till generate-endpointen för eldstad (den som eldGenerate i static/js/eldstad.js postar till) under den senaste timmen (Max tryckte ca 11:30–11:45 UTC): statuskod, svarstid, storlek, och eventuella Traceback, timeout, worker-omstart (SIGKILL, WORKER TIMEOUT, OOM) eller 413/499/502/504 i proxyloggen. Notera också serverns totala timeout-inställningar som syns i utdata. Gissa inte orsak utan utdata.
Nyckelord: Traceback.

## DT — återskapa i WebKit (Safari-motorn)
- Skriv scripts/e2e_174.py (nytt, Playwright). Argument --bas (obligatoriskt). Kör kundflödet för Täby 0160 LAHÄLL 12:9 till fasadsteget och tryck Handlingar, på samma sätt som e2e_prod.py (befintlig skorsten, sadeltak, Testfirma AB, inga filer), i tre varianter:
  1. webkit med p.devices['iPhone 13'] (Safari-motorn, mobil),
  2. webkit desktop 1280x900,
  3. chromium med p.devices['iPhone 13'].
- För varje variant logga till output/e2e_174/<variant>.txt: alla requests efter klicket på Handlingar med metod, URL-väg (utan värdnamn), status, tid i ms, svarsstorlek, samt requestfailed med failure-text; konsolfel; texten i felrutan om den visas; om sista sidan (Handlingar) nås inom 120 s. Skärmbild efter klick + 5 s och vid slut: <variant>_efter.png, <variant>_slut.png.
- Mät också request-storleken (bytes i FormData-body) för generate-anropet.
- Öppna webkit-iphone-bilderna med Read och beskriv.
- Ändra inte e2e_prod.py eller appens kod. Föll den: redovisa, rätta inte.
Nyckelord: requestfailed.

## DU — slutsats och avslut
- Sammanställ: återskapades felet (ja/nej per variant), vad loggarna visar, mest sannolik orsak med belägg ur utdata, och 1–3 förslag till rättning (ingen implementeras).
- Commit 'test(session174): utredning load failed iphone' (bara scripts/e2e_174.py) och push. STATUS.md: kort rad om 174 överst; docs-commit och push. spegla_docs.py.
- granska.py --session 174 --bas d23583d sist, rapporten efter. Skriv ordet granska.
