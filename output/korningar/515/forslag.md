`scripts/kontrollera_integritet.py` rapporterar 3 FEL som inte rör 515:
(a) 5 PERMETER SMOOTH AIR-kandidater som enligt skriptet bör bli verifierade (`kor omvardera_status.py`),
(b) 2 NVI 3000 T450-rader där DoP-numrets format inte parsas (`DOPSE-T450-CPR-265403`),
(c) 7 Schiedel PERMETER 25-rader med `009-DOP-2018-06-04` (parser=None).
Dessa är befintliga från 507/509b-piloten — föreslår egen session som (i) kör `omvardera_status.py` för SMOOTH AIR-kandidaterna och (ii) utökar DoP-nummerparsern med `DOPSE-<modell>-CPR-<nn>` och `nnn-DOP-YYYY-MM-DD`-formaten. Ingen regression från 515.
Fas A:s `tests/test_steg3_355.py::test_drag_mot_vagg_stannar_innanfor_innerlinjen` har fallit tidigare med Playwright `nan`-koordinater (`_eldHornpunkter` returnerar nan), nu grönt vid omkörning. Mönstret matchar 362-undantagsregeln (Playwright-rendering flakig i xdist-paralell). Föreslår att lägga till 355 i undantagslistan i STOPP-regel 4 eller köra 355 seriellt i fas A.
Pilotklartens 0115/0117/0162 har annan filordning i zip än pilot-paketets 0160/0188 (Danderyd: 1_Planritning... 5_Situationsplan; Österåker: 1_Planritning… 4_Situationsplan; Vallentuna: 1_Fasadritning… 3_Situationsplan). Detta följer kommunens bilagekrav men är värt en kort anteckning i `docs/ref/kommuner_byggr.md` eftersom testande ofta antar den numrering 0160 har.
