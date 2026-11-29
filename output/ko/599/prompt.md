Session 599 — Test 475 foll i deploy 598: orsak och stabilisering. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/599_test_475_stabil.md (2503 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash (git worktree i /tmp ar tillatet). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Andras bara static/js/eldstad.js + static/index.html (om regression) eller tests/test_skorsten_nock_475.py (om timing), enligt ARX. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Starta egen server bara om ingen lyssnar, stang den du startade. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_skorsten_nock_475.py (bara vantan pa NVI-radens text, samma forvantan; bara om ARW visar timing)

Beteckningar:
ARW — orsak
ARX — ratta
ARY — avslut

Nyckelord:
ARW: worktree
ARX: Status
ARY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/599/rapport.md.
Rapportrad: ARW, ARX, ARY
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
