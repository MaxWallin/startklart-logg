Rotorsak till svitfelen var serverstate-lacka mellan sessioner. svit.sh `if ! halsa; then start` tar inte hand om fel `KUNDFLODE`. Overvag att `svit.sh` alltid stoppar och startar om servern med rena env for Fas A (och sen med `KUNDFLODE=1` for Fas B), istallet for att lita pa pre-existing server.
Andrade `_FORVANTAT` i test_pilot_j4 ej — testet bevakar installatorsflodets pilottext som ska finnas kvar. Alternativt kan 390_844-varianten ocksa jamfora kundflodestexten mot `#eld-pilot-info` i egen test, men det ar en annan session.
Fas B-felen i 582 (test_skorsten_nock_475, test_mejl_kund_541_playwright) ar fortfarande kvar och hor till en annan session (fas B parallellism + kundflode-steg via 'g').
HEAD lokalt (main): 694944f09f07986cf95fec783bead34faf2a009b
origin/main (efter push): 694944f09f07986cf95fec783bead34faf2a009b
SAMLAT: OK
