# Session 114 — Varför test_forhandsvisa_och_skicka_text_plain_lika faller, och stopp före deploy vid rött test. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna F1–F5, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/eldstad_mejl.md och docs/ref/tester.md före F2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply.
- Skriv orsaken bara när utdata visar den. Annars: 'orsaken är inte fastställd'.
- Ett test får ändras bara om F2 visar att testet självt är felet (till exempel att det beror på data i en delad databas eller på ordningen mellan tester), och då ska det stå i rapporten vad som ändrades och varför. Ett test ändras aldrig bara för att bli grönt.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 113)
Godkänt: deployen av db35771, 810 Classic dold (150 till 149 modeller, 810 kvar), C810-CPR-251015 för 810, skarpt utskick för Täby med identisk text i förhandsvisning och utskick.
Fel: i baslinjen före deployen föll tests/test_mejl_text_plain.py::test_forhandsvisa_och_skicka_text_plain_lika (1 failed, 1774 passed). I session 112 var samma svit grön (1775 passed). Deployen gjordes ändå, eftersom specen för 113 inte sa att den skulle stoppa. Det är min miss i specen. Utskicket i produktion visar att texterna var lika, men varför testet faller är okänt.
Mellan 112 och 113 ändrades ingen kod. Det som ändrades är data: rader i Neon (810 Classic dold, nummer för 810, nya rader i mejl_utskick) och tiden.

## F1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara c06acbe, annars STOPP), pytest-slutrad med lokal server igång.

## F2 — orsaken (endast läsning och körning av tester)
a) Kör testet ensamt fem gånger. Visa slutraden för varje, och hela felutskriften för det första fallet som faller.
b) Kör hela tests/test_mejl_text_plain.py ensamt, och sedan hela sviten med lokal server igång. Visa slutraderna och felutskriften.
c) Visa testets kod och vad det hämtar ur databasen eller miljön: Neon (till exempel gränserna per ärende och per dygn i mejl_utskick), tid, filer, tillstånd från andra tester.
d) Skriv orsaken bara om utdata visar den.

## F3 — rättning
Är felet i produkten: rätta koden, och skriv det. Ingen deploy i den här sessionen.
Är felet i testet: gör testet oberoende av delad data och av ordningen, utan att det slutar pröva det det ska pröva (att text_plain i förhandsvisning och utskick är exakt den text/plain-del som skickas).
Visa att testet går grönt tio gånger i rad ensamt och två gånger i hela sviten.

## F4 — regel i CLAUDE.md
Lägg till under arbetsreglerna: 'Före varje deploy ska hela sviten vara grön med lokal server igång. Faller ett test: STOPP före deploy, även om prompten inte säger det.' Visa raden.

## F5 — sviten, dokumenten, commits
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 114 överst, med det F2 och F3 visade. Visa head -20 STATUS.md.
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
