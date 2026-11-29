# Session 309 — Chrome i kon: prova --disable-quic och annan preflight-adress medan felet pagar + leta efter systempaverkan i testerna. Ingen deploy.

Bakgrund (308, 27ef9f7): efter att hela sviten startat nar Playwright-Chrome ingenting (timeout), i minst 20 min efter sviten, medan curl/requests/DNS fungerar. 308:s netlog: QUIC mot IPv6 ger -109 ADDRESS_UNREACHABLE och -356 QUIC_HANDSHAKE_FAILED. Men Chrome kor TCP parallellt med QUIC, sa QUIC ensamt forklarar inte varfor sidan inte laddas — och Max Safari slutade ocksa fungera efter sviten i morse. Felet pagar troligen just nu (308:s svit 12:11-12:23Z): utnyttja det.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YN, YO, YP, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: dagtid direkt pa main. Inga systemandringar (ingen sudo, inga natverksinstallningar, inga omstarter av tjanster). Inga kommandon mot servern; mot produktionen bara GET /health. Doda aldrig processer utanfor Playwrights egen Chrome. Ingen produktkod andras (startklart/, static/, data/). Kor INTE hela sviten (den startar felet); bara berorda testfiler + test_docs_storlek.

## YN — prov medan felet pagar (fore allt annat)
Kor scripts/natdiagnos.py med etikett 309_start (ska visa felet). Prova sedan med Playwright channel=chrome headless, timeout 20 s, varje variant mot https://example.com/ OCH mot produktionens /health (adressen ur scripts/pw_prod.py eller CLAUDE.md, skriv den inte i prompten): (1) som idag; (2) args ['--disable-quic']; (3) ['--disable-quic', '--disable-ipv6']; (4) ['--disable-quic','--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE example.com'] (bara om (2)-(3) faller; annars hoppa); (5) Playwright webkit (pw.webkit) om installerat, annars skriv 'webkit saknas'. Netlog for (2) om den faller; redovisa forsta net_error per anslutningsforsok (TCP: SOCKET_CONNECT/TCP_CONNECT). Kontrollera ocksa: netstat -rn -f inet6 | head -20 och ifconfig | grep -c inet6 (finns IPv6-route?), scutil --proxy, scutil --dns | head -30, och (utan sudo) ls /Library/SystemExtensions/ 2>/dev/null samt systemextensionsctl list 2>/dev/null (vilka natverksfilter finns).
Nyckelord: disable-quic.

## YO — systempaverkan i testerna
Sok i tests/ och scripts/ (rg -n) efter: networksetup, scutil, route , ifconfig, pfctl, launchctl, /etc/hosts, setdefaulttimeout, HTTP_PROXY, HTTPS_PROXY, NO_PROXY, os.environ[.*PROXY, --proxy-server, socket.socket(.*SOCK_DGRAM, killall, pkill. Redovisa varje traff med fil:rad och om den kan paverka andra processer an testets egen.
Om (2) eller (3) i YN fungerar: lagg till flaggorna i scripts/pw_prod.py:starta_chrome for alla varianter (bara dar), och lat chrome_preflight.py ta --url (standard ofarandrad example.com) — nya tester i tests/test_pw_prod_flaggor_309.py (flaggan finns i args for alla tre varianter; --url tas emot). Kor python3 -m scripts.chrome_preflight och visa resultatet.
Nyckelord: rg.

## YP — avslut
Slutsats i rapporten: hjalper --disable-quic (och/eller ipv6), finns systempaverkan i testerna, vad nasta steg ar (t.ex. halvera sviten for att hitta testfilen som utloser felet — gors forst efter Max omstart, eftersom felet maste vara borta fore matningen). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 309 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 309)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 309 --bas <HEAD fore> sist; rapporten aven till output/korningar/309/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
