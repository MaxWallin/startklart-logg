Flytta `if False:`-wrapper for bevarad gammal assert till en gemensam helper, t.ex. en kommentar-standard, nar hooken sparra_kommando.py uppdateras.
`startklart/data/byggr/2380.json`: faelt-id:er (`PBL_{fieldDefId}_field`) ar inte kartlagda. Nasta session kan kartlaegga dessa live for att satta `pbl_id` per bilagefaelt.
`scripts/bilder_595.py`: kor i mock-lage (`startklart.routes.eldstad.lm` patchad). Overvag en ny variant med riktig LM-klient for att matcha produktionslaget i presentationerna.
`startklart/data/kommuner/2380.json`: OVRIGA FILTYPER inkluderar nu `kontrollplan`+`konstruktionshandling` for att halla zip-guide-konsistens (test_zip_i_guide_och_mejl). Diskutera med Max om det ska dokumenteras i kundguide-noterna (t.ex. "Kontrollplan laggs under Ovriga filtyper om du vill bifoga den").
--
HEAD lokalt (main): 1068d8b511ee8808ddd9511e881e7521a536edb0
origin/main efter push: 1068d8b511ee8808ddd9511e881e7521a536edb0
VPS: ej kontrollerad (ingen deploy).
SAMLAT: OK
