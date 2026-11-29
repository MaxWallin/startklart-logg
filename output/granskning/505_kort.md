# Kort granskning session 505

## COMMITS
25be524 docs: uppdatera CLAUDE.md och STATUS.md
11d789b 505: nivatrianglar fria fran utanpaliggande skorsten

## FALLNA KOMMANDON
- 2026-11-12T06:40:06Z exit=1 git add output/korningar/505/ output/spec/505_fasad_nivaer_skorsten.md startklart/generators/fasadritning.py tests/test_

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fasadritning_tva_blad_501.py (HEAD)
  + ny: assert sx_vy is not None, namn

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AAC — rättning och test: OK
## AAD — avslut: OK

## FORSLAG
Inget särskilt. Regeln är generell via obstacles-lista; om framtida fall (t.ex. utanpåliggande vid långsida eller annan ritad kontur i höger-zonen) triggar samma krock applicerar koden samma 3 mm-luft utan ytterligare specialfall. Deploy väntar enligt Max 'Samla ihop grejer till en deploy'.
