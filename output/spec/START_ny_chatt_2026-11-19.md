StartKlart — startfil för ny chatt (skriven 2026-11-19 ca 22:10 av Claude, dagchatten 2026-11-19; ersätter START_ny_chatt_2026-11-18.md)

DU ÄR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FÖRST I VARJE NY CHATT, LÄRDOMAR gäller oförändrat). Max 2026-11-15: spara tokens.

NATTEN (före dagchatten 2026-11-19)
- 564 KLAR på gren natt/2026-11-19 (08b28f3: e2e_prod --befintlig-hojd, DoP-format kartlagt, förslag svit.sh fas C). Redo att slå ihop: ja, EFTER nästa deploy (git merge --ff-only natt/2026-11-19). Ännu inte ihopslagen.

MINA BESLUT 2026-11-19 (alla i beslutsloggen med 'Ångras')
- Max: a-mått-ritningarna rättade: eldstad på golvet (565), mått utanför planen/brandavstånd bort (565b), vinkel vid takfot + rökkanal 'schematisk' (565c), etikett fri (565d), regressioner (565g), pil_resultat korrekt (565i).
- Max 14:35: skorstenshöjd BARA NVI 3000, allt gammalt bort (567, 567b+567d, 567e). Spärrtester tests/test_skorsten_bara_nvi_567.py.
- Max 16:35: eldstad + streckad rökkanal ritas alltid (567c).
- Max 19:40: Regeländring godkänd _kanda_forekomster (nvi3000.py:120).
- Deploy-försök STOPP före servern: 565e (3 parallella sviter), 565f (6 ritningstester), 565h (10 fel). Produktion OFÖRÄNDRAD 2ff04bd (VPS c850042). Max godkännanden för deploy: 11:36, 13:50, 14:35, 16:35 (innehåll 562-567f).
- Väderstreck: Lahäll med riktig polygon blir rätt; felet var syntetisk testrektangel. 566 krympt till: A/B bort (bara väderstreck) + verifiera med riktiga polygoner. Ej körd.
- Max kväll: utöka kommuner. Kartläggning i inloggat läge (Claude-appens webbläsare, Max BankID): Östersund 2380, Luleå 2580, Sollentuna 0163, Järfälla 0123, Lidingö 0186 (output/spec/kartlaggning_<kod>_2026-11-19.md). Stockholm 0180 bara publik info (Max: vänta). Testfastigheter: MÅSEN 6, EREMITEN 20, VIKSJÖ 5:43, JÄRVEN 3 (Luleå: fritext, ingen).
- Max: skorstenshöjd NVI även i 2380/2580; varning till montören med kommunens ordval ('bör' Luleå, 'lägst upp till nock' Östersund). Antagande: fasad 1:50 även Luleå/Stockholm (de anger 1:100), varning.
- Förslag kommunprofiler: output/spec/forslag_kommunprofil.md (en profil per kommun styr guide, bilagerubriker, filnamn, förifyllning, kontrollplan, varningar). Max: 'fundera på hur vi bäst gör tjänsten kommunspecifik' — förslaget ej godkänt än.
- Backlog: idé Bolagsverket 'Mina ombud' (fas 2).

LÄGE 2026-11-19 21:45
- Produktion: 2ff04bd (VPS c850042). main: 573dfe9 (567f KLAR, granskad: test 475 förutsatte borttagna reglaget + tajming; NVI-raden i fasadsteget fungerar, steg4.png läst). Kön: tom. Deploy 565j (ANC-ANG, spec 5651 B, commits 562-567f) skriven UTAN KOR/DEPLOY_GODKAND. 568 (kodkartläggning nya kommuner, bara läsning) skriven utan KOR - lägg KOR efter deploy.
- Nästa nummer: 569 (566/568 upptagna, ej körda). Beteckningar använda t.o.m. ANJ; ANC-ANG reserverade för deploy 565j; nästa fria ANK.

OBESVARADE FRÅGOR TILL MAX
- Deploy 565j (562-567f) Godkänns? (morgon, efter granskning av 567f)
- Kommunprofil-förslaget Godkänns?

PIPELINE (öppet, prio)
1. [Max] Deploy 565j: fråga Max Godkänns, sedan DEPLOY_GODKAND ('sha256: <ko/565j/prompt.md>\ntid: <UTC>') + KOR i separat commit efter 07:00.
2. [Claude] Slå ihop natt/2026-11-19 (ff) efter deploy.
3. [Claude] 568 kodkartläggning nya kommuner -> 569 profilformat (5 pilotkommuner utan beteendeändring) -> 570 profiler 2380/2580/0163/0123/0186 + varningar -> deploy (Max).
4. [Claude] 566 A/B bort + väderstreck med riktiga polygoner.
5. [Claude, prio 2] svit.sh PID-låsfil; DoP-parser Schiedel/NVI-format; test 463 timeout under last.
6. [Max] Stockholm inloggad kartläggning; Mina ombud-utredning; 5 introduktionsmejl; beständig volym output/ på VPS.

LÄRDOMAR 2026-11-19
- Ritningssessioner ska köra ALLA test_fasad*/planritning*/pil*/skorsten*-filer + Playwright-filer som rör ändrade fält; annars faller deployens svit.
- Sviten startas EN gång (pgrep före, aldrig omstart) — 565e fick tre parallella.
- Granska rapporter för testlurande genvägar (565g pil_resultat) och skip för att undvika hooken (567b) — inte tillåtet.
- 'Tillåtna teständringar:' en rad, filnamn separerade med mellanslag, inget ';' efter filnamn (hooken).
- Granskningsbilder ur skript kan skicka gamla parametrar (bilder_565g gav nock+1) — sammanfattning.json ska jämföras med NVI-kravet.
- Claude-appens webbläsare fungerar för kartläggning när Chrome-tillägget inte svarar; Max loggar in med BankID i panelen.
- fasad_forhandsvisning svarar på ca 4,8 s (Lahäll, lokal) - långsamt, kandidat för prestandaarbete.
