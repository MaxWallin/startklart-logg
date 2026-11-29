# Session 450 — Kontrollplanen (eldstad + rivning) i modern design som kundguiden + saknade bilder fran 449 (steg 3: hojdreglage och detaljrutan). Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-08: 'gor kontrollplanen modern i designen - likadan som kundguiden'; 08:58 (1) last tester far uppdateras till det nya, bara dar andringen kraver det. Underlag: output/spec/448_kartlaggning_resultat.md ## E, output/korningar/449/rapport.md.
Max veckograns ar nastan slut: effektivt, inga onodiga omkorningar.

Las om den har filen efter varje kontextsammanfattning. Rapportera under RW, RX, RY, RZ, exakt de och inga andra.

## Regler
Som 449 ## Regler (output/spec/449_skorsten_fasad_bransch_rivning_ko.md) med teständringar bara i filerna pa promptens rad 'Tillatna testandringar' och bara for layout (positioner, cellboxar, typsnitt) — INGEN assert om textinnehall, facit-rader, kryss eller lagrum andras. Laser ett annat test kontrollplanens layout: STOPP efter RW med lista fil:test:rad. INNEHALLET i kontrollplanerna ar oforandrat: samma rader, samma ordning, samma ordagranna texter (BFS 2024:7, PBL 10 kap., facit 406), samma kolumner och kryss ('x'), inget datum i huvudet (408), underskriftsrader kvar. Bara utseendet andras. data/regler rors inte. Nekas ett verktyg (aven en hook-sparr): gå aldrig runt det via bash eller python (449 kopierade med shutil nar cp nekades — FORBJUDET), STOPP.

## RW — baslinje och kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, e35a96f eller senare). Kor test_kontrollplan_facit_406 + alla tester som grep i tests/ visar ror kontrollplan.py, kontrollplan_rivning.py eller 'Kontrollplan' i PDF (lista fil:test:rad) med lokal server. Las startklart/generators/kundguide_layout.py (typsnitt Inter R/M/S/B, farger, rubriker, kort, sidfot 'Sida X av N'). Skriv BASLINJE.

## RX — ny layout
Ny modul startklart/generators/kontrollplan_layout.py som ateranvander kundguide_layout (samma typsnittsregistrering och fargkonstanter — importera, kopiera inte) och anvands av BADE kontrollplan.py (eldstad) och kontrollplan_rivning.py (grundprincip: ateranvand mellan floden). Utseende som kundguiden: huvud med StartKlart-markering och dokumentrubrik 'Kontrollplan', fastighet/kommun/atgard som etikett+varde, sektionsrubriker i kundguidens stil, tabell med tydlig rubrikrad, alternerande radfarg, luft, tunna linjer, kryssrutor, underskriftsrader i grått, sidfot 'Sida X av N'. A4 staende, utskriftsvanlig (inga morka helsidesfarger), text >= 8 pt, ingen overlapp (tolerans 0), ingen text utanfor marginal, rader bryts inte mitt i ord. generate_kontrollplan och rivningens motsvarighet har samma signatur och filnamn som i dag. Nyckelord: layout.

## RY — tester och bilder
Nya tests/test_kontrollplan_layout_450.py: bada kontrollplanerna innehaller exakt samma text som fore (extrahera text ur PDF fore och efter i RW/RY och jamfor ordmangd + radordning — spara fore-texten i RW som fixtur under tests/data/), typsnittet Inter anvands, ingen textoverlapp, inga element utanfor marginalen, sidfot. Kor nya + test_kontrollplan_facit_406 + listan fran RW + test_kundguide_154 + test_regelgaranti_434 + test_rivning_avgift_228 + test_docs_storlek med lokal server: 0 failed, inga nya skipped.
Bilder -> output/e2e_450/ (PNG ur PDF:erna i riktigt flode via /api/generate, 0160 LAHALL 12:9): kontrollplan eldstad sida 1 (och 2 om den finns), kontrollplan rivning, samt kundguidens sida 1 bredvid for jamforelse. DESSUTOM de bilder 449 inte tog: riktigt flode i webblasaren med pilotkod (Nasta-knapparna, steg 1 sok LAHALL 12:9 -> byggnad -> steg 2 -> steg 3 fasaddelen) for ny utanpaliggande skorsten: hojdreglaget med 1,0 m (dator + iPhone), befintlig skorsten: reglaget (dator), detaljrutan 'Visa detaljer för branschstandard' oppen med bilden (dator + iPhone). Oppna varje bild med Read och beskriv allt, aven det som ser fel ut. Nyckelord: facit.

## RZ — avslut
Commit med STATUS.md i SAMMA commit ('## Session 450 (2026-11-08) — Kontrollplanen i kundguidens design' overst, 'Senast uppdaterad: 2026-11-08 (session 450)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 450 --bas <HEAD fran RW, alla 40 tecken> sist; rapporten aven till output/korningar/450/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
