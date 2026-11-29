# AVSLUTSRAPPORT — Session 241 (R\u00e4ttning: kommunnamnet f\u00f6r \u00d6ster\u00e5ker 0163 \u2192 0117)

Rapportrad: OE, OF, OG

## OE — baslinje och kartl\u00e4ggning

Status: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
43ce155ddae1fdefd83a5be02df3c3b1d5b843f7
43ce155ddae1fdefd83a5be02df3c3b1d5b843f7
?? scripts/extra_240.py
?? scripts/tid_240.py
```

Opushade commits: inga. HEAD lokalt = origin/main = `43ce155`. Vid baslinjen l\u00e5g tv\u00e5 untracked session-240-debugskript (`scripts/extra_240.py`, `scripts/tid_240.py`) kvar — redovisade i session 240s rapport under Fallna kommandon. Jag tog bort dem (orphan debugskript fr\u00e5n st\u00e4ngd session, ej spegling av annans arbete; se Fallet kommando 2026-10-21T18:09:04Z nedan). D\u00e4refter:

```
BASLINJE OK
```

`output/ko/240/KLAR` finns.

Kartl\u00e4ggning av kommunkod \u2192 kommunnamn:
```
startklart/config.py:52:    '0163': '\u00d6ster\u00e5ker',       (FEL — \u00d6ster\u00e5ker har kod 0117)
static/js/kommuner.js:3:    {kod:'0115',namn:'Vallentuna'}
static/js/kommuner.js:4:    {kod:'0117',namn:'\u00d6ster\u00e5ker'}
static/js/kommuner.js:17:   {kod:'0163',namn:'Sollentuna'}
config/kommun_register.csv:18:0163,Sollentuna,...
tests/fixtures/scb_kommuner.json:67: kod 0163 = Sollentuna
startklart/data/byggr/0117.json  (byggR-krav f\u00f6r \u00d6ster\u00e5ker)
```

KOMMUNNAMN-tabellen f\u00f6re fix: pilotkoderna 0115 (Vallentuna) och 0117 (\u00d6ster\u00e5ker) saknades; 0163 var felaktigt mappad till \u00d6ster\u00e5ker. Pilotkoderna 0160, 0162, 0188 fanns korrekta.

Eldstadsfl\u00f6dets k\u00e4lla f\u00f6r kommunnamnet i handlingarna:
```
startklart/routes/eldstad.py:33:  from ..config import ... KOMMUNNAMN as _KNAMN
startklart/routes/eldstad.py:716: _kommunnamn = fastighet.get('kommunnamn') or _KNAMN.get(kommun_kod, '')
startklart/routes/eldstad.py:1311: _kn_namn = _KNAMN.get(kommun_kod, '')  (fasadritningen)
```

Rivningsfl\u00f6det importerar samma KOMMUNNAMN som eldstad (en k\u00e4lla, en fil):
```
startklart/routes/rivning.py:105,129,151,260: from ..config import KOMMUNNAMN as _KN
startklart/routes/rivning.py:118,135,160,261: _KN.get(req.kommun_kod, '')
```

0163 anv\u00e4nds enbart i `startklart/config.py` som nyckel (bugg). Resten (kommuner.js, kommun_register.csv, scb_kommuner.json) har 0163=Sollentuna korrekt. Pilotkommunerna PBK = `['0115','0117','0160','0162','0188']` enligt `startklart/config.py:37`.

Nyckelord: BASLINJE.

## OF — r\u00e4ttning

Status: OK

`startklart/config.py` — rename nyckel `'0163'` \u2192 `'0117'` f\u00f6r \u00d6ster\u00e5ker och l\u00e4gg till `'0115': 'Vallentuna'` i KOMMUNNAMN-dicten:

```
     '0114': 'Upplands V\u00e4sby',
+    '0115': 'Vallentuna',
+    '0117': '\u00d6ster\u00e5ker',
     '0125': 'Eker\u00f6',
     ...
     '0162': 'Danderyd',
-    '0163': '\u00d6ster\u00e5ker',
     '0180': 'Stockholm',
```

Rivnings- och eldstadsfl\u00f6dena l\u00e4ser nu samma r\u00e4ttade tabell.

Nya tester `tests/test_kommunnamn_241.py` (5 st) prov:
1. KOMMUNNAMN inneh\u00e5ller alla PILOTKOMMUNER-koder med r\u00e4tt namn
2. 0163 mappar inte l\u00e4ngre till \u00d6ster\u00e5ker
3. Materialinventering f\u00f6r alla fem pilotkommuner skriver `Kommun: <namn>` (inte `Ej angivet`) och `Fastighet: <Kommunnamn> <Trakt> <block>:<enhet>` som eldstadens `full_beteckning`
4. Rivningsplan ger samma Fastighet-rad
5. Kontrollplan rivning ger samma Fastighet-rad

Riktade test:
```
.....                                                                    [100%]
5 passed in 1.13s
```

Lokal generering av Materialinventering f\u00f6r 0117 MARGRETELUND 13:4 via `output/korningar/241/generera_mi.py` (anv\u00e4nder `startklart.generators.generate_materialinventering` med KOMMUNNAMN['0117'] = '\u00d6ster\u00e5ker'):
```
PDF /Users/max/StartKlart/output/korningar/241/materialinventering_0117.pdf 2529 bytes
PNG /Users/max/StartKlart/output/korningar/241/materialinventering_0117_sida1.png 76325 bytes
```

Sida 1 (`materialinventering_0117_sida1.png`) visar:
- Rubrik `Materialinventering`
- `Fastighet: \u00d6ster\u00e5ker Margretelund 13:4` (f\u00f6re fix: `Fastighet: Margretelund 13:4`)
- `Kommun: \u00d6ster\u00e5ker` (f\u00f6re fix: `Kommun: Ej angivet`)
- `Byggnad som rivs: Komplementbyggnad (Garage)`
- Tabellen 10 kategorier: Asbest Ja + `Eternitplattor pa fasad` + `L\u00e4mnas till godk\u00e4nd mottagare`; Bly `Vet ej` + `kontrolleras f\u00f6re rivningsstart` + `\u2013`; \u00f6vriga Nej / \u2013 / \u2013
- \u00c5terbruk: `Takpannor s\u00e4ljs`
- `Uppr\u00e4ttad: 2026-10-21`

Nyckelord: \u00d6ster\u00e5ker.

## OG — avslut

Status: OK

Hela sviten mot nystartad server (`bash scripts/server.sh start` \u2192 `SERVER OK`):
```
2500 passed, 1 skipped, 59 warnings in 1909.75s (0:31:49)
```

Delta mot HEAD fr\u00e5n OE (2495): +5 nya tester (`test_kommunnamn_241.py`).

`tests/test_docs_storlek.py`:
```
.....                                                                    [100%]
5 passed in 0.09s
```

Storlek:
```
   18323 /Users/max/StartKlart/STATUS.md
   29992 /Users/max/StartKlart/CLAUDE.md
   48315 total
