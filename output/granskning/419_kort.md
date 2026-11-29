# Kort granskning session 419

## COMMITS
94ba94d docs: kartlaggning befintlig skorsten mot NVI (session 419)

## FALLNA KOMMANDON
- 2026-11-06T11:27:14Z exit=1 ls /Users/max/StartKlart/data/byggr/
- 2026-11-06T11:36:10Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NF — baslinje och nulage
Status: OK
## NG — tester som laser beteendet
Status: OK
## NH — forslag och avslut
Status: OK

## FORSLAG
1. Lagg rokkanal_typ='befintlig'-explicit gren i `fasadritning.py` sa att `skorsten_genomforing.genomforing()` och `_berakna_nvi_info()` inte kallas for befintlig — nytta: korrekt ritning, risk: trasiga regressionstester tills de vantas.
2. Lagg varningstext 'Den befintliga skorstenen uppfyller inte NVI 3000' i steg 4 — nytta: tydlig signal till anvandaren, risk: mojlig false negative om verklig hojd ar okand.
3. Fora in pre-selektorbaserat test for 'skorsten_topp_m == takbelaggning_hojd + hojd_over_tak' nar A byggs — nytta: forhindrar att NVI-berakning atergar for befintlig, risk: ingen.
HEAD lokalt: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
origin/main: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
VPS: ej kontrollerad.
granska.
