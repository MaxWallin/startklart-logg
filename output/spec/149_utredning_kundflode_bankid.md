# Session 149 — Utredning: fastighetsägaren lämnar in själv med eget BankID. Godkänd av Max i chatten 2026-10-15 07:15. Ingen kod ändras.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AO1–AO6, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och docs/ref först. Hitta filer med grep. All körning via bash scripts/k.sh.
- Utredning: ingen fil under startklart/, static/, scripts/, tests/ eller data/ ändras. Enda nya filen är docs/ref/kundflode_bankid_utredning.md (plus STATUS.md/CLAUDE.md enligt Dokumentregler).
- Ingen server mot produktion, inga mejl, ingen deploy, mot Neon bara SELECT. Lokal server får startas för att läsa sidor.
- Påstå inget om kommunernas e-tjänster som inte står i data/byggr/*.json, docs/ref eller tidigare e2e-utdata. Okänt skrivs 'okänt (kräver BankID-inloggning)'.
- Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

## AO1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AO2 — dagens kundflöde (KUNDFLODE=1)
Kartlägg flödet som det är i main: varje steg och sida i ordning, vad kunden fyller i, vad som laddas ner (zip-medlemmar, guide), vad mejlet innehåller och till vem, och var guiden beskriver inlämningen i kommunens e-tjänst. Per kommun (0160, 0188, 0115, 0117, 0162): e-tjänstens namn, inloggning, de steg guiden visar och vilka sidor som saknas i kartläggningen. Källor med fil:rad. Använd senaste e2e_prod_* för guide_text.txt och resultatsida_text.txt.

## AO3 — montörens kvarvarande roll
Lista allt i KUNDFLODE=1 som fortfarande förutsätter montören eller StartKlart som ombud (texter, fält, fullmakt, mejlmottagare, kontaktuppgifter, ansvarig för egenkontroll, sotare/besiktning efter installation). Ange fil:rad och om det är text eller logik. STATUS ## Nästa 1 säger 'Session 120 deployas inte' medan beslutsloggen säger att 120–140 deployades i 141: reda ut vad som gäller och skriv det.

## AO4 — glapp mot målet
Målet (Max): fastighetsägaren gör allt själv och lämnar in med eget BankID, utan att montören behöver vara med. För varje kommun: vad kunden måste göra efter nedladdningen som guiden inte täcker, vad som är okänt, och risken för komplettering. Mått: startbesked utan komplettering.

## AO5 — förslag
Numrerad lista med förslag: vad, varför, storlek (S/M/L), om det kräver Max beslut (nytt flöde, texter kunden ser, vad som lämnas in, personuppgifter) eller ligger inom Claudes gräns, och vilka som kan köras i kön utan inloggning. Högst 12 förslag, viktigast först. Skriv AO2–AO5 till docs/ref/kundflode_bankid_utredning.md.

## AO6 — dokument och avslut
STATUS.md och CLAUDE.md enligt Dokumentregler (bara en hänvisning till den nya filen). Commit 1 'docs(session149): utredning kundflode med eget bankid', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 149 --bas <HEAD före sessionen>. Skriv därefter rapporten.
