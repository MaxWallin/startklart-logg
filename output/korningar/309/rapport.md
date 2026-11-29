# AVSLUTSRAPPORT session 309

## YN — prov medan felet pagar (disable-quic)

Felet pagar fortfarande vid matningens start. `scripts/natdiagnos.py --etikett 309_start`:

```
2026-10-28T13:37:16Z a_curl_example OK ret=0 tid_ms=99 stdout=200 0.081215
2026-10-28T13:37:18Z a_curl_startklart OK ret=0 tid_ms=1953 stdout=200 1.937545
2026-10-28T13:37:19Z b_req_example OK status=200 tid_ms=259
2026-10-28T13:37:19Z b_req_startklart OK status=200 tid_ms=412
2026-10-28T13:37:19Z c_dns_example OK antal=4 tid_ms=1
2026-10-28T13:37:51Z d_pw_example FEL tid_ms=32319 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
2026-10-28T13:38:24Z e_pw_asyncdns FEL tid_ms=32154 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
2026-10-28T13:38:56Z f_pw_ip FEL tid_ms=32196 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://93.184.215.14/", waiting until "domcontentloaded"\n')
2026-10-28T13:39:28Z g_pw_netlog FEL tid_ms=32204 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
2026-10-28T13:39:28Z h_system OK pgrep_chrome= pgrep_chromium= pgrep_pw_chrome= netstat=1 (state);  17 ESTABLISHED;   4 LISTEN;   6 TIME_WAIT;   1 servers); ulimit_n=unlimited portrange_first=49152 portrange_last=65535 launchctl=gui/501 = {|	type = login|	handle = 100003|	active count = 361|	service count = 360|
```

Variant 1 (default), 2 (`--disable-quic`), 3 (`--disable-quic --disable-ipv6`) mot `https://example.com/` + `https://startklart.ai/health`:

```
1_default example status=None ms=21217 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
2_quic example status=None ms=21178 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
3_quic_ipv6 example status=None ms=21115 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
5_webkit example status=None ms=5 fel=webkit saknas: Error("BrowserType.launch: Executable doesn't exist at /Users/max/Library/Caches/ms-playwright/webkit-2359/pw_run.sh
1_default startklart status=None ms=21184 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://startklart.ai/health", waiting until "domcontentloaded"\n')
2_quic startklart status=None ms=21201 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://startklart.ai/health", waiting until "domcontentloaded"\n')
3_quic_ipv6 startklart status=None ms=21383 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://startklart.ai/health", waiting until "domcontentloaded"\n')
5_webkit startklart status=None ms=2 fel=webkit saknas: Error("BrowserType.launch: Executable doesn't exist at /Users/max/Library/Caches/ms-playwright/webkit-2359/pw_run.sh
```

Variant 4 (`--disable-quic --host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE example.com`):

```
4_hostrules example status=None ms=21211 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
4_hostrules startklart status=None ms=1301 fel=Error('Page.goto: net::ERR_NAME_NOT_RESOLVED at https://startklart.ai/health\nCall log:\n  - navigating to "https://startklart.ai/health", waiting until "domcontentloaded"\n')
```

Netlog for variant 2 (forsta net_error per anslutning):

```
('17644958', '96', {'net_error': -109})
('17644958', '47', {'address': '[2001:4860:4860::8888]:443', 'net_error': -109})
('17645453', '107', {'net_error': -3})
('17665595', '310', {'after_active_sessions_size': 0, 'after_all_sessions_size': 0, 'before_active_sessions_size': 0, 'before_all_sessions_size': 0, 'net_error': -3, 'quic_error': 'QUIC_CONNECTION_CANCELLED'})
```

Systemkontroller:

