# Kort granskning session 627

## COMMITS
Gren: origin/natt/2026-11-25 (ur rapport.md)
0d3cb2e Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627)

## FALLNA KOMMANDON
- 2026-11-25T00:16:47Z exit=1 git add scripts/skordare_290/ tests/test_skordare_621.py output/kartlaggning_621/kandidater.json output/kartlaggning_621

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AWZ - Grund
Status: OK
## AXA - Vagar
Status: OK
## AXB - Prova
Status: OK
## AXC - Avslut
Status: OK

## FORSLAG
- 0163 Sollentuna: hela www.sollentuna.se blockerar vart UA i robots.txt. Prova en kandidat pa service.sollentuna.se (e-tjanst) istallet; eller Googla fram ByggR-portalen direkt.
- 0186 Lidingo: lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/ vore en stabilare kandidat an FAQ-URL:n med ?/g270...?take=90 (som gav 404).
- Metod 'sitemap' hittar eldstad_url men utan att verifiera innehallet. Infor samma innehalls-kontroll som kandidat-vagen (eldstad+anmalan) for 'sitemap' med.
- Rubriktraff/bilagor fortfarande svag (0/4 - 2/5 for de flesta). Forstarkt bilaga_rader() + eget HANDLING_ORD-set per profil kan hojas till i session 628.
