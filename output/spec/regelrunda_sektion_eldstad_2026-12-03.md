# Regelrunda: sektionsritning eldstad (ritmotor del b) - 2026-12-03 (Claude, subagent regelexpert, webbkallor)

## Lag
- Anmalningsplikt eldstad: PBF 6 kap 1 § p. 4 (inte 6:5). PBF 6:6: anmalan ska innehalla handlingar for startbesked; PBF 6:5 -> PBL 9 kap 86 § p. 7 "de ritningar, beskrivningar och andra uppgifter som behovs for provningen". Sektion kravs inte uttryckligen i lag.
- BFS 2024:7 4:16 (andr. BFS 2025:10): "Skorstenar och rokkanaler ska mynna minst 1,0 meter over taktackningen." 4:19 G(x) eller schakt EI60/EI30. 4:14 yttemperatur <=100 C. Kalla: boverket.se PBL-kunskapsbanken (skorstenar; eldstader-kanaler).
- Boverket: "Det ar byggnadsnamnden som avgor vilka handlingar som behovs."

## Kommunpraxis (citat, verifiera fore produkt)
- Haninge 0136: sektion 1:100, "redovisa rokkanalens dragning genom byggnaden", "ange skorstenens hojd over taktackningsmaterialet med avstand till nock". haninge.se/.../eldstad/
- Tyreso 0138: sektion med "golv, bjalklag, tak och skorsten", dragning. tyreso.se/.../eldstad-installera-eller-andra.html
- Upplands Vasby 0114: "Plan-, fasad- och sektionsritning dar du visar var du vill placera eldstaden" + gavelfasad med hojd over nock och taktackningsmaterial. upplandsvasby.se/.../kaminer-och-eldstader
- Nacka 0182: checklista fasad + plan + kontrollplan, ingen sektion; skorsten utsatt pa fasad, minst 1 m over taktackning. "Intyg >=1 m + over nock" EJ VERIFIERAT.

## Tillverkare
- Premodul O130 SE (contura.eu iav_Premodul_O130): 50 mm till brannbart vid 200 mm bjalklagsisolering, 75 mm vid 300-600, 100 mm vid 500; huv max 2 m over sista stod, fristaende max 4 m; "minst 1 m over taktackning och alltid over taknocken".
- NVI 3000: max 1,8 m fristaende over tak utan stag. Arbetsplattform om mynning >1,2 m over arbetsstallet.

## KONFLIKT (Max-beslut)
- Lag: 1,0 m over taktackning. Premodul: alltid over nock. NVI 2000: ej under nock. Ostersund: lagst upp till nock. Projektets NVI 3000-regel (fall 1/2/3, claude/regler/skorstenshojd_nvi3000.md, kalla foto Max 2026-11-05) tillater mynning under nock - ej verifierad i publik anvisning.
- Sakert val: hojd = max(1,0 m over taktackning, over nock).

## Minsta schematiska sektion (forslag)
Tvarsnitt vinkelratt mot nock genom rokkanalen, 1:100 + skalstock: mark/golv +0,00; bjalklag per plan (LM vaningar, annars 2,7 m); vagghojd, takfall, nock = vagghojd + (bredd/2)*tan(lutning), taktackningslinje; eldstad (box) med avstand till brannbar vagg (tillverkare); rokkanal dubbellinje med diameter, genomforingar bjalklag/yttertak med etikett avstand/isolering (tillverkare), G-klass; mattkedjor: mynning over taktackning, over/under nock, horisontellt avstand till nock; stag-not >1,8-2 m; titelblock "Schematisk sektion A-A" + snittlinje i plan.
Saknade indata: bjalklagstjocklek/isolering (anta 200 mm, varna), kallvind/inredd vind, vinklad rokkanal.
