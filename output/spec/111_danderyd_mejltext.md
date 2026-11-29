# Session 111 — e2e_prod.py för fastighet utan block och med hela mejltexten, skarp körning för Danderyd. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna C1–C6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/eldstad_mejl.md före C3. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Den enda kod som ändras är scripts/e2e_prod.py och dess tester. Ingenting i startklart/ ändras.
- Ingen deploy. Mot servern och produktion körs bara de kommandon som står ordagrant i prompten, och bara under sin beteckning. Tillåtet utöver dem: SELECT mot Neon, GET mot https://startklart.ai/health och scripts/e2e_prod.py utan --skicka.
- Exakt ett mejl skickas, i C4, till exakt info@startklart.ai. Misslyckas det görs inget nytt försök.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_prod_110/ efter session 110)
Godkänt: deployen av 08449bc, 401-provet i containern, flygbild med täckning 1,00 i fyra kommuner (Österåker och Norrtälje granskade), det skarpa utskicket för Österåker och sidan efter utskicket.
Två brister i scripts/e2e_prod.py:
1. --block och --enhet krävs, så MENJA 6 i Danderyd fick köras med --block "".
2. mejl_text.txt innehåller bara kundmeddelandet och bilagelistan, inte hela mejlets text. Raden 'Inga rader med saknas i mejl_text.txt' i session 110 bevisar därför ingenting. Guiden i paketet har raderna 'Fasadritning Saknas — kontakta din montör' och 'Prestandadeklaration skorsten saknas — kontakta din montör', så kedjan fungerar troligen, men mejlets egen text granskades aldrig. I session 97 innehöll mejl_text.txt hela texten med e-tjänstens adress, stegen och BILAGOR.

## C1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 4de8869, annars STOPP), pytest-slutrad.

## C2 — fastighet utan block
--block får utelämnas. Utan --block söks fastigheten som '<trakt> <enhet>', med --block som '<trakt> <block>:<enhet>'. Test för båda formerna. Kör lokalt (http://localhost:8000, utan --skicka) för 0162 MENJA 6 utan --block, till output/e2e_111/lokalt_0162/. Visa zip.txt.

## C3 — hela mejltexten
a) Visa var mejlets text/plain byggs och vilken väg förhandsvisningen hämtar den från. Skriv om förhandsvisningens svar redan innehåller hela texten.
b) scripts/e2e_prod.py sparar hela mejlets text/plain, som den byggs för utskicket, i mejl_fulltext.txt. Hämta den samma väg som produkten bygger mejlet, inte genom att sätta ihop den i skriptet. mejl_text.txt ändras inte.
c) Kör lokalt utan --skicka för 0117 MARGRETELUND 13:4 till output/e2e_111/lokalt_0117/. Visa hela mejl_fulltext.txt. Förväntat: e-tjänstens adress, stegen, BILAGOR med raderna 'Fasadritning: saknas, kontakta din montör' och 'Prestandadeklaration skorsten: saknas, kontakta din montör' (Österåker kräver båda). Skiljer sig etiketten mellan Observera, mejlet och guiden: skriv AVVIKELSE med de tre texterna. Rätta inte i produkten.
Test för b.

## C4 — skarp körning, Danderyd
Görs bara om C2 och C3 är klara. Annars: EJ KÖRD med orsak.
Före körningen: visa med grep vilka mottagaradresser scripts/e2e_prod.py fyller i. Är någon inte exakt info@startklart.ai: STOPP.
Kör kommandot under C4 i prompten, en gång.
Visa: cat resultatsida_text.txt, cat mejl_bilagor.txt, cat zip.txt, cat mejl_fulltext.txt, svar.json utan personuppgifter (kopia_status och antal bilagor), raden i mejl_utskick för körningens run_id (status, maskerad mottagare, antal bilagor), knappens text efter utskicket och ls -la på mappen.

## C5 — hela sviten och dokumenten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 111 överst. 'Nästa', punkt 2: lägg till Danderyd (session 111) om C4 lyckades. Visa head -20 STATUS.md.

## C6 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under C6 i prompten, så att servern har samma commit som origin. Bilden byggs inte om. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom.
