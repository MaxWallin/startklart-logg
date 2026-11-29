# 626 - Steg 0 backup: kartlagg allt som bara finns pa Macen (las-bara)

Max 2026-11-24: plan v2 Godkanns (output/spec/plan_skydd_moln_arbetssatt.md). Macen ar gammal och har INGEN backup. Denna session andrar ingenting - den kartlagger.

## AWX - inventering
1. Under /Users/max/StartKlart: lista allt som INTE ar sparat i git (git status --ignored --porcelain, git ls-files --others --exclude-standard), grupperat per toppmapp med antal filer och total storlek (du -sh). Lista .gitignore-raderna.
2. Utanfor repot: launchd-plistar for kon/vakten (~/Library/LaunchAgents/*startklart* eller som scripts/ko/ hanvisar till), deras sokvagar och vad de kor. Python-version och paket som kon kraver (pip freeze | wc -l, spara listan i output/korningar/626/pip_freeze.txt).
3. Hemligheter: lista FILNAMN och variabelNAMN (aldrig varden) i .env, lokal_hemligt/ och andra filer som innehaller nycklar/token (grep -l pa nyckelord, visa bara filnamn och radnummer). Markera vilka som ocksa finns pa servern (bara pastaende ur docs/kod, ingen ssh).
4. Data som inte kan aterskapas: output/ (beslutslogg, backlog, spec, korningar, natt, docs, kartlaggningar, utskick), data/ (cache vs kalla), inbox/, Neon-migrationer, R2/lagring for DoP-PDF:er (var finns originalen?).
5. Klassa varje grupp: A = finns redan i git/GitHub, B = maste till GitHub (ingen hemlighet, < 100 MB), C = hemlighet -> GitHub Secrets, D = cache/ateskapningsbar (behover ingen backup), E = for stort for git (forslag: annan lagring).

## AWY - forslag och avslut
Rapport output/korningar/626/rapport.md: tabell grupp / sokvag / storlek / klass A-E / atgard. Forslag: privat repo-namn, struktur, vad som pushas varje natt, vad som maste till Secrets, uppskattad storlek. Ingen push, ingen commit utom output/korningar/626/. Sist: HEAD main, git branch --show-current, raden SAMLAT.
