# Session 264 — Små UI-justeringar enligt Max 2026-10-24 (punkt 1, 3, 5, 6, 7). Ingen deploy.

Max 2026-10-24 ca 12:00 bad om nio justeringar; frågor besvarade 12:05 (detaljplan: eldstad bara vid fasad; bara PDF: Godkänns; antal våningar = eldstadsflödet; teständringar Godkänns; ordning 264-267). Max ser bilderna och beslutar om deploy efteråt.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under RQ, RR, RS, RT, RU, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbeta på main (git pull --ff-only först). Rör inte grenen gra/2026-10-24 och inte kartstegets bakgrund/byggnadsstil i static/js/map.js (session 263). Teständringar: Max Godkänns 2026-10-24 12:05 — befintliga testrader som kontrollerar JUST det gamla beteendet i den här specens punkter får ändras; visa hela diffen per testfil i rapporten med punktnummer. Alla andra tester orörda, inga skip. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda. GRUNDPRINCIP: återanvänd samma komponent i eldstad och rivning. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.
Skärmbilder: Playwright channel='chrome' mot localhost, wait_until='domcontentloaded', dator 1280x900 och iPhone 390x844 (device_scale_factor 3, is_mobile True); läs varje bild med Read och beskriv.

## RQ — baslinje
Kräv output/ko/263/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skärmbilder FÖRE av de berörda stegen till output/korningar/264/fore_*.png. Skriv BASLINJE.

## RR — sammanfattning och startsidan
Punkt 1: ta bort den hopfällbara 'Sammanfattning av uppgifterna' (static/index.html ca rad 1087-1089 och motsvarande JS) i sista steget, i alla flöden där den finns (eldstad och rivning). Inget annat på sista sidan ändras.
Punkt 5: startsidan — de kommande åtgärdernas kort får ingen blur (filter/opacity som gör texten suddig tas bort); kvar är rutan/etiketten 'Kommer snart' och att korten inte är klickbara. Eldstad- och Rivning-korten oförändrade. Bilder efter (dator + iPhone). Nyckelord: Sammanfattning.

## RS — en rad på iPhone
Punkt 3: rivningens materialinventering — alternativen 'Ja', 'Nej', 'Vet ej' ryms på EN rad både på dator och iPhone 390 px (i dag hamnar 'Vet ej' på egen rad). Punkt 6: eldstadsflödets 'Antal våningar' ryms på en rad på iPhone 390 px. Lös med CSS (kompaktare rutor/grid med lika breda kolumner), samma klass för liknande val om möjligt; inga texter ändras. Bilder före/efter iPhone + dator för båda. Mät i Playwright att alla alternativ har samma offsetTop (samma rad) vid 390 px och 1280 px och visa värdena. Nyckelord: iPhone.

## RT — rökrörsdiameter
Punkt 7: fältet Rökrördiameter (#eld-rokror-wrap) visas BARA när den valda eldstaden saknar rökrörsdiameter i registret. Har modellen uppgiften: fältet dolt och värdet förifyllt (som i dag vid förifyllning). Ingen modell vald ännu: dolt. Modell utan uppgift (eller 'Annan/finns inte i listan'): fältet visas och är obligatoriskt som i dag. Visa med Playwright tre fall (modell med uppgift, modell utan uppgift, ingen modell) och vad som skickas i generate. Nyckelord: rokror.

## RU — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_264.log 2>&1" > /dev/null 2>&1 & disown', vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail tills slutraden finns. Mål 0 fel; ett fallet test redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 264 ...' överst, 'Senast uppdaterad: 2026-10-24 (session 264)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 264 --bas <HEAD från RQ> sist; rapporten även till output/korningar/264/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