```
Routing tables

Internet6:
Destination                             Gateway                         Flags           Netif Expire
default                                 fe80::a28a:6ff:fed2:ef00%en0    UGcIg             en0       
default                                 fe80::%utun0                    UGcIg           utun0       
default                                 fe80::%utun1                    UGcIg           utun1       
default                                 fe80::%utun2                    UGcIg           utun2       
---
ifconfig_inet6_count=9
---
<dictionary> {
  ExceptionsList : <array> {
    0 : *.local
    1 : 169.254/16
  }
  FTPPassive : 1
}
---
DNS configuration

resolver #1
  nameserver[0] : 80.58.61.250
  nameserver[1] : 80.58.61.254
  if_index : 5 (en0)
---
0 extension(s)
```

Forvantat: `--disable-quic` skulle ta bort QUIC-forsoken. Faktiskt: netlog visar fortfarande `QUIC_CONNECTION_CANCELLED` + `-109` mot `[2001:4860:4860::8888]:443` + timeout 20 s. Flaggan rar inte pa HTTPS-RR-metadatan ur DNS.

Status: AVVIKELSE (Forvantat att --disable-quic skulle ta bort QUIC-forsoken; faktiskt att QUIC-forsoken kvarstar och timeouten slar in anda).

## YO — systempaverkan i testerna (rg)

`rg -n` i `tests/` + `scripts/` efter `networksetup|scutil| route |ifconfig|pfctl|launchctl|/etc/hosts|setdefaulttimeout|HTTP_PROXY|HTTPS_PROXY|NO_PROXY|os.environ[.*PROXY|--proxy-server|socket.socket(.*SOCK_DGRAM|killall|pkill`:

```
tests/test_ko_vakt.py:6:launchctl byts mot en logg-funktion i modulens namnrum.
tests/test_ko_vakt.py:107:        mod._launchctl_hook = f
tests/test_ko_vakt.py:125:        mod._launchctl_hook = f
tests/test_ko_vakt.py:149:        mod._launchctl_hook = f
tests/test_ko_vakt.py:174:        mod._launchctl_hook = f
tests/test_ko_vakt.py:195:    mod._launchctl_hook = f
tests/test_ko_vakt.py:206:    mod._launchctl_hook = lambda cmd: None
tests/test_ko_vakt.py:229:        mod._launchctl_hook = f
tests/test_chrome_preflight_279.py:43:def test_preflight_omforsok_och_pkill():
tests/test_chrome_preflight_279.py:45:    assert 'pkill' in src
tests/test_frontend_kontrakt.py:2:"""Contract test: every Form/File field in FastAPI eldstad route must appear in JS."""
tests/test_frontend_kontrakt.py:97:    """Every Form/File param on eldstad route must appear as fd.append('name') in JS."""
tests/test_fasad_forhandsvisning.py:2:'''AP5: fasad-forhandsvisning route (session 150).
scripts/chrome_natprov_varianter.py:19:                            args=['--proxy-server=direct://',
scripts/natdiagnos.py:117:    rader.append('launchctl=' + _shell(
scripts/natdiagnos.py:118:        "launchctl print gui/$(id -u) 2>/dev/null | head -5"
scripts/chrome_preflight.py:32:        subprocess.run(['pkill', '-f', 'Google Chrome for Testing'],
scripts/ko/vakt.py:125:    func = globals().get('_launchctl_hook')
scripts/ko/vakt.py:127:        func(['launchctl', 'kickstart', '-k', mal])
scripts/ko/vakt.py:130:        subprocess.run(['launchctl', 'kickstart', '-k', mal],
```

Analys per traff (kan paverka andra processer an testets/skriptets egen?):

