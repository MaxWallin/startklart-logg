StartKlart — startfil for ny chatt (skriven 2026-12-03 17:55 av Claude, dagchatten 2026-12-03; ersatter 01:15-versionen)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. Inloggad kartlaggning: aldrig skicka in. PRODUKTBLAD- och DEPLOYPROMPT-regler i LAGE.md. Regelexpert (433) fore kon for allt som ror regler/kundtext/handlingar.
KO-REGLER (lardomar i dag): prompt borjar "Session NNN —". AVVISAD kan inte raderas utan terminal -> nytt nummer NNNb (bevakaren tar \d+[b-z]?), forsta raden "Session NNNb —", ny sha -> nytt Max Godkanns. Regelfiler kraver raden "Regeländring godkänd: <id>" i prompten (borjar raden). Koade sessioner skriver over beslutslogg.md/backlog.md fran gammal kopia - skriv loggarna bara utan PAGAR och kontrollera efterat (hande 2 ganger i dag).
Gmail: bilagor kan laggas via create_draft med filreferens sha256:<hex>:<sokvag>; update_draft tar bort bilagor.

NATTEN / DAGEN 2026-12-03
- PRODUKTION 78e2d5f (deploy 754c, Fas B 17 pilotkommuner, Max Godkanns). Serverns HEAD 6294507 (docs).
- main = origin = 05fd818: 761 (natt-grenen 88ba5cb), 763 Fas C profiler 0127/0138 (pilot false, 33a4619), 764 taktackningsmaterial gavelfasad + regelpost kommunkrav_0114_eldstad (05fd818). Inte deployat.
- 760: exempelpaket Lahall 12:9 med eldstad mitt emellan nock och vagg (output/exempelpaket_760). 6 kommunmejl SKICKADE av Max 11:46; Solna kvar (kontaktformular). Utkast demo till stockholm@eldabutiken.se (ej skickat).
- Regelrunda sektionsritning klar: output/spec/regelrunda_sektion_eldstad_2026-12-03.md.

MAX BESLUT 2026-12-03
- 1B: ritmotor del b (sektionsritning) hogst upp. Huddinge auto-beslut i guiden: Ja. Varmdo 'en eldstad per arende': utelamnas. Nacka vantar pa ritmotor del b.
- Godkanns 754c-deploy, regelandring kommunkrav_0114_eldstad, nya Gmail-utkast.
- Mynning under nock: B = behall NVI 3000-regeln (fall 1/2/3).

PIPELINE
1. KLAR 769-771 (ed3d698): sektion.py fristaende, svit 4946/0. Max tittar pa sektionen (skickad i chatten). Forslag 772 (output/spec/772_sektion_nyckelplan_forslag.md): nyckelplan + text, EJ koad. Sedan Max: valja kommuner (krav/valfri), koppla in (BD), fasadens mattlinjer, deploy av 763-772.
2. [Claude] Ritmotor del b: spec sektionsritning (1:100, golv/bjalklag/tak/skorsten, dragning, mynning over taktackning + avstand nock, NVI 3000-regeln) -> regelexpert -> ko (3-4 sessioner).
3. [Claude -> Max deploy] Deploy av 763+764(+765b) - fraga Max Godkanns.
4. [Claude] Fas C resten: 0136, 0125, 0126, 0182, 0120.
5. [Claude] 0380 Uppsala: ordet DoP i guiden (754c bj). Migration 006 okord sedan 730.
6. [Max] Solna (kontaktformular). Paraplybolagsnamn: kolla Plotdata/Grundkod hos Bolagsverket/PRV/doman.
7. [Max + Claude] FREDAG 2026-12-04 + HELG (Max 20:2x): ko-servern etapp 2 (plan_ko_server_etapp2.md) steg 1-6 - borja med ssh-prompt steg 1 + fraga inloggning lank/API-nyckel.
Nasta nummer 771, beteckning BPB.
