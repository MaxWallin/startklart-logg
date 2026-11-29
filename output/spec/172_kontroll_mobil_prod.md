# Session 172 — Kontroll: fasadsteget i mobil (375 px) mot produktionen, med förhandsvisningen inväntad

Claudes beslut (kontroll, inom gränsen). Ingen kodändring, ingen deploy, inga mejl, inga kommandon mot servern. Bara GET/webbläsare mot produktionssidan, samma adress som e2e_prod.py använde med --bas i session 171 (DM).

Skäl: output/e2e_prod_171/mobil_375.png visade 'Nockhöjd — m (beräknad)' och en förhandsvisning som inte laddat (bildens alt-text syns). På desktop gav falt_steg4.txt 'forhandsvisning: ok' i alla fem kommuner. Troligen togs skärmbilden för tidigt (171 patchade e2e_170._till_eldp4f mot produktion). Det ska prövas, inte antas.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under DQ, DR, exakt de och inga andra.

## DQ — mobilkontroll mot produktionen
- Skriv scripts/e2e_172.py (nytt skript, Playwright chromium headless). Ta adressen som argument --bas (obligatoriskt). Viewport 375x812 och 390x844. Kundflödet för Täby 0160 LAHÄLL 12:9 till fasadsteget (steg 4) på samma sätt som e2e_prod.py gör (befintlig skorsten, sadeltak, Testfirma AB). Ändra inte e2e_prod.py, e2e_166.py eller e2e_170.py.
- I steg 4: vänta högst 20 s på att förhandsvisningens img har naturalWidth > 0 och att raden Nockhöjd innehåller en siffra. Logga hur många sekunder det tog.
- Spara output/e2e_172/mobil_375_vantat.png, mobil_390_vantat.png och output/e2e_172/resultat.txt med en rad per viewport: 'vp375 nockhojd: X m, forhandsvisning: ok|saknas, sekunder: N' (X ordagrant ur sidan).
- Spara också konsolens fel (page.on('console') typ error) och misslyckade nätverksanrop (status >= 400) under steg 4 till output/e2e_172/konsol.txt.
- Öppna båda PNG med Read och beskriv: takformsrutorna, raden Nockhöjd, förhandsvisningen.
- Kör en gång till med 2 s väntan i stället för 20 s (bara 375) till mobil_375_2s.png för att visa om tidpunkten förklarar 171-bilden.
- Saknas förhandsvisningen även efter 20 s: AVVIKELSE, beskriv konsol och nätverk, rätta inget.
Nyckelord: naturalWidth.

## DR — avslut
- Inga tester ändras. Kör bara tests/test_takform_mobil.py (ska passera). Ingen hel svit behövs (ingen kodändring i appen).
- Commit 'test(session172): mobilkontroll mot produktion' (bara scripts/e2e_172.py) och push. STATUS.md: kort rad om session 172 överst; docs-commit och push. spegla_docs.py.
- granska.py --session 172 --bas 8df323d sist, rapporten efter. Skriv ordet granska.
