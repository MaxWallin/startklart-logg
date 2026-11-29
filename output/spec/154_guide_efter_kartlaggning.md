# Session 154 — Kundguiden rättas efter kartläggningen av e-tjänsterna med Max BankID 2026-10-15 (0188, 0115, 0117, 0162). Kartläggningen godkänd av Max 2026-10-15 09:00 (beslut 5), Fritidshus i Danderyd → 'Annan byggnad' beslutat av Max 18:00. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AT1–AT6, exakt de och inga andra.

## Källor (läs först, hela)
/Users/max/StartKlart/output/spec/kartlaggning_0188_2026-10-15.md
/Users/max/StartKlart/output/spec/kartlaggning_0115_2026-10-15.md
/Users/max/StartKlart/output/spec/kartlaggning_0117_2026-10-15.md
/Users/max/StartKlart/output/spec/kartlaggning_0162_2026-10-15.md
Texter i e-tjänsterna citeras ordagrant därifrån. Inget får hittas på; det som inte står i kartläggningen ändras inte.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/kommuner_byggr.md, docs/ref/kundflode_bankid_utredning.md och docs/ref/tester.md. All körning via bash scripts/k.sh.
- Bara kundguidens steg per kommun (och de stegdata i startklart/data/byggr/<kod>.json som guiden läser) ändras, för de fyra kommunerna. 0160 Täby ändras inte. Ändringar i data/byggr/*.json får bara lägga till eller rätta uppgifter som står i kartläggningen; visa diff per fil. Inga nya fält i webben, inga ändrade handlingar eller zip-innehåll.
- Gäller båda flödena om guiden delas; KUNDFLODE=0 får bara ändras i de stegtexter som var fel mot e-tjänsten. Visa pdftotext-diff för KUNDFLODE=0 och KUNDFLODE=1 per kommun.
- Guiden ska fortsatt vara 1 sida (0162 får vara 2). kundguide_layout.py ändras bara om sidantalet annars inte håller, och bara skalning.
- Befintliga tester som citerar en gammal felaktig stegtext får INTE ändras i sessionen. Faller ett sådant test: rätta ändå guiden, låt testet falla och rapportera AVVIKELSE med testets namn, före/efter-text och källa i kartläggningen. Chatten beslutar om testet.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit.
- Inga riktiga mejl, ingen deploy, ingenting mot produktion, mot Neon bara SELECT. Delvis gjort = AVVIKELSE. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AT1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3. Spara pdftotext av kundguiden för 0188, 0115, 0117, 0162 i båda flödena före ändring till output/e2e_154/fore/.

## AT2 — gemensamt: Uppgifter om sökande
I alla fyra kommunerna: steget där sökanderoll och uppgifter fylls i ska säga att kunden väljer Privatperson, fyller i/kontrollerar sina uppgifter, väljer 'Samma person och adress som ovan' under Fakturamottagare och 'Nej' under Medsökande (om ingen annan ska stå som sökande), och klickar Nästa. Använd e-tjänstens ordagranna alternativtexter.

## AT3 — per kommun
a) 0117 Österåker: steg 1 heter 'Lov- eller anmälningspliktig åtgärd'. Raden/tabellraden om byggnadstyp tas bort (Österåker frågar inte). Steget Information om fastigheten: kryssa adressen och klicka på huset i kartan (eller kryssa 'Jag har inte möjlighet att ange punkt i kartan').
b) 0115 Vallentuna: steget Information om fastigheten: kontrollera adressen, peka ut byggnaden på kartan om ingen punkt är vald, klicka Nästa. Fastighetssökningen: välj HACKSTA 1:14 i listan (finns den två gånger, välj den första) — formulera generellt med kundens fastighet.
c) 0162 Danderyd: steg 1 'Lov- eller anmälningspliktig åtgärd'; fastighetssökningen visar förslag när man skriver (välj fastigheten i listan); tabellen 'Fyll i uppgifter' visar bara det Danderyd frågar efter (Vad vill du göra, Påverkas fasad, byggnadstyp, tilluftsintag); byggnadstypen fritidshus visas som 'Annan byggnad' (Max beslut).
d) 0188 Norrtälje: frågan 'Vilken typ av eldstad eller rökkanal gäller anmälan?' läggs till i tabellen när värdet finns (kryss för den eldstadstyp som valts i steg 2; finns ingen tydlig koppling, skriv 'Kryssa den typ som stämmer, t.ex. Braskamin'). Steget Information om fastigheten: kryssa adressen.

## AT4 — tester
Nya tester: per kommun att guidetexten innehåller de nya raderna och inte de borttagna; sidantal (1, 0162: 2); 0160 oförändrad (pdftotext före == efter).

## AT5 — riktig körning
Server med KUNDFLODE=1. Kör e2e för 0188, 0115, 0117, 0162 till output/e2e_154/<kod>/: kundguide.pdf, kundguide.png (sida 1), kundguide_text.txt. Öppna bilderna med Read och beskriv. Visa diff mot output/e2e_154/fore/ per kommun. Stoppa servern.

## AT6 — svit, dokument, avslut
Servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokument enligt Dokumentregler: STATUS.md (session 154 överst; Kända rester: raden om okartlagda sidor 0115/0117 ersätts med hänvisning till kartläggningsfilerna), docs/ref/kommuner_byggr.md, docs/ref/tester.md. Commit 1 'fix(session154): kundguiden efter kartlaggning av e-tjansterna', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 154 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
