Nasta samlade deploy kan ta med bade 555 (mejlvakten/testadresser) och
556 (morkare tak) i samma stall. Rekommenderar att snabbt oka
`_TAK_PANNA_STEG_M` till ~0,35 m vid skala 1:100 om nagon byggnad blir
stor — nu ligger linjerna alltid var 0,30 m, vilket pa stora tak kan
bli valdigt tatt vid utskrift i halv skala. Inte brottom.
`_takfot_pt` i testfilen bygger pa marklinjens bredd for att skilja
byggnadens marklinje fran namnruta/skalstockens linjer. Om skalstocken
nagon gang blir bredare an marklinjen pa gavelbladet behover heuristiken
justeras. Just nu halls skalstocken till ~100 pt och marklinje gar pa
bredd+1 m ≈ 180+ pt, sa marginalen ar bra.
