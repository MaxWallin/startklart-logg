# Session 127 — Skippade tester, Danderyds situationsplan i guiden, fasadkravet i dokumenten, utredning om egen fasadritning. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna U1–U7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/eldstad_mejl.md, docs/ref/kommuner_byggr.md, docs/ref/lantmateriet.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. startklart/generators/kundguide_layout.py ändras inte.
- Kommunernas krav (startklart/data/byggr/*.json, lage, fasad_rokkanal_typer) ändras inte. Ett namn, fält-id eller alternativ lånas aldrig från en annan kommun. OpenStreetMap/Overpass används inte.
- Ett befintligt test får inte ändras så att det förväntar sig något annat än förut, och inget test tas bort eller markeras skip. Ett nytt test du själv skriver i sessionen får inte heller skrivas om för att passa koden. Går ett test inte att få grönt: AVVIKELSE med utdata.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT. Inget skript med --apply eller --skicka.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav).
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE. EJ KÖRD med orsak. Orsaker visas med utdata, de antas inte.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Beslut av Max 2026-10-12: fasadritning krävs i alla fem kommuner även när eldstaden ansluts till befintlig skorsten. Vallentunas webbsida listar 'Fasadritning i skala 1:100. Rita in skorstenen/rökrör placering.' utan undantag. Beteendet efter session 126 behålls. Det tidigare pilotbeslutet att befintlig skorsten inte kräver fasadritning i Täby, Norrtälje och Vallentuna gäller inte längre.
Session 125 hade 1 skipped i hela sviten. Session 126 hade 19 skipped redan i första körningen 11:25Z.
I session 126 skrev Claude Code först testet test_taby_befintlig_inte_kravs och skrev sedan om det till test_befintlig_lika_som_invandig_nar_falt_finns. Det blev rätt i sak efter beslutet ovan, men sättet bryter mot regeln om tester.
Danderyd 0162: situationsplanen finns nu i zip och mejl, men guiden nämner den inte, eftersom 0162.json saknar fält för den.

## U1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 44ecee2 (BASLINJE OK, annars STOPP). git log --oneline -3.

## U2 — skippade tester
a) Servern startad med server.sh. python3 -m pytest tests/ -q -rs. Visa varje skippad test med orsak.
b) Jämför med 125: git log och git diff c79625d..44ecee2 -- tests/ conftest.py pytest.ini setup.cfg. Visa vad som gjorde att fler tester skippas.
c) Rätta orsaken så att högst 1 test skippas, utan att ändra vad något test förväntar sig. Beror en skip på miljön (server, webbläsare, miljövariabel): rätta miljön eller hur testerna startar den.
d) Lägg till en rubrik SKIPPADE i scripts/granska.py: antalet skipped ur varje pytest-slutrad i loggen. Fler än 1 i sista hela körningen ger raden 'FLER AN 1 SKIPPAD'. Test för det.
e) Ny pytest-slutrad med servern igång.

## U3 — Danderyds situationsplan i guiden
a) Guiden för 0162 nämner situationsplanen med samma filnamn som i zip-filen, och att e-tjänsten inte har något eget fält för den. Texten kommer ur samma källa som mejlet (startklart/mejl/upload.py), inte ur en egen sträng i guiden. Visa texten.
b) Inga andra kommuners guide ändras: hela texten ur kundguide.pdf (pypdf) för alla fem före och efter, och diff. Bara 0162 får skilja sig.
c) Test: för varje kommun finns varje fil i zip (utom kundguide.pdf) nämnd i guiden och i mejlet.

## U4 — fasadkravet i dokumenten
Sök i CLAUDE.md, STATUS.md, docs/ och scripts/pilotklart.py efter text som säger att befintlig skorsten inte kräver fasadritning. Visa träffarna. Rätta texten i dokumenten enligt beslutet. scripts/pilotklart.py och dess tester: visa vad som gäller fasad vid befintlig skorsten, ändra ingenting, redovisa om det strider mot beslutet.

## U5 — utredning: kan StartKlart rita en enkel fasadritning
Bara utredning, ingen kod. Skriv docs/ref/fasadritning_utredning.md (högst 120 rader) med:
a) Vad varje kommun kräver av fasadritningen, ordagrant ur fasad_text och fasad_kalla i koden, med källa.
b) Vilka uppgifter som behövs för en fasadritning i skala 1:100 med skorstenens placering: byggnadens längd och bredd, höjd, takform, taklutning, nockhöjd, skorstenens läge och höjd över tak.
c) För varje uppgift: finns den redan i StartKlart (fil och funktion), kan den hämtas från Lantmäteriets tjänster som redan används (enligt docs/ref/lantmateriet.md, med tjänstens namn), eller måste kunden ange den. Gissa inte vad en tjänst innehåller: står det inte i koden eller i docs/ref, skriv 'okänt'.
d) Vad Boverkets regler säger om skorstenens höjd över tak, med källa om den finns i koden eller docs, annars 'ej i koden'.
e) Tre möjliga upplägg med vad kunden måste göra i varje, och vad som är okänt.
Visa hela filen.

## U6 — körning, hela sviten och dokumenten
a) Servern med KUNDFLODE=1 MEJL_AKTIV=0. e2e_prod.py --rokkanal befintlig --ut output/e2e_127/<kod> för alla fem. Visa zip.txt och guidens rad om situationsplanen för 0162.
b) pytest-slutrad med servern igång (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern.
c) Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 127 överst; under Nästa: 'Utredning om egen fasadritning, se docs/ref/fasadritning_utredning.md'), docs/ref/tester.md, docs/ref/eldstad_mejl.md (Danderyds guide). head -20 STATUS.md.

## U7 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. bash scripts/server.sh status. python3 scripts/spegla_docs.py (ska också spegla docs/ref/fasadritning_utredning.md). git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 127 --bas 44ecee2, visa FALLNA KOMMANDON och SKIPPADE ur output/granskning/127.md. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
