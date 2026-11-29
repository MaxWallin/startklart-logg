Byt faltordning i steg 1 till `Trakt / Enhet / Block` (eller slopa Block tills det kravs) — gor det mindre troligt att kunden skriver siffran i fel falt. **Nytta:** farre 404 vid beteckningar utan block. **Risk:** inlart UI-monster for montorsflodet.
Fasa ut `_eldPolygonInat` i `static/js/eldstad.js` nar aldre API-svar inte langre forekommer; funktionen behalls i dag bara som reserv. **Nytta:** mindre fel-prone kod. **Risk:** inget om serverfaltet alltid levereras.
Lagg `inner_coords_sweref` ocksa for rivningsflodet (`rivning_karta`) sa ogiltiga eller gropiga byggnader far korrekt inre polygon dar ocksa. **Nytta:** rorelser bakat/framat ger samma matt. **Risk:** ingen fas som automatiskt plockar faltet idag.
HEAD lokalt: `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
origin/main:  `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
VPS: ej kontrollerad.
