(1) En liten riktig e2e for `/api/generate/eldstad` med giltig LAHALL 12:9-placering (hamta koordinat ur Lantmateriet-cachen) sa att spec-kravet `200 och zip` kan uppfyllas utan mock. Medel nytta, lag risk.
(2) test_frontend_eldstad_behavior.py test_c3_* ar KUNDFLODE-kansliga och spararr fel i granskningen om servern korde med KUNDFLODE=1. Dela upp fixturen eller skippa de fasad-fokuserade testerna nar `_KUNDFLODE === true`. Lag risk.
(3) `rokror_endast_ytterdiameter` returneras fortfarande av API:t men ingen klient laser det — kan tas bort i nasta session (routes/produkter.py:78 + de 76 B-raderna som fortfarande har flaggan avflaggas). Minskar forvirring.
HEAD lokalt: `befbc6968ef2eec170936f8d46da91a52842c5c5`
origin/main: `befbc6968ef2eec170936f8d46da91a52842c5c5`
VPS: ej kontrollerad.
