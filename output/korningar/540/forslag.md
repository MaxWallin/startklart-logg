Tier-indelningen loggar `WARN` nar tier3 eller fallback trader in.
Just nu gar loggen till stdout; om `startklart/mejl/upload.py` eller
liknande rapporterar genereringen till kund skulle det kunna vara
nyttigt att samla warnings i `_pil_info_out` och eskalera i resultat-
sidan ('vi kunde inte placera matt-etiketten fint, kontrollera PDF:en').
Idag ar warnings bara en spar i konsolen.
Testfallen i `test_pdf_layout_370._FALL` tacker 6 polygon-/placerings-
kombinationer. Horn_v ar det enda som tidigare tvingade overlap.
Nar fler eldstads-placeringar kommer kundatestade (t.ex. MARGRET-
polygonen med innervagg) bor `_FALL` utvidgas; tier3-fallet (med log
WARN) bor da synas i pytest-output som varning. Just nu ar tier1 nog
for alla 6 fall efter rattningen — ingen tier2/3/fallback triggas.
`_pil_kandidater(..., utvidgad=False)` laggs nu aldrig med
`False` ur produktion (bara default). Jag behoil parametern for att
undvika att andra anrop paverkas och sa att en framtida kalltest kan
tvinga smal kandidatset. Om det visar sig obehovligt kan `utvidgad`
tas bort och den smala grenen strikas.
HEAD lokalt: 3bcad0e782d7117738940fad1e428995868056f1
origin/main: 3bcad0e782d7117738940fad1e428995868056f1
VPS: EJ KONTROLLERAD (ingen deploy; spec forbjuder kommandon mot servern)
