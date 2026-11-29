Lagg rokkanal_typ='befintlig'-explicit gren i `fasadritning.py` sa att `skorsten_genomforing.genomforing()` och `_berakna_nvi_info()` inte kallas for befintlig — nytta: korrekt ritning, risk: trasiga regressionstester tills de vantas.
Lagg varningstext 'Den befintliga skorstenen uppfyller inte NVI 3000' i steg 4 — nytta: tydlig signal till anvandaren, risk: mojlig false negative om verklig hojd ar okand.
Fora in pre-selektorbaserat test for 'skorsten_topp_m == takbelaggning_hojd + hojd_over_tak' nar A byggs — nytta: forhindrar att NVI-berakning atergar for befintlig, risk: ingen.
HEAD lokalt: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
origin/main: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
VPS: ej kontrollerad.
granska.