- `tests/test_ko_vakt.py` 8 traffar — `_launchctl_hook` ersatter funktionen i modulens namnrum; ingen systempaverkan.
- `tests/test_chrome_preflight_279.py:45` — bara textsokning (`assert 'pkill' in src`); ingen systempaverkan.
- `tests/test_frontend_kontrakt.py`+`tests/test_fasad_forhandsvisning.py` — `route`-strang i FastAPI-sammanhang; ingen systemkommando-koppling.
- `scripts/chrome_natprov_varianter.py:19` — `--proxy-server=direct://` i Chrome-args; scope = egen Chromium, ror inte systemet.
- `scripts/natdiagnos.py:117-118` — `launchctl print gui/$(id -u) | head -5`; bara las, ingen effekt.
- `scripts/chrome_preflight.py:32` — `pkill -f 'Google Chrome for Testing'`; Playwrights egen Chromium (ej systemets Chrome).
- `scripts/ko/vakt.py:125-130` — `launchctl kickstart -k mal`; bara pa ko-launchagent, scope = egen tjanst.

Ingen traff kan paverka andra processer an testets/skriptets egen kontext.

Varken (2) eller (3) i YN fungerade, sa `scripts/pw_prod.py:starta_chrome` och `scripts/chrome_preflight.py` ror jag inte, och ingen ny test skrivs enligt specens villkorsklausul. `python3 -m scripts.chrome_preflight` kordes inte (ingen kodandring att verifiera; dessutom ger den samma timeout som variant 1).

Status: OK (sokning gjord; inget behovde andras).

## YP — avslut (granska)

Slutsats: `--disable-quic` loser inte Chrome-hanget pa den har Macen i detta tillstand. Flaggan tar inte bort HTTPS-RR-metadatan ur DNS, och timeouten slar in i det ovre lagret innan QUIC-fallback hinner slutforas. `--disable-ipv6` och `--host-resolver-rules` hjalper inte heller. Ingen systempaverkan upptacktes i tests/ eller scripts/ (allt scope ar testets/skriptets eget).

Nasta steg (efter Max omstart, nar felet ar borta sa matningen har en nollinje): halvera sviten for att hitta vilken testfil som utloser Chrome-hanget — provar forst halv 1, sedan halv 2, sedan vidare i den halvan som utloser felet.

Pytest testfiler:

```
.....                                                                    [100%]
5 passed in 0.10s
```

(`test_docs_storlek`, kord efter STATUS.md-krympningen.)

Fallna kommandon under sessionen (ur `output/granskning/309.md`):

- `2026-10-28T13:48:05Z` exit=1 `python3 -m pytest tests/test_docs_storlek.py -q` — forsta forsoket foll pa att STATUS.md var 20651 byte; krympte sektionen; andra forsoket passerade.

Commit `ac81f17 feat(session309): prov med --disable-quic + sok systempaverkan`:

```
ac81f17b58fb9c561c3430eab5d1ede7b38a7fe3
ac81f17b58fb9c561c3430eab5d1ede7b38a7fe3
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   27ef9f7..ac81f17  main -> main
```

Spegling:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server:

```
stoppad
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/309.md
```

Status: OK (allt klart).

## Forslag

- Rotorsak till Chrome-hanget ligger uppenbart djupare an Chrome-flaggor; samre a dyka ner i macOS Network Framework / mDNSResponder efter Max omstart och gora halveringssokning av sviten med `pytest --collect-only --co` + `-k` for att identifiera felet.
- Overvag att installera Playwrights webkit (`playwright install webkit`) som fallback-browser for e2e-prod — da kan `scripts/pw_prod.py` ha en `webkit`-variant som sista utvag nar Chrome ar oanvandbar efter sviten.
- Netlog visar `QUIC_CONNECTION_CANCELLED` fastan `--disable-quic` ar satt — vart att kolla om Chrome gor ett `h3_ok` -check mot HTTPS-RR innan flaggan tilltampas. Kan bli en separat Chrome-bugg-rapport om det bekraftas.

## HEAD lokalt / origin / VPS

HEAD lokalt: `ac81f17b58fb9c561c3430eab5d1ede7b38a7fe3`
origin/main: `ac81f17b58fb9c561c3430eab5d1ede7b38a7fe3`
VPS: ej kontrollerad.
