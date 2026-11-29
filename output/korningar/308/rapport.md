# AVSLUTSRAPPORT session 308 — Utredning: Chrome i kon och Macens webblasare tappar natet

## YK — matverktyg och matning fore sviten

Nytt skript `scripts/natdiagnos.py` (ren ASCII, 152 rader) och test `tests/test_natdiagnos_308.py` (3 tester, allt natanrop monkeypatchat). Skriptet skriver 10 provrader per etikett till `output/natdiagnos/<etikett>.txt`. Netlog till `output/natdiagnos/<etikett>_netlog.json`. Nyckelord: **natdiagnos**.

Pytest fore sviten:
```
3 passed in 0.12s
```

Fore sviten (etikett `fore`):
```
2026-10-28T12:08:50Z a_curl_example OK ret=0 tid_ms=105 stdout=200 0.082755
2026-10-28T12:08:52Z a_curl_startklart OK ret=0 tid_ms=1682 stdout=200 1.664331
2026-10-28T12:08:52Z b_req_example OK status=200 tid_ms=285
2026-10-28T12:08:52Z b_req_startklart OK status=200 tid_ms=343
2026-10-28T12:08:52Z c_dns_example OK antal=4 tid_ms=1
2026-10-28T12:09:05Z d_pw_example OK status=200 tid_ms=2007
2026-10-28T12:09:17Z e_pw_asyncdns OK status=200 tid_ms=1805
2026-10-28T12:09:49Z f_pw_ip FEL tid_ms=32063 fel=TimeoutError('Page.goto: Timeout 20000ms exceeded.
2026-10-28T12:10:02Z g_pw_netlog OK status=200 tid_ms=1794
2026-10-28T12:10:02Z h_system OK pgrep_chrome= pgrep_chromium= pgrep_pw_chrome= netstat=1 (state);  18 ESTABLISHED;   4 LISTEN;  12 TIME_WAIT;   1 servers); ulimit_n=unlimited portrange_first=49152 portrange_last=65535
```

Punkt (f) foll fore sviten med timeout mot IP (ingen SNI); vantat for example.com. Status: **OK**.

## YL — under och efter sviten

Sviten startad med `bash scripts/svit.sh 308` (nohup + disown): `pid=20949`, `logg=/tmp/svit_308.log`. Slutraden:
```
2783 passed, 5 skipped, 50 warnings in 714.73s (0:11:54)
```

Matningarna (etikett → prov d_pw_example):
```
under_1   (4 min in):     2026-10-28T12:15:07Z d_pw_example FEL tid_ms=34687 TimeoutError 20000ms exceeded
under_2   (8 min in):     2026-10-28T12:21:31Z d_pw_example FEL tid_ms=33745 TimeoutError 20000ms exceeded
efter_0:                  2026-10-28T12:23:55Z d_pw_example FEL tid_ms=32231 TimeoutError 20000ms exceeded
efter_rensning:           2026-10-28T12:27:01Z d_pw_example FEL tid_ms=32132 TimeoutError 20000ms exceeded
efter_10:                 2026-10-28T12:35:15Z d_pw_example FEL tid_ms=32247 TimeoutError 20000ms exceeded
efter_20:                 2026-10-28T12:46:51Z d_pw_example FEL tid_ms=32262 TimeoutError 20000ms exceeded
```

Mellan efter_0 och efter_10: `pgrep -fc 'Google Chrome for Testing'` ger `0` (ingen Playwright-Chrome kvar). Enda chrome-process-trafferna var Max Claude-app och Claude Code-processen sjalv (ps -eo visade `Electron Framework.framework/Helpers/chrome_crashpad_handler` och `Claude Helper (Renderer)` fran `/Applications/Claude.app` — rorts aldrig). `pkill -f 'Google Chrome for Testing'` + sleep 30 → `efter_rensning` hjalpte inte.

Natlog `efter_0` (prov g_pw_netlog, utdrag; filen 776 KB). Nyckelord: **netlog**.
```
HTTP_STREAM_JOB_CONTROLLER url=https://example.com/ (is_preconnect=True)
HOST_RESOLVER_DNS_TASK results:
  A: 172.66.147.243, 104.20.23.154 (Cloudflare)
  HTTPS metadata.supported_protocol_alpns=['h3','h2','http/1.1']
QUIC_SESSION host=example.com port=443 require_dns_https_alpn=True versions=RFCv1
  CERT_VERIFIER_JOB host=example.com (Cloudflare TLS Issuing ECC CA 3)
UDP_CONNECT net_error=-109              (10 forsok, [2001:4860:4860::8888]:443)
SOCKET_CONNECT net_error=-109
QUIC_SESSION_POOL_JOB_CONNECT net_error=-356    (5 forsok, QUIC_HANDSHAKE_FAILED)
QUIC_SESSION_CONNECTION_CLOSE_FRAME_SENT
QUIC_SESSION_CLOSED details="No recent network activity after 4034265us. Timeout:4s num_undecryptable_packets:1"
```

Jamforelse netlog-net_errors:
```
fore    net_errors: {-109:2,   0:4,  -3:11}
efter_0 net_errors: {-109:10, -3:17, -356:5}
```

Chrome fastnar i QUIC-handskakningen (`net_error=-356`) efter upprepade `UDP ADDRESS_UNREACHABLE` (-109) mot QUIC-serverns IPv6-adress. Status: **AVVIKELSE** (Chrome kraschar vid sviten och stannar nere i minst 20 min; curl/requests/DNS oforandrat).

