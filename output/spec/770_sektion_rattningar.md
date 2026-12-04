# 770 - Sektionsritning: rattningar efter Claudes granskning av 769 (fristaende, ingen kundpaverkan)

main = f27414c. Granskat: output/korningar/769/sektion_lahall.png mot fasad_lahall.png. Mattvarden ar lika fasaden (bra). Stilkrav: output/spec/766_design_sektion_stil.md.

Fel att ratta i startklart/generators/sektion.py (och mattlinje.py om felet ligger dar):
1. Lodratta mattkedjor syns bara som text - linjer, hjalplinjer och andmarken saknas for Nock, Takfot, Skorstenens topp, Skorsten over nock, Skorsten over taktackning. Ska se ut exakt som fasaden (lodrat linje, prickade hjalplinjer till objektet, snedstreck i andarna, text parallell). "Over nock" och "over taktackning" ska sta intill skorstenen (som fasaden), inte langt ut till hoger.
2. Skorstenen ovanfor taket ska ritas som fasaden: heldragen rektangel (bredd = skorstenens bredd, t.ex. 0,25 m) fran takytan vid skorstenen upp till toppen. Under taket streckad rokkanal som nu.
3. Isoleringsbandet (takisolering, antagande) gar utanfor takfallen: klipp det till takets insida (ovanfor bjalklaget, innanfor takfallen).
4. Etiketten 'Rokkanal (schematisk)' ligger pa isoleringen - placera den bredvid rokkanalen i rumshojd som fasaden ('Rokkanal (invandig, schematisk)').
5. Genomforing i bjalklaget saknar markering - samma tvarstreck som vid yttertaket.
6. Nyckelplanen saknar snittlinje A-A (tunn streckprickad linje genom skorstenens lage, vinkelratt mot nocken, med 'A' och pilar i bada andar) och eldstadens markering (som fasadens gavelblad).
Inga andra andringar. fasadritning.py, routes, byggr, mejl, static andras INTE.

BOY. Ratta 1-6. Rendera om Lahall 12:9 -> output/korningar/770/sektion_lahall.pdf + .png (samma vag som 769).
BOZ. Utoka tests/test_sektion_generator_769.py? NEJ - ny testfil tests/test_sektion_ritning_770.py: meta innehaller koordinater/flaggor for mattlinjer (5 st med linje), skorsten_rektangel, isolering inom takpolygon, snittlinje i nyckelplan. Inga befintliga tester andras.
BPA. Hela sviten EN gang (bash scripts/svit.sh 770); kanda instabila far koras om en gang per fil; rott efter omkorning = STOPP, ingen commit. Kodandring efter rott resultat = kor hela sviten igen innan commit. Commit 'Ko 770: sektionsritning rattningar efter granskning (fristaende)' + push.
