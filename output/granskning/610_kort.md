# Kort granskning session 610

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T08:56:33Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ATO — forkontroll
STOPP.
## ATP — deploy
EJ KORD (STOPP i ATO; specen sager "annars STOPP (bara ATS)").
## ATQ — kontroll efter deploy
EJ KORD (STOPP i ATO).
## ATR — dokumenten
EJ KORD (STOPP i ATO; specen sager "bara ATS").
## ATS — avslut
Status: OK.

## FORSLAG
- Komplettera 609:s prompt med `Regelandring godkand: _kanda_forekomster` och kor en 609b som slutfor ATL (lagger till NVI 3000-text-forekomsterna i `data/regler/_sparrar/kanda_forekomster.json`) + `tests/test_regelgaranti_434.py` gront. Nar den avslutas med `SAMLAT: OK` kan 610 koras om. Nytta: forkontrollens STOPP-regel uppfylls, deploy av 594-609 kan ga vidare. Risk: om hookens id-utledning ar den avsedda ar formatandringen i prompten tillrackligt; annars behover `_id_av_regelfil` ses over separat (utanfor 609).
- Overvag en liten rapporterings-hook som avslojar om en 585-arvd STOPP-regel ("ska ha SAMLAT: OK") inte uppfylls redan vid prompt-start (dvs. laser `output/korningar/<N-1>/rapport.md` innan sviten startas). Nytta: STOPP ses direkt utan att boja ATO:s procedurer. Risk: ytterligare specifikt vetande i hook; pavisas lamplig om matching ar robust.