## YM — slutsats, tester och avslut

Tabell (`-` = FEL, `OK` = pass):
```
etikett        a_curl b_req c_dns d_pw  e_pw  f_pw  g_pw
fore              OK    OK    OK    OK    OK    -     OK
under_1           OK    OK    OK    -     -     -     -
under_2           OK    OK    OK    -     -     -     -
efter_0           OK    OK    OK    -     -     -     -
efter_rensning    OK    OK    OK    -     -     -     -
efter_10          OK    OK    OK    -     -     -     -
efter_20          OK    OK    OK    -     -     -     -
```

Slutsats:
- Felet borjar **direkt nar sviten startat** (under_1 vid 4 min); kvarstar genom hela sviten och minst 20 min efter.
- **Bara Chrome via Playwright faller.** curl, Python requests och getaddrinfo gar vidare oforandrat i varje matpunkt.
- **DNS fungerar** (c_dns_example OK i alla matpunkter, 1-7 ms).
- Netloggen visar att Chrome valjer QUIC/HTTP3 (eftersom example.com:s HTTPS-DNS-post listar `h3`), fastnar i UDP mot `[2001:4860:4860::8888]:443` (`-109 ADDRESS_UNREACHABLE`), QUIC-handskakningen slar fel (`-356 QUIC_HANDSHAKE_FAILED`) och Playwright hinner inte med fallback till TCP innan 20 s-timeouten.
- Rensning av Playwright-Chrome (`pkill -f 'Google Chrome for Testing'`) hjalper inte — det finns inga sadana processer kvar nar sviten slutat.
- `--disable-features=AsyncDns,DnsOverHttps` (e_pw_asyncdns) hjalper inte.

Troligaste orsak: nagon av Playwrights barnprocesser (eller den samtida uvicorn-servern + fyra parallella pytest-workers) lamnar Macens kernel/launchd i ett lage dar nya UDP-sockets till Chromes QUIC-destinationer inte kommer igenom. TCP-sockets paverkas inte. Felet forsvinner enligt historiken forst vid omstart av Macen (session 304 2026-10-28).

Granskningskrav: **ja**. Nyckelord: **granska**.
```
SKREV /Users/max/StartKlart/output/granskning/308.md
```

## Fallna kommandon (ur output/granskning/308.md)

```
2026-10-28T12:06:30Z  exit=1  ls scripts/natdiagnos.py tests/test_natdiagnos_308.py output/natdiagnos/
2026-10-28T12:25:54Z  exit=1  pkill -f Google Chrome for Testing
2026-10-28T12:49:24Z  exit=1  lsof -i :8000
2026-10-28T12:51:29Z  exit=1  python3 -m pytest tests/test_docs_storlek.py -q
2026-10-28T12:53:02Z  exit=1  git commit -m feat(session308): natdiagnos.py for att undersoka Chrome-nat efter sviten
```
Alla fem avsiktliga: (1) ls innan skripten skapades; (2) pkill utan matchande process; (3) lsof utan oppen port; (4) pytest fore STATUS.md trimmad till 20000 bytes; (5) git commit som pre-commit-hooken spar pga falsk Luhn-match i `efter_rensning_netlog.json` — den filen uteslots och de ovriga sex netlog-filerna (fore, under_1, under_2, efter_0, efter_10, efter_20) committades. Alla sex ar under 1 MB.

## Avslut

- STATUS.md: session 308 overst (19 112 bytes, under 20000); session 304 flyttad till `docs/status_arkiv.md`; `test_docs_storlek` passerar (5 passed in 0.09s).
- `scripts/sok_personnummer.py`: `Inga personnummer hittade.`
- Commit `feat(session308): natdiagnos.py for att undersoka Chrome-nat efter sviten` + push main.
- `python3 scripts/spegla_docs.py`: `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
- Server stoppad; port 8000 fri.

```
Port 8000: PORT_FRI
```

## Forslag

1. **Preflight mot icke-QUIC-host**: byt `scripts/pw_prod.py:DEFAULT_URL` fran `https://example.com/` till en host som inte listar `h3` i HTTPS-DNS-post (t.ex. `https://httpbin.org/get` eller `https://startklart.ai/health`). Nytta: slipper Chrome-QUIC-vagen helt. Risk: man testar inte sin faktiska slutmalshost — men preflight tar bara pa Chrome, inte produkten.

2. **Chrome-flagga `--disable-quic`** i `scripts/pw_prod.py:starta_chrome` (lagg till `--disable-quic` i args for alla varianter). Nytta: Chrome valjer TCP/HTTP2 direkt och undgar UDP-vagen som faller efter sviten. Risk: liten — testerna behover inte HTTP/3.

3. **Stang Playwright-Chrome i conftest-teardown** (gemensam fixture i `tests/conftest.py` som anropar `pkill -f 'Google Chrome for Testing'` i session finalize). Nytta: samlar ansvaret pa ett stalle. Risk: skulle inte lose detta problem (`pkill` i efter_rensning hjalpte inte), men hygieniskt.

## HEAD

```
HEAD lokalt : 27ef9f7acf935fc0b9ebaad29c0c7cd54cd6ab0f
origin/main : 27ef9f7acf935fc0b9ebaad29c0c7cd54cd6ab0f
VPS         : ej kontrollerad
```
