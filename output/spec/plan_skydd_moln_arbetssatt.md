# Plan: backup, skydd, oberoende av Macen, overblick (v2, efter intervju med Max 2026-11-24)

Max svar: mal 3 man = manga kommuner; storsta problem = tappar overblicken; mest mobilen; budget <= 500 kr/man; backlog stadas men Max godkanner; bredd pa dagen + finslipning pa natten; bara stora beslut till Max; hot = en pilotfirma kopierar; inget avtal - tekniskt skydd; INGEN backup pa en gammal Mac; en optimerad struktur (inte fler chattar) med overblick over byggstenarna; StartKlart OS ar borjan.

## Steg 0 - Backup (akut, borjar direkt)
- Kartlagg allt som bara finns pa Macen (kon/launchd, output/ utanfor git, lokal_hemligt, .env, data/, inbox/). Las-bara, Claude.
- Arbetsfiler (utan hemligheter) till ett privat GitHub-repo, automatiskt varje natt. Hemligheter till GitHub Secrets (Max ett klick for inloggning).
- Klart nar: Macen kan forsvinna utan att nagot gar forlorat.

## Steg 1 - Kopieringsskydd, sa nara omojligt som tekniskt gar
Arligt: det testaren ser (formular, PDF:er) kan alltid efterliknas; det vi kan gora omojligt ar att fa ut reglerna, kommundatan och ritmotorn.
- All logik och alla regeltexter pa servern; webblasaren far bara fardiga svar. JS minifieras.
- Kommundata lamnas aldrig ut i klump: API svarar bara for det arende som gors.
- Pilotkod kravs; tak per kod och dygn; logg per kod (hash) -> anvandning per testare.
- Osynligt kod-id i varje PDF + kanariposter i produktregistret = spar om nagot lacker.
- Larm vid monster (manga kommuner/hog takt fran en kod).

## Steg 2 - Overblick: StartKlart OS v2 (live-sida i Claude-appen)
- Byggstenskarta: formular, ritmotor, kommunprofiler, produktregister, mejl/kundflode, ko, server - status och oppna punkter per byggsten.
- Pipeline i dag: pagar / vantar pa Max / klart.
- Kommuner: antal av 290 per niva 0-3.
- Anvandning: genereringar per testare och vecka.
- Uppdateras av Claude efter varje granskning; Max laser i mobilen.

## Steg 3 - Backlogstadning
- Claude foreslar: klart/ersatt (strykes), ideer (egen lista), aktivt (< 60 rader), varje rad far byggsten. Max godkanner listan.

## Steg 4 - GitHub som nav (inom 500 kr/man)
- Testerna kors automatiskt pa varje andring (egen liten testserver/runner, ca 50-100 kr/man) - inte pa Macen.
- Deploy-knapp i GitHub-appen = Godkanns.
- Staging-miljo pa testservern.

## Steg 5 - Kon i molnet
- Sessionerna kors av Claude Code pa testservern/GitHub i stallet for launchd pa Macen. Dagchatten styr via GitHub.
- Macen bara for BankID-kartlaggning.

## Koppling till plan 290 (grundpaket + skillnadsprofiler)
- Plan 290 ar huvudspar (Max mal: manga kommuner) och gar parallellt: steg 2 skillnadsprofiler 11 + datadrivna tester, skordare 3b (9/11), steg 4 niva i formularet (deploy Godkanns).
- Skydd: grundpaketet + 290 skillnadsprofiler ar den viktigaste tillgangen. /api/actions/kommunkrav/{kod} far inte lamna ut hela profilen - bara det formularet behover for vald kommun, med tak per pilotkod (annars kan 290 profiler skrapas med en slinga).
- Backup: _grund.json, profiler, skordarens ra-data och kalibrering versioneras i git (inte bara output/ pa Macen).
- Molnet: skordaren (natt, manadsvis hash-kontroll av 290 sidor) ar forsta jobbet som flyttar till testservern i steg 4-5.
- Live-sidan: byggstenarna Grundpaket och Kommunprofiler visas separat; kommuner per niva 0-3 och avvikelser som vantar pa Max.
- Arbetssatt: profilandringar ar data, inte kod - granskas med datadrivna tester och kan deployas utan full svit nar bara data andrats (fortare).

## Ordning och beslut
Steg 0 -> 1 (parallellt med 2) -> 3 -> 4 -> 5. Max beslutar: deploy, pengar (testserver), inloggning GitHub (Godkanns 2026-11-24). Resten Claude, loggat.
