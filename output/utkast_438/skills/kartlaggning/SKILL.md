---
name: kartlaggning
description: Ladda när sessionen ska kartlägga vad som läser CLAUDE.md eller andra docs maskinellt, inventera avsnitt (rader, byte), bygga flytt.tsv eller flytta avsnitt till skills. Används vid refaktor av CLAUDE.md eller docs/ref/.
---

## Kartlaggning

Proceduren som används för att inventera CLAUDE.md inför en refaktor:

1. **Avsnittsinventering.** Lista varje `##`-rubrik i CLAUDE.md med rader och byte. Skriv tabellen till `output/utkast_<NNN>/BASLINJE.md`.
2. **Maskinell läsning.** Grep under `scripts/`, `tests/` och `.claude/` efter `CLAUDE.md`, exakta avsnittsrubriker (t.ex. `## Avslutsrapport`, `## Referensfiler`) och strängar som citeras ur filen. För varje träff anteckna fil:rad och vad som krävs (rubrik, exakt rad, storlek).
3. **Avsnitt som inte får flyttas.** Markera i baslinjen vilka avsnittsrubriker som läses maskinellt (test_docs_storlek m.fl.). Dessa ska stå kvar ordagrant i nya CLAUDE.md.
4. **Extern hänvisning.** Lista deploy-/natt-specar och `docs/ref/`-filer som hänvisar till avsnitt i CLAUDE.md.
5. **Flytt.tsv.** Skriv en rad per icke-tom rad i dagens CLAUDE.md med `radnr <TAB> mal` där `mal` är `CLAUDE.md`, `skills/<namn>` eller `hook-forslag`. Ingen rad får sakna mål.
6. **Hookforslag.** Lista regler utan undantag som bör bli hook i stället för att stå i CLAUDE.md, med förslag på mönster.
7. **Prov.** Räkna rader och byte i nya CLAUDE.md. Kontrollera att varje icke-tom rad i dagens CLAUDE.md finns ordagrant i nya CLAUDE.md eller någon SKILL.md. Kontrollera att varje maskinellt läst avsnitt finns kvar ordagrant.

Skillen används i session 438 och vid framtida refaktor av docs.
