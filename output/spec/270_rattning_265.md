# Session 270 — Rättning efter 265: testet för rökrör utan förval och varumärkesrutan som är tom. Ingen deploy.

Bakgrund: 265 (4ed1eab) gjorde rökrörsfältet utan förval när modellen saknar uppgift (Max punkt 7, 2026-10-24). Hela sviten: 1 fel — tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad (rad ca 235) förväntar fortfarande '150'; hooken stoppade ändringen eftersom filen inte stod på raden Tillatna testandringar. Dessutom visar output/korningar/265/bevis_dator_steg2_tomma_fel.png 'VARUMÄRKE *' som en TOM röd ruta utan märkesknappar (Contura/Jøtul/Schiedel/Annan tillverkare syntes för Kassett/insats i 263:s bilder).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under SQ, SR, SS, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md (session 265) och docs/ref/ko.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Teständring: bara assert-raden för rökrörsvärdet i test_modell_utan_kalla_oforandrad ('150' → '' — inget förval, Max Godkänns 2026-10-24 12:05); visa diffen. Inga andra tester ändras. Montörsflödet (KUNDFLODE=0) oförändrat. Använd aldrig ScheduleWakeup eller Monitor; hela sviten alltid med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## SQ — baslinje
Kräv output/ko/265/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## SR — test och varumärkesrutan
(a) Ändra assert-raden enligt Regler; kör testfilen isolerat. (b) Varumärkesrutan: återskapa bevis_dator_steg2_tomma_fel.png-läget (Kassett/insats, inget märke valt, Nästa klickad) i KUNDFLODE=1 och KUNDFLODE=0, dator och iPhone. Visas märkesknapparna? Om inte: hitta orsaken (fil:rad, t.ex. felmarkeringen som skriver över innehållet eller registret som inte laddats i skriptet) och rätta i produktkoden så att knapparna alltid syns och felmarkeringen läggs runt dem. Bilder före/efter → output/korningar/270/. Läs bilderna och beskriv. Nyckelord: varumärke.

## SS — avslut
Hela sviten mot nystartad server, mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 270 ...' överst, 'Senast uppdaterad: 2026-10-24 (session 270)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 270 --bas <HEAD från SQ> sist; rapporten även till output/korningar/270/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
