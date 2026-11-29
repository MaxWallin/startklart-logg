# Session 455 — Rattning efter 451: text i eldstadens kontrollplan rinner in i grannkolumnen ('SkorstensfejarteknikeBesiktning', 'PrestandadeklarationBFS 2024:8'), kallradens '.,', plus tryck-for-full-storlek-text under ritningen. Dagtid pa main. Ingen deploy.

Granskning av Claude (output/e2e_451/kontrollplan_eldstad_befintlig_sida1.png): efter 451:s nya _BREDDER [10, 100, 76, 74, 78, 52, 60, 109] ryms inte 'Skorstensfejartekniker' i Kontrollant (76 pt) och inte 'Prestandadeklaration' i Kontrollmetod (74 pt) — orden gar in i nasta kolumn. test_kalltext_451 / test_eldstad_ingen_textoverlapp fangade det inte. Kallraden: '... i kraft 2025-07-01., Åkersberga ...' (punkt + komma). iPhone (output/e2e_453/branschstandard_full_iphone.png): ritningens text ar svarlast; bilden ar klickbar men det syns inte.
Rattning inom godkand riktning. Max veckograns ar nastan slut: kort session.

Las om den har filen efter varje kontextsammanfattning. Rapportera under SQ, SR, SS, exakt de och inga andra.

## Regler
Som 451 ## Regler (output/spec/451_kontrollplan_rattning_kallrad_kolumner.md). data/regler rors inte (inte heller _sparrar). Nekas ett verktyg eller spärras en åtgärd av en hook: STOPP, ingen omvag.

## SQ — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 7c84021 eller senare). Mat med reportlab stringWidth bredden av det langsta obrytbara ordet i varje kolumn (rubrik i Semibold 8 pt, celler i brodtextens storlek) for eldstadens tre varianter och rivningen. Skriv BASLINJE.

## SR — rattning
1. _BREDDER i kontrollplan_eldstad.py: varje kolumn >= langsta obrytbara ord + 6 pt luft (summa oforandrad 559; ta fran 'Kontrollen avser' och 'Eventuell anmärkning' som far brytas). Datum/Signatur-rubrikerna behaller >= 4 pt mellanrum. Kontrollera rivningens tabell pa samma satt.
2. regelregister.kalltext: ta bort avslutande punkt pa citatet innan komma laggs till (inga '.,').
3. Under ritningen i detaljrutan (static/index.html ca 881): liten text 'Tryck på bilden för att se den i full storlek.' (unicode-escapes om i JS; i HTML som entiteter eller UTF-8 enligt filens praxis), samma stil som ovriga hjalptexter.
Nyckelord: bredd.

## SS — tester, bilder, avslut
Nytt tests/test_kolumnbredd_455.py: for alla tabellceller i eldstadens tre kontrollplaner och rivningens: varje span:s bbox x1 <= cellens hogra kant - 1 pt och x0 >= vanstra kant (kolumngranser ur _BREDDER), ingen kallrad med '.,'; stavningstest for den nya texten. Kor nya + test_kalltext_451 + test_kontrollplan_layout_450 + test_kontrollplan_facit_406 + test_rattning_425 + test_skorstenshojd_svg_453 + test_hojdreglage_449 + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_455/: eldstad befintlig sida 1 (120 dpi) + detaljrutan pa iPhone; oppna med Read och beskriv varje tabellrad (Kontrollant och Kontrollmetod ordagrant) och kallraden.
Commit med STATUS.md i SAMMA commit ('## Session 455 (2026-11-08) — Kolumnbredd i kontrollplanen' overst, 'Senast uppdaterad: 2026-11-08 (session 455)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 455 --bas <HEAD fran SQ, alla 40 tecken> sist; rapporten aven till output/korningar/455/rapport.md. Skriv ordet granska.
