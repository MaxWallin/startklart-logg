# Kort granskning session 745

## COMMITS
35d528c Ko 745: Fas B profil + kundguide 0114 Upplands Vasby; 0191 filnamn och ogrundad mening

## FALLNA KOMMANDON
- 2026-12-02T13:20:13Z exit=2 grep -l bekräftelse via e-post output/kartlaggning_744/
- 2026-12-02T13:21:59Z exit=2 grep -l kommun_register tests/
- 2026-12-02T13:32:07Z exit=1 diff -u output/kartlaggning_737/guide_0114.txt output/kartlaggning_745/guide_0114.txt
- 2026-12-02T13:32:08Z exit=1 diff -u output/kartlaggning_744/guide_0191.txt output/kartlaggning_745/guide_0191.txt
- 2026-12-02T13:36:41Z exit=1 python3 -m pytest tests/test_mejl_h5.py::test_h5a_amne_innehaller_a_med_prickar tests/test_mejl_kund_542.py::test_c_amne
- 2026-12-02T13:37:00Z exit=1 ls scripts/svit.sh scripts/svit_fasa.sh scripts/svit_fasb.sh

## SVITEN
- 2026-12-02T14:04:59Z  4724 passed, 21 skipped, 51 warnings in 1617.02s (0:26:57)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_kundguide_fasB_745.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMC - profilen (nyckelord: etjanst_svar)
Status: OK
## BMD - kundguiden (nyckelord: kundguide)
### BMD.1 - guide_0114.txt (ny)
### BMD.2 - 0191: bilageraderna visar zip-filnamn + kontrollplan-filnamn i Ovriga upplysningar
Status: OK (orsaken forklarad nedan)
### BMD.3 - 'Du far en bekraftelse via e-post fran kommunen.' borttagen
Status: OK
### BMD.4 - ovriga guider oforandrade utom p.3
Status: OK (med not)
## BME - tester, commit (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- `output/korningar/744/gen_guide.py` har inverterad `arcname_map` som visade interna id:n i stallet for zip-filnamn. Harnesset ar bara ett diagnostikverktyg - produktionen anvander `routes/eldstad.py::_arcname_map = {basename(src): arcname}`. 745:s gen_guide.py ar produktionslikt. Overvag att ersatta eller markera 744:s diagnostik som "superseded 745".
- 0114-profilen har `sista_knapp: null`. `_bygg_steg` default-grenen lagger da pa rubriken 'Granska och skicka in' och knappen 'Skicka in'. Kartlaggningen bekraftar inte knappnamnet - om Max i framtiden loggar in till och med sista steget gar det att satta sista_knapp (t.ex. 'Skicka in' eller 'Slutfor') fran faktisk e-tjanst.
- Fas B-samlingen (2321/2380/2580 i fas A-piloten + 0183/0139/0187/0184/0380/0186/0191/0114 i fas B) tacker nu 15 kommuner i profiler. Inga pilotkommuner har lagts till i denna session. Om Fas B ska bli produktionsklar maste fasadritning/sektionsritning-genereringen utokas for 0114 (idag saknas sektionsritning+gavelfasad helt - kunden far 'tas fram av entreprenoren/kunden'-texten).
- `profil_kommuner()` i `scripts/pilotklart.py` inkluderar nu ocksa 0114. Om `scripts/pilotklart.py --alla` sedan kors mot 0114 misslyckas scriptet eftersom koden inte finns i MATRIS. Samma observation som 744 - samma losningsforslag kvar (filtrera pa `pilot=True` eller lagg till dummy-poster).
- Bekraftelse-meningen var ocksa i `kundguide_rivning.py::_steg_granska` och `mejl/innehall.py::fulla_steg`. Alla 4 forekomster borttagna. Om nagon kommunkartlaggning i framtiden belagger bekraftelsemejl far den aterinforas kommunspecifikt via profilen.
