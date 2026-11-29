StartKlart — startfil för ny chatt (skriven 2026-11-10 19:45 av Claude i dagchatten 2026-11-10; ersätter START_ny_chatt_2026-11-09.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-09.md, -11-08.md, -11-06.md och output/arkiv/.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-10), output/ko/, STATUS.md, output/natt/backlog.md (bara öppna) och output/natt/<datum>.md.
3. StartKlart OS (https://claude.ai/artifact/1pokJqvwVgMqXzxGvHGZ7H) med ArtifactData: beslut 'väntar', besvarade, ärenden, uppdrag. (Lästes inte 11-10.)
4. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (till 11-11) — se output/natt/2026-11-11.md
484 skorsten öster KLAR (main 93cbba4, ej deployad), 485 DoP Premodul/Schiedel dry-run, 486 NVI = tillverkaren Nälden (inget register), 487 dry-run med G-avstånd/L-kod. Inget till Neon, ingen deploy.

FRÅGOR TILL MAX I MORGONBREVET 11-11
1. B-484 deploy av 484 (skorsten på rätt sida) — Godkänns / Godkänns inte. Kräver ny deployspec 488 (ur 483_deploy_459_482.md, bas 20dafb5).
2. B-487 skriv DoP-listan output/dop/dryrun_487.md till Neon (3 oförändrade, 5 en_standard, 7 nya Permeter 25 — utan diameter; G/L/max längd i specs-jsonb) + PDF:er till R2 — Godkänns / Godkänns inte.
3. Schiedel Permeter Smooth AIR 120-200 (6 rader i registret, ingen DoP på Max länk): behåll / sätt utkast / kontakta Schiedel.
4. NVI (Nälden): lägg in NVI 3000 T450 + Combi (2 PDF) som tillverkare + mejla NVI om övriga 4 DoP som PDF — Godkänns / Godkänns inte (mejl = Max).
5. Kvar sedan 11-10: B-480-1 rate limit, B-480-2 åtkomstlogg.

MINA BESLUT 2026-11-10 (alla i beslutsloggen med 'Ångras')
- 473 granskad/godkänd (ren skorstenssektion). 'Skorstenen' tolkad som skorsten_over_nock_m = -0,3 -> 475 (regelexpert: NVI 3000 fall 2 tillåter under nock; bara klientens dolda fält rättat).
- 'Andra fel': 476 generering i trådpool (servern blockerar inte), 477 TokenManager-lås (risk som 476 skapade).
- 479 utredning skydd mot kopiering (Max 'Ja gör så'); 12 punkter i backlog 'Hemlighålla sajten' (Max).
- 480 innerväggar klipps mot ytterväggens insida (webb + PDF).
- 481 deploy STOPP i sviten (miljö: nya tester kräver KUNDFLODE=1) -> 482 svit.sh i två faser (fas A montör, fas B kundflöde via scripts/svit_kundflode.txt).

LÄGE 2026-11-10 19:45
- Produktion: deploy 483 KLAR (459-482), kod 20dafb5, VPS 392bc7f (docs-pull). Max B-483 Godkänns 18:07. Svit 3618 passed, 2 failed gröna vid omkörning (AVVIKELSE: test_skorsten_nock_475 dator + test_steg3_355 mobil faller när test_samtidighet_476 kör parallellt). WQ (a)-(g) OK i produktion: kontrollplan utan Vedspisar/Åkersberga, källrad, NVI-rad, rivningsbanner 'Välj byggnad på kartan eller ange byggnadsarea.', underrubrik x-diff 0,0 pt, fasad_forhandsvisning 200 i 0115/0117/0162/0188, LM-sök enbostadshus, /health max 1,28 s under generering. AVVIKELSE punkt 4: Chrome-preflight faller (sedan 446) -> inga klicktester i produktion (skorstensraden 472/473, 'Vald byggnad' 470, steg 3 innervägg 480 EJ verifierade i produktion med webbläsare).
- Beslutslogg/backlog på Macen uppdaterade t.o.m. 18:07; rad för 483 KLAR saknas (Macen offline 19:45) — lägg till: '2026-11-10 19:45 — Claude: deploy 483 KLAR ...' (se ovan) och sätt backlogens deployrad + 472/473/475/476/477/480 till KLAR deployad 483.
- Nästa nummer: 488. Nästa beteckning: XE.
- Max veckogräns: okänt.

PIPELINE (öppet, prio)
1. [Max] B-480-1 gräns för anrop före pilot (30 gen/dygn per pilotkod, 60 sök/dygn per IP) — obesvarad.
2. [Max] B-480-2 åtkomstlogg med hashad IP — obesvarad.
3. [Claude] robots.txt + CORS bara https://startklart.ai (479; OBS rapporten sa .se — fel).
4. [Claude] Chrome-preflight på Macen (faller sedan 446) eller Playwright-smoke direkt mot startklart.ai -> klicktest i produktion av 470/472/473/480.
5. [Claude] Sviten fas B: test_samtidighet_476 seriellt (xdist_group) — gör 475/355 instabila.
6. [Max] Dölj Justera för skorstenshöjd i fall 2/3 (475 förslag).
7. [Max] B-480-3 minifiering efter pilot; juridik: varumärke PRV, NDA pilotfirmor, villkor (jurist).
8. Övrigt som förut: BBR 6:741 + BFS 2024:7/8 till källbiblioteket (Max), LM Höjddata (kostnad, Max), firmornas mått (sneddragning), pilotkoder + pilotstart, testmiljö (kostnad), bevakaren vägrar gammal prompt.

MAX PRIO 2026-11-11 (skrivet av Max 2026-11-10 ca 19:50, Macen avstängd — läggs först i backlog.md och loggas i beslutsloggen när Macen är på)
1. [Fel, Claude bygger] Täby LAHÄLL 12:9: skorstenen ritas fortfarande på VÄSTRA långsidan fast eldstaden placeras på östra sidan. Rättades enligt 449/454 ('skorsten på rätt sida') — fungerar alltså inte i produktion. Börja med reproduktion via riktiga flödet (Playwright, eldstad mot östra ytterväggen) + fasadritningens PDF; jämför med 449:s tester (varför gröna?). Backlograden 'e2e_prod.py --placering ost' hör hit. Rättning + test som placerar öster och mäter skorstenens x i fasadritningen. Sedan deploy (Max Godkänns).
2. [Data, Max godkänner listan före Neon] Premodul: hämta alla prestandadeklarationer (DoP) för skorstenarna från https://www.premodul.com/se/ladda-ner, spara PDF:erna (output/dop/premodul/ + R2 som eldstädernas), läs ut modell, innerdiameter, T-klass, EN, DoP-nr, material, ytterdiameter (fyller 472:s luckor material/ytterdiameter 0/14). Dry-run-lista till Max -> Godkänns -> skriv till Neon (status verifierad bara med källa).
3. [Data, samma flöde] Schiedel Permeter: https://www.schiedel.com/se/produkter/skorstenar/stalskorstenar/permeter?snippet-id=3608 — DoP + data enligt 2.
4. [Data, utred först] NVI:s skorstensregister (exempel DoP https://www.nvi.se/files/general/file/119): kartlägg registrets omfattning, format och villkor (får det läsas in/återanvändas? medlemskrav?) innan inläsning; sedan samma flöde som 2 (dry-run -> Max -> Neon). Inga regler ur NVI läses in här (bara produktdata).
Ordning: 1 först (fel i produktion), 2-3 parallellt som datasessioner (en åt gången i kön), 4 utredning.

LÄRDOMAR 2026-11-10
- Nya Playwright-tester som kräver kundflödet ska stå i scripts/svit_kundflode.txt (svit.sh fas B). Kör berörda tester i SAMMA läge som sviten.
- device_commit_files: nytt lokalt filnamn per version + cmp (fungerade hela dagen).
- Max 'Avvakta' = ingen DEPLOY_GODKAND; en DEPLOY_GODKAND förbrukas av ett STOPP-försök — ny fråga krävs.
- Granska bilder: 'före'-bilder kan vara simulerade (480) — kräv riktig reproduktion.

FÖRBÄTTRINGSFÖRSLAG
Deployspecens punkt 4 (klicktest i produktion) har fallit på Chrome-preflighten flera deployer i rad — ersätt med Playwright-smoke utan example.com-preflight så att kundflödet verkligen klickas igenom efter varje deploy.
