# Session 352 — Kartlaggning (ingen andring): Max tio justeringar 2026-11-01 i eldstadsflodet. Dagtid pa main. Ingen deploy, ingen kodandring.

Max 2026-11-01 (beslut, kommer att byggas i 353 och framat):
1. Valet av byggnad flyttas fran steg 3 (planritning) till steg 1 (fastighet): efter fastighetssok visas direkt samma karta som rivningsflodets steg 2 (flygbild/gra karta, byggnader klickbara, vald rod). Byggnadsrutorna (267) i steg 3 forsvinner.
2. Nummerfaltet i steg 1: nar kunden skriver ',' visas ':' direkt i faltet (3,68 -> 3:68). Tangentbordet (inputmode decimal) oforandrat.
3. Sektionerna 'Fastighetstyp' och 'Antal vaningar' flyttas till steg 1.
4. Kommunspecifikt: Norrtalje (0188) kraver inte rokrorsdiameter -> faltet/fragan och texten om rokror visas inte och kravs inte nar fastigheten ligger i 0188 (Norrtalje svarade 2026-10-30: rokkanalsuppgifter kravs inte).
5. 'Utanpaliggande skorsten' blir ett 'Kommer snart'-val (synligt, ej valbart), som startsidans kort.
6. Steg 3: eldstaden ska inte kunna dras forbi den streckade innerlinjen (ytterväggens insida) — stannar dar.
7. Steg 3: texten 'Avstand till vagg' + varde tas bort; i stallet avstandspilar i planritningen till de TVA narmaste vaggarna, alltid synliga, i hela decimeter, format '0,5 m'. Samma i planritningens PDF.
8. A/B/C-omradena ersatts av ETT markerat omrade 1 m at alla hall fran eldstaden (en bokstav). EN fraga: 'Finns det en innervagg inom det markerade omradet?' Ja -> snabbval Framfor / Vanster / Hoger / Bakom (flera valbara); valda sidor ritas som innervagg i planritningen (skarm + PDF) och star i handlingarnas text.
9. Knappen 'Visa hela huset' heter 'Zooma ut'.
10. Klick var som helst pa eldstaden eller det markerade omradet zoomar in (mobilzoom 331).
Max har godkant att tester som lasar det gamla beteendet far andras (lista fran denna session).

Denna session kartlagger bara. Las om den har filen efter varje kontextsammanfattning. Rapportera under DV, DW, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/352_kartlaggning_resultat.md. Inga tester behover koras, hela sviten kors inte. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## DV — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. For VARJE punkt 1-10 ovan, med grep och lasning (visa kommandona):
- vilka filer och funktioner i static/ (index.html, js/*.js, css), startklart/ (routes, planritning/PDF, handlingstexter, guide, kommunkrav, data/byggr) som beror punkten (fil:rad, funktionsnamn);
- vilka testfiler i tests/ som lasar det gamla beteendet (grep efter id, klassnamn, texter som 'Visa hela huset', 'Avst', bokstaverna A/B/C i steg 3, byggnadsrutor fran 267, inputmode, 'utanp', rokror/rokror_diameter, fastighetstyp, vaningar), med typ: (a) fyller/klickar UI som flyttas eller forsvinner, (b) kontrollerar text/synlighet/ordning/antal, (c) beror inte;
- vilka skript i scripts/ (e2e_prod.py, kor.py, regression_kommuner.py m.fl.) som maste foljas med;
- for punkt 1: hur rivningens karta i steg 2 initieras (funktion, endpoint) och vad som kravs for att ateranvanda den i eldstadens steg 1 (GRUNDPRINCIP: ateranvand mellan floden); hur vald byggnad i dag skickas till servern fran steg 3;
- for punkt 4: var rokrorsdiametern blir obligatorisk (JS + server) och om data/byggr/0188*.json namner rokror;
- for punkt 8: hur A/B/C och de fyra fragorna skickas (fd.append-falt, routes, PDF, handlingstext) — vilka falt som tas bort/ersatts. Kom ihag test_frontend_kontrakt.py.
Skriv resultatet till output/spec/352_kartlaggning_resultat.md: en tabell per punkt (fil | rad | typ a/b/c | vad som maste andras), sedan ett forslag pa uppdelning i byggsessioner om hogst 5 beteckningar vardera (t.ex. A: punkt 2,3,5,9 + 4; B: punkt 1; C: punkt 6,7,10; D: punkt 8), med beroenden och ordning. Per foreslagen session exakt rad 'Tillatna testandringar: <filer, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## DW — avslut
STATUS.md: '## Session 352 (2026-11-01) — Kartläggning: tio justeringar i eldstadsflödet' overst, 'Senast uppdaterad: 2026-11-01 (session 352)', under 20000 byte (rotera aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'docs(session352): kartlaggning tio justeringar' + push main. spegla_docs.py. granska.py --session 352 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/352/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
