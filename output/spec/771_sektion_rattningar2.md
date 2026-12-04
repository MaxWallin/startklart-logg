# 771 - Sektionsritning: rattningar runda 2 (fristaende, ingen kundpaverkan)

main = 2404efe. Granskat: output/korningar/770/sektion_lahall.png. Battre: mattkedjor, heldragen skorsten, etikett, snittlinje A-A. Kvar:
1. Takets horisontella linjer (fasadens taktackningsrader) ritas over HELA byggnadsbredden ovanfor taket, aven utanfor takfallen. I en sektion ska taket vara gratt fyllt UTAN taktackningsrader (som fasadens gavelblad). Ta bort raderna i sektionen.
2. Isoleringsbandet (snedstreckat) gar fortfarande utanfor takfallen i bada andar (punkt 3 i 770 ej atgardad). Rita isoleringen som polygon = (takpolygonen) snitt (band ovanfor bjalklaget), med shapely intersection, och rita bara snittet.
3. Genomforingen i bjalklaget syns inte - samma tvarstreck + kort etikett som vid yttertaket, vid bjalklagets overkant.
4. Texterna 'Skorsten over nock 0,45 m' och 'Skorsten over taktackning 1,50 m' overlappar varandra - placera kedjorna med minst 8 mm mellanrum (som fasadens gavelblad, dar de star pa var sin sida/hojd).
Inga andra andringar. fasadritning.py, routes, byggr, mejl, static andras INTE.

BPB. Ratta 1-4. Rendera om Lahall 12:9 -> output/korningar/771/sektion_lahall.pdf + .png.
BPC. Ny testfil tests/test_sektion_ritning_771.py: (a) isoleringspolygonen ligger helt inom takpolygonen + bandet (shapely: iso.difference(tak_och_band).area < 1e-6), (b) inga taktackningsrader i sektionen (meta-flagga eller rakna linjer ovanfor takfot utanfor takpolygonen = 0), (c) genomforing_bjalklag finns i meta, (d) bounding boxes for de tva skorstenstexterna overlappar inte (renderer get_window_extent). Befintliga tester andras inte - om tests/test_sektion_ritning_770.py faller pa grund av rattningen: STOPP och redovisa (andra inte testet).
BPD. Hela sviten EN gang (bash scripts/svit.sh 771); kanda instabila far koras om en gang per fil; rott efter omkorning = STOPP. Kodandring efter rott = hela sviten igen innan commit. Commit 'Ko 771: sektionsritning rattningar runda 2 (fristaende)' + push.
