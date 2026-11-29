# Session 161 — Stegmätaren visar fasadsteget redan i steg 2, och e2e väntar in fasadförhandsvisningen. Rättning av fel, inom Claudes gräns. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna BL, BM, BN, BO, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, output/korningar/159/rapport.md (Förslag 3), static/js/eldstad.js och static/js/wizard.js först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop.
- Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json ändras inte. Inga texter kunden ser ändras.
- Inget befintligt test får ändras till ny förväntan, tas bort eller skippas. Montörsflödet (KUNDFLODE=0) oförändrat. Inga riktiga mejl, ingen deploy, mot Neon bara SELECT, inga kommandon mot servern. 'Flakigt' är ingen orsak.
- Varje fallet kommando med tid i rapporten. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild är bevis först när du öppnat den med Read och beskrivit den.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## BL — baslinje och återskapat fel
Baslinje enligt CLAUDE.md. Lokal server, KUNDFLODE=1, 0160. Välj Befintlig skorsten i steg 2 och ta skärmbild steg2_fore.png: visa att stegmätaren har 4 steg. Visa också i vilken funktion stegmätaren byggs och var rökkanalvalet hanteras (fil:rad).

## BM — stegmätaren följer rökkanalvalet
När rökkanalen ändras i steg 2 byggs stegmätaren om direkt, så att antalet steg (4 eller 5) stämmer med om fasadsteget kommer (samma regel som eldFasadStegAktivt). Nytt Playwright-test: 0160 befintlig ger 5 steg i steg 2; en kommun/rökkanal utan fasadsteg (om någon finns enligt fasadritning_niva_per_rokkanal; annars visa att alla ger 5 och testa bara att antalet stämmer med eldFasadStegAktivt). Skärmbild steg2_efter.png, öppna och beskriv. Commit 'fix(session161): stegmataren foljer rokkanalvalet'.

## BN — e2e väntar in fasadförhandsvisningen
I scripts/e2e_prod.py: i fasadsteget, vänta tills förhandsvisningens bild har laddats (img.complete och naturalWidth > 0, högst 30 s) innan steg4.png tas; skriv 'forhandsvisning: ok' eller 'forhandsvisning: saknas' till falt_steg4.txt. Kör mot localhost för 0160 och 0162, öppna steg4.png för 0160 och beskriv förhandsvisningen. Commit 'fix(session161): e2e vantar in fasadforhandsvisningen'.

## BO — svit och avslut
Hela sviten mot standardserver (tidigare 2179 passed 1 skipped). STATUS.md session 161 överst enligt dokumentreglerna, commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 161 --bas 6d03325. Skriv därefter rapporten.
