Be NVI om PDF-filer for de fyra DoP:erna (visaren exponerar ingen direkt
nedladdning; nuvarande kalla ar skarmbild + OCR vilket introducerar
OCR-fel som `L50080` vs `L50100`; L-koden ar visuellt bekraftad men inte
100% sakert fri fran andra OCR-artefakter).
Flagga till NVI att NVI 2000 T450 och NVI 2000 T450 Combi delar
DoP-nummer `DOPSE-T450-CPR-265403` — samma som flaggades for NVI 3000
T450/Combi i session 486.
Bekrafta hur `Bastu 3000` ska lagras: som egen modell (Max-namn) eller
som alias/variant av NVI 3000 T600 (DoP-rubrik). Innan status hoppar
fran `kandidat` till `verifierad` behovs ocksa innerdiameter.
For att 4 pendlande kopior per DoP i `visare/` ska undvikas i framtiden:
lagg till `page.locator('.indd-canvas').focus()` fore ArrowRight, eller
anvand visarens `?page=N`-parameter om API:t stodjer det (ej verifierat).
