# Session 262 — Utredning: varför Chrome/Playwright på Macen inte når internet (261 preflight timeout trots --no-proxy-server; fungerade i 259). Ingen deploy, inga anrop mot produktionen.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under RI, RJ, RK, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Ren ASCII i Python med unicode-escapes, enkla citattecken. Högst 60 rader per Write/Edit. Ingen produktkod och inget befintligt test ändras. Stäng ALDRIG av TLS-verifiering (inget --ignore-certificate-errors, ingen CERT_NONE, ingen verify=False, inget -k). Ändra inga systeminställningar, inga certifikat i nyckelringen, inga filer utanför repot och output/. Anrop bara mot https://example.com/ och https://www.google.com/ (inte produktionen). Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Radera inget. Inga mejl. Commit och push utan fråga på main (bara nya filer under docs/ref/ och scripts/, och STATUS.md). Avsluta utan frågor.

## RI — baslinje och mätning
Kräv output/ko/261/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa: scutil --proxy, networksetup -getwebproxy Wi-Fi, networksetup -getsecurewebproxy Wi-Fi, networksetup -getautoproxyurl Wi-Fi, env | grep -i proxy (bara namn och värden utan lösenord), curl -sS -o /dev/null -w '%{http_code}' https://example.com/ (med verifiering). Läs output/korningar/259/k.log och 261/k.log: vad skilde preflighten (args, channel, headless, profil, tid)? Skriv BASLINJE.

## RJ — prova varianter (bara example.com och google.com, timeout 20 s var)
Ett skript scripts/chrome_natprov.py som provar i tur och ordning och skriver en tabell (variant, url, status eller fel, ms) till output/korningar/262/natprov.txt: (a) channel='chrome' args ['--no-proxy-server']; (b) channel='chrome' utan args; (c) channel='chrome' args ['--proxy-server=direct://', '--proxy-bypass-list=*']; (d) launch_persistent_context med ny tom profil i /tmp + '--no-proxy-server'; (e) Playwrights egen chromium om den finns, annars 'saknas'; (f) som (a) men headless=False. Kör skriptet två gånger med 2 min mellanrum. Ingen variant får stänga av TLS-verifiering. Nyckelord: natprov.

## RK — avslut
Skriv docs/ref/chrome_nat_mac.md (högst 60 rader): vilka varianter fungerar, trolig orsak bara om utdata visar den, annars 'orsaken är inte fastställd', och rekommenderad start för Playwright mot produktion. STATUS.md: '## ⏳ Session 262 ...' överst, 'Senast uppdaterad: 2026-10-24 (session 262)'; test_docs_storlek passerar (bara den testfilen, inte hela sviten). Commit, push main. spegla_docs.py. granska.py --session 262 --bas <HEAD från RI> sist; rapporten även till output/korningar/262/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
