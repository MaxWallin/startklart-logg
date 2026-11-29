Darkmode-liknande tak for ovriga oppna GET-routes (`/api/actions/kommunkrav` racker inte; `/api/pilot/forhandsvisa` och liknande kan vara nasta steg).
Logga tak-triggning i Loki-attribut (typ, kod_hash) sa att vi kan rita grafer over nar/hur ofta koder slar i taket.
AXW-mejl-raknaren tacker bade `/api/mejl/skicka` och `/api/mejl/kund/skicka` som samma "generering". Overvag att dela upp till en separat typ om vi vill ha olika tak for mejlutskick vs handling-generering.
SAMLAT
