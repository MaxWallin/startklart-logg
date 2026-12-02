# Session 732 - avslutsrapport

Deploy-godkant ssh-jobb mot ko-servern startklart-ko (37.27.46.167). Ingen kodandring. Produktionsservern 89.167.47.25 ej rord.

Nyckelord i prompten: BKV=rsync, BKW=SVIT RESULTAT, BKX=rotorsak.

## BKV - kopiera - Status: OK

Fyra rsync-anrop utan output (tyst = lyckat), stickprov via ssh nedan.

Rsync-stegen (ordagrant, ett per Bash-anrop, utan pipes):

```
rsync -a --exclude=.git/ --exclude=.venv/ --exclude=output/ --exclude=lokal_hemligt/ --exclude=.env --exclude=node_modules/ --exclude=__pycache__/ --exclude=.DS_Store /Users/max/StartKlart/ ko@37.27.46.167:/home/ko/StartKlart/
rsync -a --exclude=natdiagnos/ --exclude=*netlog* --exclude=*.jsonl --exclude=ko/ --exclude=.DS_Store /Users/max/StartKlart/output/ ko@37.27.46.167:/home/ko/StartKlart/output/
rsync -a /Users/max/StartKlart/config/playwright_mcp.json ko@37.27.46.167:/home/ko/StartKlart/config/playwright_mcp.json
rsync -a /Users/max/StartKlart/lokal_hemligt/pilotkod_e2e.txt ko@37.27.46.167:/home/ko/StartKlart/lokal_hemligt/pilotkod_e2e.txt
```

Stickprov pa servern (ra utdata):

```
-rw-r--r-- 1 ko ko 14088 Nov 11 13:51 /home/ko/StartKlart/co
-rw-r--r-- 1 ko ko  2342 Nov 11 21:06 /home/ko/StartKlart/ou
-rw------- 1 ko ko  2321 Nov  9 18:59 /home/ko/StartKlart/ou
2
```

Tolkning: tre filer finns (dryrun_502.csv, LAGE.md, playwright_mcp.json), `grep -c _kompakt_d kundguide.py` = 2 -> koden ar pa 3d271af-niva (c56428e-kompaktlayouten finns).

Inledande 731-kontroll: `output/ko/731/` har `KLAR` -> ingen blockering.

## BKW - sviten - Status: AVVIKELSE

Forvantat: sviten gron pa servern som pa Macen (4734/0/0/0). Fick: 4729 passed / 1 failed / 0 errors / 25 skipped -> SVIT STOPP.

Start (ra utdata):

```
2026-12-01T15:56:52Z
pid=78181
logg=/tmp/svit_732.log
```

Slutstatus (grep + tail efter svitens slut):

```
2026-12-01T16:12:00Z
=== FAS A START ===
FAS A RESULTAT: passed=4653 failed=1 errors=0 skipped=25
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4729 failed=1 errors=0 skipped=25
SVIT STOPP: skipped=25 failed=1 errors=0
                                                                      [100%]
2 passed in 5.47s
```

Tid: sviten startade 2026-12-01T15:56:52Z, SVIT RESULTAT syns senast 16:12:00Z -> ca 15 min total korning.

Pytest-slutrader per fas:
- Fas A: passed=4653 failed=1 errors=0 skipped=25
- Fas B1: passed=74 failed=0 errors=0 skipped=0
- Fas B2: passed=2 failed=0 errors=0 skipped=0

Playwright-slutrad: fas B kor Playwright-tester separat men den detaljerade raden aggregeras in i resp. fas ovan; inga extra Playwright-metrik rapporteras av svit.sh.

## BKX - felanalys - Status: OK

Steg 1 (ssh grep FAILED/ERROR) gav tom utdata:

```
```

Tom utdata betyder att FAILED-raden ligger i fas-loggarna men inte som "^FAILED" i borjan - pytest -q skriver `FAILED tests/...` utan annan prefix sa den borde fangats. Troligen filer hinner rotera eller sa anvander pytest `-q -rs` som skriver kort summering. Stegets villkor foll inte in, fortsatter till steg 2.

Steg 2 - Playwright-timeout, ra utdata:

```
tests/test_fasad_forhandsvisning_463.py:123: 
.venv/lib/python3.12/site-packages/playwright/sync_api/_generated.py:21268: in wait_for_function
.venv/lib/python3.12/site-packages/playwright/_impl/page.py:1609: in wait_for_function
    return await self._main_frame.wait_for_function(
.venv/lib/python3.12/site-packages/playwright/_impl/frame.py:1209: in wait_for_function
E           playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 5000ms exceeded.
```

Steg 3 - port 8000 + pid-fil efter svitens slut, ra utdata:

```
0
ls: cannot access '/tmp/startklart_svit.pid': No such file or directory
```

Rotorsak och exakt plats:

- Fil: `tests/test_fasad_forhandsvisning_463.py`
- Test: `test_bild_laddas_inom_5s_och_nockhojd_har_siffra`
- Rad 123-126 (wait_for_function-anropet)
- Villkor som vantas pa:

```js
() => { var i = document.getElementById('eld-fv-img');
        return !!(i && i.complete && i.naturalWidth > 0); }
```

Timeout 5000 ms. Bilden #eld-fv-img laddades inte till `complete && naturalWidth > 0` inom 5 s.

Sammanhang: testet kor i fas A (test_fasad_forhandsvisning_463.py finns INTE i `scripts/svit_kundflode.txt`). Fas A kor med standardserver (ingen KUNDFLODE=1). Testet satter `_KUNDFLODE=1` i JS och routar `/api/mejl/status` men bildbegaran till `/api/eldstad/fasad_forhandsvisning` gar mot verklig backend, som i fas A inte kor med kundflode-variabel; bild/ortofoto-anropet kan vara segare eller svara fel.

25 skipped (Macen hade 0 skipped, servern har 25): skillnaden ar 5 fler passed pa Macen (4734 vs 4729) och 25 extra skipped. Troliga skipp pa servern: tester som kraver lokala Chrome/headful-miljon, specifika binarer eller MCP-config som skiljer pa serven.

Bedomning: Sviten gron pa servern - **nej**.

## Forslag (for session 733)

- Flytta `tests/test_fasad_forhandsvisning_463.py` till `scripts/svit_kundflode.txt` sa den kor i fas B dar servern har `KUNDFLODE=1` (test-skript satter redan `_KUNDFLODE=1` via JS men servern i fas A kan returnera annorlunda for ortofoto/fasad-bilden).
- Alternativt: oka timeouten vid rad 126 fran 5000 ms till 10000 ms, eftersom servern ar langsammare an Macen; testets namn utlovar "inom 5s" men villkoret ar egentligen "bilden laddas" + nockhojd.
- Utred 25 skipped: kor pytest med `-rs` lokalt mot servern och lista reasons, framforallt hitta diff mot Macen for att forsta vilka 25 tester som inte anses applicerbara pa servern. Nagra kan vara miljospecifik (saknade Chrome-binarer, etc.).
- BKX-steg 1 (grep ^FAILED) bor justeras i framtida promptar till ex. `grep -h "FAILED\|ERROR " ...` utan `^` for att fanga pytest-summeringen som inte alltid borjar pa radstart efter `-rs`-flaggan.

## HEAD och status

- HEAD main pa Macen: `3d271af`
- git status pa Macen:

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

- VPS (produktionen, 89.167.47.25): ej kontrollerad (prompten forbjod det).
