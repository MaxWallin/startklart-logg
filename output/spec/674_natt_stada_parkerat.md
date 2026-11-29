# 674 - Natt: arkivera output/parkerat_* som redan finns i main

Bakgrund: output/parkerat_647_648/, parkerat_651/, parkerat_666/, parkerat_670/, parkerat_671/ ar parkerade patchar/underlag fran 11-26/11-27. Allt ska vara inne i main (664, 663, 668, 670, 671). Inget raderas; bara flytt till output/arkiv/parkerat_2026-11-28/. Kod, tester och git-historik rors inte. Ingen commit, ingen push, ingen grenbyte.

## BEQ - kontroll
git status och git branch --show-current (ska vara main, ren utom output/: annars STOPP). For varje mapp ovan: lista filer med storlek. For varje *.patch: bash scripts/k.sh git apply -R --check <patch> mot arbetskopian (main). Tabell: mapp, fil, 'inne i main' ja/nej/ej patch. Ar mappen sparad i git (git ls-files output/<mapp>): skriv det och flytta INTE den mappen.
Nyckelord: kontroll.

## BER - flytt och avslut
Flytta med mv (aldrig rm) bara de mappar dar ALLA patchar ar 'ja' och mappen inte ar sparad i git, till output/arkiv/parkerat_2026-11-28/<mapp>. Ovriga lamnas med skal. Redovisa ls output/arkiv/parkerat_2026-11-28/ och att antal filer fore = efter. Nekas mv av en hook: STOPP for den mappen.
Rapport till output/korningar/674/rapport.md. Sist: git status (ingen andring utanfor output/), git branch --show-current (main), raden SAMLAT. VPS ej kontrollerad.
