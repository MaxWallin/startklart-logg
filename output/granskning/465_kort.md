# Kort granskning session 465

## COMMITS
85512e1 docs: rattning efter 463 (session 465)

## FALLNA KOMMANDON
- 2026-11-09T11:50:30Z exit=1 source .venv/bin/activate \&\& which python \&\& which pytest

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UB — orsak
Status: OK.
## UC — orsak
Status: OK.
## UD — granska
Status: OK.

## FORSLAG
- (B) `startklart/generators/fasadritning.py` returnerar `meta.skorsten_over_nock_m = -0.3` for Taby LAHALL 12:9 nar eldstaden placeras pa ett grid-stracket nara vagg (NVI-berakningen ger `nvi_takbel_m + hojd_tb < nock_ref`), vilket klienten speglar in i `#eld-skorsten-over-nock-m` trots att slidern har `min='0.3'`. Visas inte for kund (`#eld-skorsten-rad` ritas som `1,2 m over taktackningen (fall 2)`-text) men varde i inputfaltet ar formellt utanfor validering 0,3-3,0. Oppet att vagas i egen session; ratt skulle vara att klampa i server-meta eller i client-overskrivningen `eldstad.js:2476-2479`.
- (C) 9 testerna skulle kunna sattas antingen explicit till `KUNDFLODE=0` eller lysas upp nar `KUNDFLODE=1` — men specen forbjuder andring. Overvag ny testfixture som `monkeypatch`:ar `_KUNDFLODE=false` i JS-sammanhang innan `eldWizStep(2)`, sa att samma testkroppar gick ratt oavsett server-env. (Egen session rekommenderas.)
