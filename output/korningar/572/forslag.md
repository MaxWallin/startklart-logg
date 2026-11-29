Uppdatera sparrhook `scripts/hooks/sparra_kommando.py::_tillatna_tester` sa att den accepterar en explicit lista av assert-andringar som Max godkant i prompten, t.ex. en rad `Hardkodade listor okej:` med paraffi + filnamn + radnummer. Da slipper framtida pilotkommun-utokningar fastna pa fyra orelaterade asserts medan kodandringen i ovrigt ar komplett.
Nar 2380 Ostersund och 2580 Lulea laggs till i steg 3 (569 ANN) kommer samma situation uppsta pa test_kommunprofil_571/test_rivning_pilot_223/test_etjanst. Om PILOTKOMMUNER_TEXT-strangen inte ska uppdateras manuellt bor dessa assertions migreras till att bero av variabelvardena i stallet for att vara hardkodade (ensam uppdatering i befintliga tester).
0186 Lidingo "Produktinformation" och "Ovriga bilagor" rubriker hade inget sakert innehall ur kartlaggningen — profilen har foreslagit konstruktionshandling under Produktinformation och lamnat Ovriga bilagor tom (lage=valfri sa att de inte ger saknas-rader). Nar Max har mojlighet, konfirmera under live-session vilka handlingar som hor till vilken rubrik.
Ar det saker att 0163 Sollentuna inte behover egen `fasad_paverkas.falt`-id? Idag finns en ren mappning utan falt-id (ej kartlagt). Nar Playwright-flodet (fas 2) rullas ut kommer SOLL-BYGG-PBL_425_field behovas.
--
HEAD lokalt (main): 07aa286791331acfbb237929cad08aabdc70e75c
origin/main       : 07aa286791331acfbb237929cad08aabdc70e75c
VPS               : ej kontrollerad
SAMLAT: STOPP
