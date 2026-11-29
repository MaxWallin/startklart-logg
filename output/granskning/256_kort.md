# Kort granskning session 256

## COMMITS
bc27853 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-23T14:27:25Z exit=1 bash -c for kod in 0160 0188 0115 0117 0162\; do echo === \$kod ===\; curl -s https://startklart.ai/api/actions/kommunkr
- 2026-10-23T14:27:36Z exit=1 python3 output/e2e_prod_256/extra/kommunkrav.py
- 2026-10-23T14:33:02Z exit=1 bash -c python3 scripts/sok_personnummer.py \&\& python3 scripts/kontrollera_integritet.py
- 2026-10-23T14:35:48Z exit=1 mkdir -p output/korningar/256

## SVITEN
- 2026-10-23T14:24:08Z  2606 passed, 1 skipped, 59 warnings in 1969.22s (0:32:49)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QH — förkontroll
## QI — deploy
## QJ — kontroll i fem kommuner (inget mejl)
AVVIKELSE. Specens Bakgrund-preflight med `channel='chrome'` mot `https://example.com/` och `https://startklart.ai/` (wait_until=domcontentloaded, timeout 30 s) föll med `Page.goto: Timeout 30000ms exceeded` på båda — exakt samma lokala Chrome/Playwright-fel som i session 253. Enligt specen: redovisa ordagrant, AVVIKELSE, fortsätt QK-QM. `scripts/e2e_prod.py` startades inte. Indirekta kontroller via curl/requests: `GET /` HTTP 200 med 3 `data-pilotbox` + pilottexten. `/api/actions/kommunkrav/<kod>` för alla fem (0160, 0188, 0115, 0117, 0162) → `fasadritning_niva_per_rokkanal={befintlig:kravs, invandig:kravs, utanpaliggande:kravs}`. Förväntat: fem gröna körningar + fyra extra kontroller. Fick: 0 gröna körningar (lokal browser kommer inte ut; servern svarar på curl).
## QK — montörsflödet stängt
## QL — dokumenten
## QM — avslut

## FORSLAG
1. Chrome/Playwright-blockaden från min lokala maskin mot internet står kvar sedan 253 — hinder för QJ-kontrollen i varje deploy. Nytta: skarpa produktionskontroller kan göras i framtida sessioner. Risk: felsökning kan kräva att Max öppnar brandvägg eller låter körningen ske från en VPS/remote. Förslag: utred om `scripts/e2e_prod.py` kan köras från VPS:en (eller en separat skarp-dator) så att verifieringen blir oberoende av min lokala Chromium.
2. `kontrollera_integritet.py` rapporterar 48 rader med `endast_ytterdiameter`-flagga som FEL även fast flaggan är dokumenterad — det täcks över andra verkliga fel. Nytta: tystare utdata gör att nya avvikelser syns direkt. Risk: att behandla ett upparbetat sakläge som nytt varje session. Förslag: separera "känt sakläge" från FEL (eller lägg till `--rost`-läge) i en egen session.
3. Preflight-skriptets fallback: när Playwright timeoutar mot både example.com och den egna domänen, skulle preflighten kunna loggra ett tydligt `PLAYWRIGHT_LOKAL_NAT_FEL` + hoppa över e2e-steget med samma AVVIKELSE-utfall — spar en körning. Nytta: snabbare rapport. Risk: att dölja ett faktiskt serverfel. Förslag: lägga in regeln i `scripts/e2e_prod.py` med krav på två oberoende utomhus-värdar.
