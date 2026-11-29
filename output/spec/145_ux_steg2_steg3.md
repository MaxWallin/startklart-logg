# Session 145 — UX i steg 2 och 3: åtgärdstexter, fastighetstyp som bildkort, våningar under Fastighet, färre rökrörsval, rum som knappar, våningsplan vid planritningen. Godkänd av Max i chatten 2026-10-14 18:45.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AK1–AK8, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och docs/ref först. Hitta filer med grep. All körning via bash scripts/k.sh.
- Ändringarna gäller BÅDA flödena (KUNDFLODE=1 och KUNDFLODE=0) — Max beslut 2026-10-14. Det ersätter regeln om oförändrat montörsflöde för just dessa fält.
- Värdena som skickas till servern ändras INTE: atgard ('installation'/'vasentlig_andring'), byggnadstyp_etjanst ('enbostadshus', 'tvabostadshus', 'flerbostadshus', 'fritidshus', 'annat'), antal_vaningar, eldstad_vaning, rum (fritext), rökrörsdiametern i mm. Ingen backend-, generator- eller kommunfil ändras (startklart/, data/byggr/*.json, kundguide_layout.py orörda).
- Befintliga tester: får bara ändras där de väljer ett av de ändrade fälten i sidan (selektorer/klick). Värdet som testet förväntar sig hos servern eller i handlingarna får inte ändras. Varje ändrat test listas i rapporten med före/efter-rad och skäl. Inget test tas bort eller skippas.
- HTML i ren UTF-8 (å/ä/ö direkt). JS: enkla citattecken. Högst 60 rader per Write eller Edit.
- Inga riktiga mejl, ingen deploy, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

## AK1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AK2 — åtgärd
static/index.html, #eld-atgard: knapptexterna blir exakt 'Nyinstallation av eldstad' och 'Väsentlig ändring av befintlig eldstad'. data-value oförändrade. Knapparna ska rymmas på 390 px bredd (radbryt i knappen hellre än horisontell scroll).

## AK3 — fastighetstyp som bildkort
#eld-byggnadstyp (select) ersätts av en rad med tre klickbara kort med enkla, moderna linjeikoner som inline-SVG (egna ikoner, ingen extern resurs): 'Villa/småhus' (värde enbostadshus, FÖRVALT), 'Fritidshus' (fritidshus), 'Flerbostadshus' (flerbostadshus). Under korten en textlänk 'Tvåbostadshus eller annat' som visar två små knappar 'Tvåbostadshus' (tvabostadshus) och 'Annat' (annat). Rubriken blir 'Fastighetstyp'. Valt kort markeras som seg-btn active (aria-pressed). Värdet läses via en funktion som ersätter document.getElementById('eld-byggnadstyp').value på båda ställena i eldstad.js (rad ~604 och ~897) och vid återställning (~1376-1400) sätts förvalet. Behåll ett dolt <input id='eld-byggnadstyp'> som hålls i synk, så att befintlig kod och e2e som läser .value fungerar.

## AK4 — antal våningar under Fastighet
#eld-antal-van flyttas från kortet Eldstad till kortet Fastighet, under fastighetstypen. Beteendet oförändrat (1, 1½, 2, 3+; förval 1).

## AK5 — rökrörsdiameter
#eld-rokror-seg får exakt knapparna 100, 150, 200, Annat. 150 är förvalt när registret inte anger något. Anger registret ett värde som inte är 100/150/200 (t.ex. 130): välj Annat, visa fältet med värdet ifyllt och badgen 'ur registret' (befintlig logik rad ~1532-1553 anpassas). Återställning (~1398, ~1580) sätter 150.

## AK6 — rum som knappar
#eld-rum (text) ersätts av knappar: Vardagsrum (FÖRVALT), Kök, Sovrum, Hall, Annat. Annat visar ett textfält. Värdet som skickas som rum är knappens text (t.ex. 'Vardagsrum') eller fritexten. Behåll ett dolt <input id='eld-rum'> i synk (befintlig kod läser .value).

## AK7 — våningsplan vid planritningen
#eld-van-block ('Eldstaden placeras på') flyttas från steg 2 till steg 3, direkt under rum, som knappar 'Bottenvåning' (förvald) / 'Övervåning' i stället för select. Visas när antal våningar inte är 1 (samma villkor som i dag, eldUpdateVaningar). Behåll dolt <select id='eld-vaning'> eller motsvarande så att .value fungerar.

## AK8 — riktig körning, svit, dokument, avslut
Starta servern lokalt (KUNDFLODE=1). Playwright-körning för 0160 LAHÄLL 12:9 genom steg 2 och 3 med förvalen orörda, till output/e2e_145/: steg2_390.png och steg2_1280.png (390 och 1280 px bredd), steg3.png efter att 2 våningar valts, och request_formdata.txt med de fält som skickas (atgard, byggnadstyp_etjanst, antal_vaningar, eldstad_vaning, rum, rökrörsdiametern) läst ur den riktiga förfrågan. Förväntat: installation, enbostadshus, 2, bottenvaning, Vardagsrum, 150. Öppna de tre bilderna med Read och beskriv dem. Upprepa med KUNDFLODE=0 för steg 2 (steg2_montor_1280.png). Kör hela sviten. STATUS.md och CLAUDE.md enligt Dokumentregler. Commit 1 'feat(session145): ux steg 2 och 3', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 145 --bas <HEAD före sessionen>. Skriv därefter rapporten.
