# Session 697 - BACKUP-forberedelse (Max 2026-11-29: Macen kan ga sonder). Inventering av allt som bara finns pa Macen + textpaket for kopiering till claude.ai-projektet. Inga commits, ingen push.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHA, BHB, exakt de och inga andra.

## Bakgrund
output/ ar helt gitignorerad -> specar, beslutslogg, kartlaggningar (BankID), korningar finns bara pa Macen. Lokal main ligger 3 commits fore origin (push vantar pa Max GitHub-token). Claude kopierar textpaketen till claude.ai-projektet via bryggan.

## BHA - inventering (las-bar)
1. git log --oneline origin/main..HEAD; git status --short | head -50.
2. Storlek per toppmapp i output/ (du -sh output/* | sort -h | tail -40) och totalt.
3. Otrackade/ignorerade filer UTANFOR output/ som inte ar cache: git status --ignored --short | grep -v -E '__pycache__|\.pyc|\.log$|^!! output/' | head -80. Hemliga filer (.env, lokal_hemligt/, *.key, *.pem): bara sokvag och storlek, ALDRIG innehall.
4. launchd: ls ~/Library/LaunchAgents | grep -i -E 'startklart|ko|vakt|bevak' (bara namn). Var ligger plist-kallan i repot (grep -rl 'LaunchAgents' scripts/ | head)?
5. Andra mappar utanfor repot som projektet anvander (grep -rhoE '/Users/max/[A-Za-z0-9_./-]+' scripts/ startklart/ CLAUDE.md | sort -u | head -40).
Nyckelord: inventering.

## BHB - textpaket
Skapa output/backup_697/ med:
a) git format-patch origin/main..HEAD -o output/backup_697/patchar/ (3 patchar).
b) kartlaggningar.md: alla output/spec/kartlaggning_*.md sammanslagna (rubrik '===== <filnamn> =====' fore varje).
c) specar_index.md: lista over alla filer i output/spec/ med storlek och datum (ls -la), samt de 40 senaste specarna (efter mtime, uteslut kartlaggning_*) sammanslagna i specar_senaste.md.
d) korningar_rapporter.md: output/korningar/<NNN>/rapport.md for NNN >= 640 sammanslagna (rubrik per fil).
e) natt.md: alla output/natt/*.md sammanslagna.
f) ovrigt.md: output/ARBETSSATT.md, output/docs/*.md (utom LAGE.md), sammanslagna.
Redovisa storlek per fil (wc -c). Ingen fil i backup_697 far innehalla hemligheter: kor grep -l -i -E 'token|password|losenord|api_key|secret|BEGIN .*PRIVATE' output/backup_697/* och redovisa traffar med radnummer (inte innehall); traffar: STOPP for den filen (flytta den till output/backup_697/karantan/).
Nyckelord: SAMLAT.
