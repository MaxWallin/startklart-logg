# Session 308 — Utredning: varfor Chrome i kon (och Macens webblasare) tappar natet. Bara matning, inga systemandringar, ingen deploy.

Bakgrund: Chrome-preflighten (scripts/chrome_preflight.py, Playwright channel=chrome mot https://example.com/) foll 8/8 i 40 min i 304 och 307, efter hela sviten (bash scripts/svit.sh, -n 4). Samtidigt fungerar curl och Python requests mot startklart.ai. 2026-10-28 slutade aven Max Safari och Chrome fungera efter 304:s svit (omstart hjalpte), och bryggans filuppladdning fran Macen gav 'upload failed' under 304:s och 306:s sviter. Hypotes: nagot i hela sviten (fyra parallella Playwright-Chrome, lokal server, manga anslutningar) lamnar Macen i ett lage dar webblasarnas natverk (DNS eller anslutningar) hanger. Mal: hitta orsaken med matning och foresla atgard.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YK, YL, YM, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: dagtid direkt pa main. Inga systemandringar (ingen sudo, inga natverksinstallningar, ingen omstart av tjanster, inga brandvaggsandringar). Inga kommandon mot servern; mot startklart.ai bara GET /health. Doda aldrig processer utanfor Playwrights egen Chrome/Chromium (pkill -f 'Google Chrome for Testing' och Chrome startad med --headless av Playwright ar tillatet; Max egen Chrome ror du aldrig). Ingen produktkod andras. Hela sviten med bash scripts/svit.sh 308 (nohup + disown, sleep 500 + tail).

## YK — matverktyg och matning fore sviten
1. Nytt skript scripts/natdiagnos.py (ren ASCII-Python) som skriver en rad per prov med tid och resultat till output/natdiagnos/<etikett>.txt: (a) curl -sS -o /dev/null -w '%{http_code} %{time_total}' https://example.com/ och https://startklart.ai/health; (b) Python requests till samma; (c) socket.getaddrinfo('example.com', 443) med tid; (d) Playwright channel=chrome headless goto https://example.com/ (timeout 20 s); (e) samma med --disable-features=AsyncDns,DnsOverHttps; (f) samma mot https://93.184.215.14/ med ignore_https_errors=False (forvantat certfel = natet nar fram; timeout = natet nar inte fram); (g) Chrome med --log-net-log=output/natdiagnos/<etikett>_netlog.json for (d); (h) systemlage: antal processer som matchar Chrome/Chromium (pgrep -fc), antal TCP-anslutningar per tillstand (netstat -an -p tcp | awk ... | sort | uniq -c), ulimit -n, sysctl net.inet.ip.portrange.first och .last, launchctl print gui/$(id -u) | head -5 (i vilken kontext kon kor).
2. Kor skriptet med etikett fore. Nytt test tests/test_natdiagnos_308.py (skriptet finns, skriver alla provnamn, ror inget utanfor output/natdiagnos/ — testa med monkeypatch, inget riktigt natanrop i testet).
Nyckelord: natdiagnos.

## YL — under och efter sviten
1. Starta hela sviten (bash scripts/svit.sh 308). Kor natdiagnos med etikett under_1 efter 4 min och under_2 efter 8 min (medan sviten kor).
2. Nar sviten ar klar: etikett efter_0 direkt, efter_10 efter 10 min, efter_20 efter 20 min. Mellan efter_0 och efter_10: ar Chrome-processer kvar (pgrep), skriv deras kommandorader (forkortade) och starttid. Doda inga.
3. Om (d) faller i efter_0: lat Playwright-Chrome-processerna fran sviten (bara 'Google Chrome for Testing' / --headless-processer startade av Playwright) stangas med pkill -f 'Google Chrome for Testing', vanta 30 s och kor etikett efter_rensning.
4. Las netlog for det fallna provet (sok pa DNS, HOST_RESOLVER, SOCKET, ERR_) och redovisa var Chrome fastnar (DNS-uppslag, TCP-anslutning, TLS, proxy).
Nyckelord: netlog.

## YM — slutsats, tester och avslut
Tabell i rapporten: prov × etikett (OK/FEL + tid). Slutsats: nar borjar felet, vilka prov faller (bara Chrome? bara DNS?), hjalper rensning av kvarvarande Chrome, och troligaste orsak. Under Forslag: konkret atgard (t.ex. -n 2, stang Playwright-Chrome i conftest teardown, Chrome-flagga, preflight mot annan adress) med nytta och risk; systemandringar bara som forslag till Max. Commit (scripts/natdiagnos.py, testet, output/natdiagnos/*.txt men inte netlog-filer over 1 MB) med STATUS.md i SAMMA commit ('## ⏳ Session 308 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 308)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 308 --bas <HEAD fran YK> sist; rapporten aven till output/korningar/308/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
