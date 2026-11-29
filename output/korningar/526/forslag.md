Lagg till en `skorsten_bredd_m`-kolumn i produktregistret (tillverkarens fysiska bredd pa skorstenen ur DoP eller teknisk ritning) och lat `rita_fasadritning` lasa den dar istallet for fast `_SKORSTEN_BREDD_M=0.5`. Sa fort det ar pa plats kan bredd-mattet visa faktiskt varde per modell. Spec `output/spec/526_fasad_bredd.md` sager 'kalla: produktdata/Neon-falt eller fast varde' och accepterar tv begge; detta skulle uppfylla alternativ 1.
Danderyd kraver bredd OCH hojd — hojden ar redan mattsatt (`Skorstenens topp`, `Skorsten over nock`, `Skorsten over takbelaggning`). Bade krav uppfyllda i Danderyd-case nar denna deploy ar ute. Rekommendera Max att plocka in 526 i nasta samlingsdeploy.
Nasta session: styr sakra att nya `test_fasad_bredd_526.py` ligger i svit.sh-korningen (inte extra lista). Spec `526` sager explicit vilka tester som ska koras, och de listas redan.
HEAD lokalt: 72d2618352e7d71cbf360dd3a0e2dc05eba61448
origin/main: 72d2618352e7d71cbf360dd3a0e2dc05eba61448
VPS: ej kontrollerad (ingen deploy, pilot ligger kvar pa `a9bf157`).
