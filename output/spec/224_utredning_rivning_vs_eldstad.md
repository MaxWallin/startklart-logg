# Session 224 — Utredning: skillnader mellan rivningsflödet och eldstadsflödet, förslag på förändringar (ingen kodändring). Begärd av Max i chatten 2026-10-20.

Max 2026-10-20: utred vilka skillnader som finns mellan rivningsflödet och eldstadsflödet och föreslå vilka delar som ska förändras. Bara läsning och lokala körningar: ingen kodändring, inga teständringar, ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under LK, LL, LM, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ (kundflöde, fasad, guide) först. All körning via bash scripts/k.sh. Högst 60 rader per Write/Edit. Använd ALDRIG ScheduleWakeup, Monitor eller bakgrundskommandon. Hela sviten körs inte (ingen kodändring); bara test_docs_storlek. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga på main (bara docs). Avsluta utan frågor.

## LK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/223/KLAR ska finnas (annars utred mot nuvarande main och skriv det). Skriv BASLINJE.

## LL — jämförelse
Kör båda flödena mot lokal server för 0160 LAHÄLL 12:9 med KUNDFLODE=1 (eldstad: Contura 510 Style, befintlig skorsten; rivning: ett komplementhus/garage enligt flödets standardval) och spara skärmbilder per steg i output/utredning_224/eldstad/ och output/utredning_224/rivning/ (öppna med Read och beskriv). Skriv docs/ref/rivning_vs_eldstad_224.md med en tabell per område: stegindelning och stegmätare, startsida/kort, pilotruta och pilottext, fastighetssök och kommunval, fältordning, standardvärden och 'Justera'-mönstret, felmeddelanden och validering (bara siffror, obligatoriska fält), Handlingar-knappen (snurra, tid), resultatsida/sista sidan, handlingar i zip och filnamn, guide (PDF, sidor, texter om eget BankID/Fakturamottagare/Medsökande/Efter startbeskedet), mejl/nedladdningslänk, mobil (375 px), språk och stavning, montörsflödet (KUNDFLODE=0), tester som finns för respektive flöde. För varje rad: Eldstad | Rivning | Skillnad | Förslag | Vem beslutar (Claude: rättning inom gränsen / Max: ändrat flöde, texter, krav till kommunen).
Nyckelord: rivning_vs_eldstad.

## LM — förslag och avslut
Sist i dokumentet: 'Förslag i prioordning' (högst 10 punkter, var och en med uppskattad sessionsstorlek S/M/L och om den kräver Max beslut). Commit med STATUS.md i SAMMA commit ('## ✅ Session 224 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 224)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 224 --bas <HEAD från LK> --inga-arkiv sist; rapporten även till output/korningar/224/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
