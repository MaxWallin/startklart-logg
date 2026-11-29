# Chrome/Playwright: nat pa Mac

Kort referens for att starta Chrome via Playwright utan att trampa i proxyfalla
pa macOS. Allt gick fel i session 261 (preflight timeout mot example.com och
startklart.ai), men vid matning i session 262 fungerade varje provad variant.

## Baslinje (session 262)

- `scutil --proxy`: inga HTTP/HTTPS/PAC-proxyer, bara standardundantag
  (`*.local`, `169.254/16`).
- `networksetup -getwebproxy Wi-Fi`: Enabled: No.
- `networksetup -getsecurewebproxy Wi-Fi`: Enabled: No.
- `networksetup -getautoproxyurl Wi-Fi`: URL: (null), Enabled: No.
- `env | grep -i proxy`: inga proxy-variabler.
- `curl https://example.com/`: 200.

## Provade varianter

Alla sex varianter provades tva ganger med 2 min mellanrum. Resultatet star i
`output/korningar/262/natprov.txt`.

| Variant | Beskrivning                                               | Resultat |
|---------|-----------------------------------------------------------|----------|
| a       | `channel='chrome'`, `args=['--no-proxy-server']`          | 200/200  |
| b       | `channel='chrome'`, inga args                             | 200/200  |
| c       | `channel='chrome'`, `--proxy-server=direct://` + bypass=* | 200/200  |
| d       | `launch_persistent_context` ny profil + `--no-proxy-server` | 200/200 |
| e       | Playwrights egen Chromium                                 | saknas   |
| f       | Som a men `headless=False`                                | 200/200  |

Playwrights egen Chromium saknas pa Macen (`playwright install chromium`
stods inte pa mac13 Ventura), vilket forklarar variant e.

## Trolig orsak

Orsaken ar inte faststalld. Preflight-scriptet i session 261 var identiskt med
det i session 259 (samma args, samma channel), men svarade med
`Page.goto: Timeout 30000ms exceeded` mot bade example.com och startklart.ai.
Nar samma Chrome via samma Playwright-startmetod kordes om i session 262
svarade example.com och google.com med status 200 pa under 1 sekund per sida.
Samtidigt var systemets proxyinstallningar tomma och `curl` fungerade i bada
sessionerna. Det tyder pa en tillfallig storning i Chrome-processens
natverksstack (DNS, QUIC eller en halvdod proxyupplosning) snarare an en
systeminstallning. Ingen av varianterna visade en reproducerbar skillnad
mellan korningarna.

## Rekommenderad start for Playwright mot produktion

Fortsatt enligt dagens kod i `scripts/e2e_prod.py`:
`pw.chromium.launch(headless=True, channel='chrome')`. Variant b fungerar och
holder sig narmast standardbeteendet. Om preflight pa nytt timeoutar: kor
`scripts/chrome_natprov.py` och jamfor med en ny curl-matning innan slutsats
dras. Ta aldrig bort TLS-verifiering eller satt systemets proxy till `direct://`
som felsokning.

## Session 279: preflight i tre steg + gemensam helper

Session 279:s matning kunde inte reproducera 261/269/275/278:s timeouts: alla
sex varianter svarade 200. Orsaken ar fortfarande inte faststalld.

Nytt verktyg: `scripts/chrome_preflight.py` provar varianterna i
`scripts/pw_prod.py:VARIANTER` i ordning (ingen TLS avstangd):

1. `ny_profil` - `launch_persistent_context` i tmp-katalog med `--no-proxy-server`.
2. `no_proxy` - `launch(channel='chrome', args=['--no-proxy-server'])`.
3. `default` - `launch(channel='chrome')` utan args.

Faller alla tre stangs kvarvarande Playwright-webblasare (`pkill -f
'Google Chrome for Testing'`), 10 s paus, nytt omforsok. Avslutar 0 pa
status 200, annars 1 med alla fel.

Deployspecar som behover Playwright kor forst `bash scripts/k.sh python3 -m
scripts.chrome_preflight` och gar vidare bara nar exit 0. e2e-omslagen bor
anvanda `scripts.pw_prod.starta_chrome(pw, variant)` sa variantvalet gors pa
ett stalle.

## Session 280: aterhamtning efter sviten

Matning av hur lange Chrome via Playwright saknar internet efter hela
pytest-sviten. Suitslut 18:48:03Z, aterhamtning 19:19:04Z: **ca 31 min**.
Preflight var 5:e minut gav fel 1-3 (3-22 min efter sviten), ok forst vid
forsok 4 (31 min efter). Variant som brot aterhamtningen: `ny_profil`,
status 200 ms=1663.

Ogonblicksbilder (ps + netstat -an -p tcp):

| Tid    | Chrome-proc | ESTABL | TIME_WAIT | CLOSE_WAIT | Preflight |
|--------|-------------|--------|-----------|------------|-----------|
| FORE   | 1 (claude)  |      8 |         2 |          0 | OK (sent) |
| EFTER  | 1 (claude)  |     10 |         0 |          1 | FEL       |
| +12min | 1 (claude)  |      9 |         0 |          1 | FEL       |
| +22min | 1 (claude)  |      9 |         0 |          2 | FEL       |
| +31min | 1 (claude)  |     10 |         6 |          0 | OK        |

Inget tydligt overskott syns under felet: inga kvarvarande Playwright-
Chrome-processer, inga tusentals TIME_WAIT. Enda chrome-processen i hela
matningen ar `/Applications/Claude.app/.../chrome_crashpad_handler` (pid
1061, Max egen Claude.app, inte Playwright). `curl https://example.com/`
svarar `200` pa <0,1 s under hela matfonstret, inklusive medan preflight
timar ut. TLS, systemproxy och env ar oforandrade. Ingen atgard provad
eftersom specen kraver "tydligt overskott" och inget sadant finns.

Rekommendation for deployspecar: kor preflight innan sviten, inte efter.
Om pa en session kors sviten forst och sedan Playwright-steg: vanta minst
**35 min** efter sviteslut innan preflight (saker marginal mot 31 min).
Alternativt kor Playwright-stegen (e2e/extra kontroller) **fore** sviten,
som 278 bevisade behovs ocksa for pre-svit-fallet.
