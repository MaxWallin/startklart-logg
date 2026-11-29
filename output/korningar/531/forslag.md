Heuristiken i `_rita_pil_vagg` som valjer `sign` bort fran andra
pilars centroid kan hamna fel om eldstaden eller cirkeln ligger at
samma hall (t.ex. yttervagg-pil vars bort-fran-innervagg-sida pekar
rakt in i eldstaden). Jag loste det genom att sortera strict-
passerande kandidater efter STORST avstand till andra pilar, och lata
along-offsets flytta etiketten till den motsatta sidan nar sign-sidan
blockeras. Om framtida ritningar visar vaxande overlapp eller fler
pilar (t.ex. innervagg pa tre sidor) bor sign-heuristiken bytas mot
en explicit riktnings-poang som ocksa vagar in avstand till
eld_shape och cir_shape.
Cirkel-bbox har tagits bort fran `blocked` sa etiketter kan ligga
ovan/intill cirkeln utan straffpoang. Det okar ritytan i trangla fall
(som exempel_530 dar innervagg-pil och yttervagg-pil delar y=7,15),
men etiketterna kan nu rent visuellt placeras ovanpa cirkel-strecket.
Inga befintliga tester klagar; om skarplasare ar missnojda kan
cir_bbox atergas som soft constraint utan ny parameter.
`_pil_info_out` kwarg i publika generatorerna anvands bara av det
nya testet och `output/exempel_531/bild.py`. Underscoren signalerar
'test hook', inte publikt API. Avbryts om / nar ett faktisk
plangenerator-kontrakt behovs.
HEAD lokalt: 5af7b58f388705036bcb67648745279614654f7e
origin/main: 5af7b58f388705036bcb67648745279614654f7e
(VPS ej kontrollerad)