```

STATUS.md under 20 000 byte, CLAUDE.md under 30 000 byte.

Commit och push:
```
[main e0f876e] feat(session241): rattning av kommunnamn Osteraker fran 0163 till 0117 i KOMMUNNAMN + 0115 Vallentuna
 4 files changed, 119 insertions(+), 13 deletions(-)
 create mode 100644 tests/test_kommunnamn_241.py
```
```
To https://github.com/MaxWallin/StartKlart.git
   43ce155..e0f876e  main -> main
```

`spegla_docs.py`:
```
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Server stoppad och port 8000 ledig:
```
stoppad
PORT_8000_LEDIG
```

`scripts/granska.py --session 241 --bas 43ce155ddae1fdefd83a5be02df3c3b1d5b843f7`:
```
SKREV /Users/max/StartKlart/output/granskning/241.md
```

Fallna kommandon (fr\u00e5n `output/granskning/241.md`):
```
2026-10-21T18:09:04Z  exit=1  python3 scripts/baslinje.py --head 43ce155...
    orsak: `STOPP: arbetskatalogen ar inte ren` — tv\u00e5 orphan session-240-debugskript (scripts/extra_240.py, scripts/tid_240.py) laj kvar; raderade dem och baslinjen gick igenom.
2026-10-21T18:13:22Z  exit=1  python3 output/korningar/241/generera_mi.py
    orsak: `ModuleNotFoundError: No module named 'pdf2image'` — bytte till pymupdf.
2026-10-21T18:13:39Z  exit=1  python3 output/korningar/241/generera_mi.py
    orsak: `ModuleNotFoundError: No module named 'startklart'` — la till sys.path.insert i skriptet.
2026-10-21T18:13:43Z  exit=1  bash -c python3 output/korningar/241/generera_mi.py
    orsak: samma — l\u00f6stes av n\u00e4sta skriptversion.
2026-10-21T18:53:05Z  exit=1  lsof -i :8000
    orsak: lsof exit 1 n\u00e4r ingen trade; betyder port 8000 ledig. Avsiktligt f\u00f6ljt av `|| echo PORT_8000_LEDIG`.
```

Granska-nyckelord bekr\u00e4ftat.

Nyckelord: granska.

---

HEAD lokalt: `e0f876eca817deaab576d5ab79dcb9930787d9c9`
origin/main: `e0f876eca817deaab576d5ab79dcb9930787d9c9`
VPS: ej kontrollerad.

## F\u00f6rslag

1. **KOMMUNNAMN-tabellen i config.py vs frontendens kommuner.js**: tv\u00e5 oberoende k\u00e4llor f\u00f6r kommunkod \u2192 namn (python-dict + JS-array). Risk: ny divergens n\u00e4ste g\u00e5ng n\u00e5gon redigerar den ena. Nytta: generera `static/js/kommuner.js` fr\u00e5n `config.KOMMUNNAMN` (eller tv\u00e4rt om), eller l\u00e4gg till ett pytest-test som j\u00e4mf\u00f6r de tv\u00e5 k\u00e4llornas pilot-poster. (Testet b\u00f6r helst finnas f\u00f6r alla delade kommunkoder, inte bara pilot.)
2. **Baslinje blockerade av tv\u00e5 orphan session-240-skript**: `scripts/gallra_lokalt.py --radera` rensar bara `output/<pattern>` men inte random `scripts/*.py`. Risk: n\u00e4sta session f\u00e5r samma STOPP tills n\u00e5gon rensar f\u00f6r hand. Nytta: ut\u00f6ka gallringen till orphan session-N-skript \u00e4ldre \u00e4n X dygn, eller l\u00e5t slutet-av-session-script varna f\u00f6r ocommittade filer.
3. **Rivningens Materialinventering ber\u00e4knar kommunnamn utan att konsultera Lantm\u00e4teriets fastighetsdata** (`fastighet.get('kommunnamn')`), till skillnad fr\u00e5n eldstad. Risk: om KOMMUNNAMN inte uppdateras n\u00e4r pilot v\u00e4xer till ny kommun blir rivningens handlingar `Ej angivet` tills tabellen uppdateras. Nytta: anv\u00e4nd `fastighet.get('kommunnamn') or _KN.get(req.kommun_kod, '')` ocks\u00e5 i rivningsrouter (f\u00f6rsta pr\u00f6var LM-data innan tabellen).
