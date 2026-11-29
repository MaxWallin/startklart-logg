Testet `test_fasadritning_aa.py::test_aa4_planskiss_text` ar inlast i
kraven "FASAD MOT S\u00d6DER (A)"/"FASAD MOT \u00d6STER (B)". Om Max
vill kora spec-andringen rent: andra raderna till att slippa "(A)"/"(B)"
via en kortare prompt som innehaller testfilens exakta namn i
"Tillatna testandringar:".
Testet `test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar`
anvander textens bbox for att definiera exkluderingszon runt nyckelplan.
Fragile mot alla texttandringar. Forslag: byt till geometrisk zon ur
ritningens meta (`planskiss_bbox_mm`, `planskiss_norrpil_mm`).
HEAD lokalt (main): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
HEAD origin/main (efter push): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
VPS ej kontrollerad.
SAMLAT: STOPP (2 befintliga tester faller p.g.a. spec-krav + hook-sparr;
kodandringen ar genomford, committad och pushad enligt godkand spec)
