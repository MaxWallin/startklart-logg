Nasta session (BC enligt 766 avsnitt 8): koppla produktregistrets
tillverkartexter (Premodul avstand till brannbart, NVI 3000 stag-
not) till sektionsgeneratorns `Genomforingar`- och `Not 1`-grupper.
Fasadritning.py har kvar tillvaganga i sektion.py via import; en
framtida refaktor som flyttar delade primitiver till
`startklart/generators/ritprimitiver.py` (ny modul) skulle minska
cirkulara importrisker men bor vanta tills fler generatorer anvander
dessa.
`mattlinje.py` anvands bara av sektion.py idag — nar fasadritning.py
eventuellt refaktoreras (session BD eller senare) bor fasaden ocksa
anropa `rita_mattlinje` for att eliminera `_matt_v` / `_matt_h`
dubbleringen.
