# Kort granskning session 149

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-15T05:47:43Z exit=2 python3 scripts/baslinje.py
- 2026-10-15T05:48:03Z exit=1 ls data/byggr/
- 2026-10-15T05:58:54Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AO1 — baslinje — Status: OK
## AO2 — dagens kundflöde (KUNDFLODE) — Status: OK
## AO3 — montörens kvarvarande roll — Status: OK
## AO4 — glapp mot målet — Status: OK
## AO5 — förslag — Status: OK
## AO6 — dokument och avslut — Status: OK

## FORSLAG
Se AO5 ovan. Prioriterade (högst nytta):
1. Gör Entreprenör-kortet valfritt i KUNDFLODE=1 (nytta: utan den här ändringen behöver kunden fortfarande veta montörens kontaktuppgifter; risk: ändrar vad som visas i guidens tabell `Vem/vilket företag installerar`).
2. Byt ut texterna i kundguiden när `firma` saknas (nytta: tar bort montörsantagandet i tre texter; risk: liten).
3. Kartlägg sidorna `Typ av ansökan/anmälan` och `Information om fastigheten` i 0115/0117/0162/0188 med en BankID-session (nytta: tar bort tre `okänt (kräver BankID-inloggning)`; risk: kräver Max + BankID + Playwright MCP).
