# Session 151 — Kundflödet utan montör: installatörens kontaktuppgifter valfria, guidens texter och rutan 'Efter startbeskedet'. Beslut av Max 2026-10-15 09:00 (svar 1a, 2, 3 på utredningen i docs/ref/kundflode_bankid_utredning.md). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AQ1–AQ7, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/kundflode_bankid_utredning.md, docs/ref/frontend.md och docs/ref/tester.md först. Hitta filer med grep. All körning via bash scripts/k.sh.
- Gäller bara KUNDFLODE=1. Montörsflödet (KUNDFLODE=0) oförändrat: samma krav på fälten, samma guidetexter. Visa det med en jämförelse (AQ5).
- data/byggr/*.json ändras inte. Kundguidens layout (kundguide_layout.py) får bara ändras för att rymma rutan i AQ4, och bara på en väg som KUNDFLODE=0 inte går. Guiden ska fortsatt vara 1 sida (Danderyd 0162 får vara 2).
- Texterna nedan skrivs ordagrant (UTF-8 i HTML, unicode-escapes i Python). Inga andra texter ändras.
- Befintliga tester får inte ändras, tas bort eller skippas. Nya tester får inte skippas när servern är igång.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit.
- Inga riktiga mejl, ingen deploy, ingenting mot produktion, mot Neon bara SELECT. Delvis gjort = AVVIKELSE. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AQ1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AQ2 — installatören i steg 2 (beslut 1a)
I KUNDFLODE=1: kortets rubrik 'Entreprenör' blir 'Installatör'. 'Företagsnamn' är fortsatt obligatoriskt. 'Kontaktperson' och 'Telefon' blir valfria (ingen asterisk, inget required) med ledtexten 'Valfritt' i fältet. Servern (/api/eldstad/skicka och /api/generate/eldstad, där montor_namn och montor_telefon krävs i dag) kräver bara montor_firma när KUNDFLODE=1. Tomma värden får inte ge 'None' eller tomma parenteser i någon handling (guidens rad 'Vem/vilket företag som installerar' blir bara firmanamnet).

## AQ3 — guidens texter (beslut 2)
I KUNDFLODE=1 i kundguiden:
a) Pillerraden 'Du behöver BankID' blir 'Du behöver eget BankID'.
b) 'Skicka startbeskedet vidare till <firma>.' blir 'Vänta med installationen tills du fått startbesked.'
c) Rutan 'Frågor? Kontakta <firma>' visas bara när telefon eller kontaktperson är ifyllda; annars tas den bort helt.
d) Tidslinjens '<firma> installerar' behålls (firman är alltid känd).

## AQ4 — rutan 'Efter startbeskedet' (beslut 3)
Ny ruta i kundguiden i KUNDFLODE=1, efter 'Bra att veta', rubrik 'Efter startbeskedet', numrerad:
1. Nu får eldstaden installeras.
2. Installatören fyller i kontrollplanen när installationen är klar.
3. Boka besiktning hos sotaren (brandskyddskontroll).
4. Skicka in kontrollplanen och sotarens intyg till kommunen i e-tjänsten.
5. Vänta på slutbeskedet innan du eldar.
Om en befintlig rad i 'Bra att veta' säger samma sak som någon punkt ovan (t.ex. slutbesked): visa raden i rapporten och låt den stå kvar; ingen annan text ändras.

## AQ5 — tester och jämförelse
Tester: KUNDFLODE=1 utan kontaktperson och telefon ger 200 och en guide utan 'Frågor?'-rutan och utan 'None'; KUNDFLODE=1 med telefon visar rutan; KUNDFLODE=0 utan kontaktperson ger samma fel som före sessionen; guiden i KUNDFLODE=1 innehåller 'Du behöver eget BankID', 'Vänta med installationen tills du fått startbesked.' och de fem punkterna; sidantal 1 för 0160 och 2 för 0162. Jämförelse: pdftotext av kundguiden i KUNDFLODE=0 för 0160 före (baslinjens HEAD, sparad som textfil) och efter sessionen ska vara identisk (diff tom).

## AQ6 — riktig körning
Starta servern med KUNDFLODE=1. Skript scripts/e2e_151.py (förlaga e2e_150.py eller e2e_145.py, --bas http://localhost:8000, inga mejl) för 0160 och 0162: fyll Företagsnamn 'Testfirma AB', lämna kontaktperson och telefon tomma, gå hela vägen. Spara i output/e2e_151/<kod>/: steg2_390.png (installatörskortet synligt), kundguide.pdf, kundguide.png (sida 1 renderad), kundguide_text.txt, zip.txt. Öppna bilderna med Read och beskriv dem. Stoppa servern.

## AQ7 — svit, dokument, avslut
Servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokument enligt Dokumentregler: CLAUDE.md, STATUS.md (session 151 överst; skriv också om '## Nästa' punkt 1 till: 'Fastighetsägaren lämnar in själv med eget BankID — kundflödet (KUNDFLODE=1) är i produktion; texter och fält som förutsatte montören fasas ut (session 151). Okända sidor i e-tjänsterna kartläggs med Max BankID. Se docs/ref/kundflode_bankid_utredning.md.'), docs/ref/frontend.md, docs/ref/tester.md. Commit 1 'feat(session151): kundflode utan montor, guidetexter och efter startbesked', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 151 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
