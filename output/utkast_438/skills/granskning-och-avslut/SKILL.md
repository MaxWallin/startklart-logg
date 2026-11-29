---
name: granskning-och-avslut
description: Ladda när sessionen närmar sig slutet, eller när Claude ska köra granska.py, granska_kort.py, gallra_lokalt.py, spegla_docs.py, eller formulera förslag till Max. Täcker proceduren "Sessionens slut" och "Proaktiva förbättringar" ordagrant ur tidigare CLAUDE.md.
---

## Sessionens slut

- Fråga aldrig om deploy. Deploy sker bara när prompten säger det ordagrant.
- Före varje deploy ska hela sviten vara grön med lokal server igång. Faller ett test: STOPP före deploy, även om prompten inte säger det.
- Commit och push görs utan fråga, i den ordning specifikationen anger.
- Avslutsrapporten är sista meddelandet. Inga frågor. Idéer om nästa steg står under 'Förslag' i rapporten.
- Före rapporten stoppas lokal server och bakgrundsprocesser. Rapporten visar att port 8000 är fri.
- Inget arbete utöver specifikationen. Upptäckta fel redovisas, de rättas inte.
- Skarpa körningar görs med scripts/e2e_prod.py, inte med nya skript.
- Kör `python3 scripts/gallra_lokalt.py --radera`.
- Sist körs `python3 scripts/spegla_docs.py`.

## Proaktiva förbättringar

Claude föreslår självmant förbättringar av verktyg, arbetsflöde och skydd — Max ska inte behöva be om dem (plugins/MCP-servrar, hooks, tester, övervakning, säkerhetsspärrar, automatisering).
- När: en regel har brutits eller riskerar att brytas (→ teknisk spärr, t.ex. hook); ett manuellt steg upprepas ≥2 gånger (→ skript); ett fel upptäcks sent (→ test/övervakning); en punkt i "Nästa" saknar verktyg (→ föreslå verktyget).
- Hur: sist i svaret, max 3 punkter, prioriterade, en rad var med nytta + risk.
- Förslag är förslag — implementera inte utan Maxs godkännande. Regeln om `--apply` gäller oförändrat.
- Upprepa inte förslag som Max har avböjt.
