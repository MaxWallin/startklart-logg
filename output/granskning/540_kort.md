# Kort granskning session 540

## COMMITS
3bcad0e docs: uppdatera CLAUDE.md och STATUS.md
aae801a 540: etikett-mot-etikett far aldrig overlappa (planritning_inomhus)

## FALLNA KOMMANDON
- 2026-11-14T19:32:00Z exit=2 pgrep -c -f pytest tests/test_pdf_layout_370

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AFM — rattning
Status: OK
## AFN — dokument
Status: OK
## AFO — avslut
Status: OK

## FORSLAG
- Tier-indelningen loggar `WARN` nar tier3 eller fallback trader in.
Just nu gar loggen till stdout; om `startklart/mejl/upload.py` eller
liknande rapporterar genereringen till kund skulle det kunna vara
nyttigt att samla warnings i `_pil_info_out` och eskalera i resultat-
sidan ('vi kunde inte placera matt-etiketten fint, kontrollera PDF:en').
Idag ar warnings bara en spar i konsolen.
- Testfallen i `test_pdf_layout_370._FALL` tacker 6 polygon-/placerings-
kombinationer. Horn_v ar det enda som tidigare tvingade overlap.
Nar fler eldstads-placeringar kommer kundatestade (t.ex. MARGRET-
polygonen med innervagg) bor `_FALL` utvidgas; tier3-fallet (med log
WARN) bor da synas i pytest-output som varning. Just nu ar tier1 nog
for alla 6 fall efter rattningen — ingen tier2/3/fallback triggas.
- `_pil_kandidater(..., utvidgad=False)` laggs nu aldrig med
`False` ur produktion (bara default). Jag behoil parametern for att
undvika att andra anrop paverkas och sa att en framtida kalltest kan
tvinga smal kandidatset. Om det visar sig obehovligt kan `utvidgad`
tas bort och den smala grenen strikas.
HEAD lokalt: 3bcad0e782d7117738940fad1e428995868056f1
origin/main: 3bcad0e782d7117738940fad1e428995868056f1
VPS: EJ KONTROLLERAD (ingen deploy; spec forbjuder kommandon mot servern)
