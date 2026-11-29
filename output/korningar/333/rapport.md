# AVSLUTSRAPPORT Session 333 — Stavning yttervägg i steg 3

## BO — rättning

Nyckelord: BASLINJE.

Spec-storlek:
```
    2644 /Users/max/StartKlart/output/spec/333_stavning_yttervagg_ui.md
```

Git-läge och baslinje:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
6d5a52949c9240863e8bc8481d1f45de01dea5e7
6d5a52949c9240863e8bc8481d1f45de01dea5e7
```

```
BASLINJE anvander HEAD 6d5a52949c9240863e8bc8481d1f45de01dea5e7
BASLINJE OK
```

Krav output/ko/332/KLAR:
```
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

Två edits i `static/js/eldstad.js`:
- rad 759: `': yttervagg '` -> `': ytterv\u00e4gg '`
- rad 798: `'Den yttervagg som ligger n\u00e4rmast eldstaden'` -> `'Den ytterv\u00e4gg som ligger n\u00e4rmast eldstaden'`

Bredare sökning efter kundtexter med ASCII `vagg|atstand|langs|hoger|vanster|omrade` i `static/js/eldstad.js`, `static/js/ui.js`, `static/index.html` — övriga träffar är variabel-/datanamn (t.ex. `vagghojd`, `vanster`, `hoger`, `omrade`-nycklar) eller redan korrekta unicode-escapes (`V\u00e4nster`, `H\u00f6ger`, `omr\u00e5de`, `V\u00e4ggh\u00f6jd`). Inga fler kundtexter att rätta.

Efter rättning, inga kvarvarande `yttervagg`-strängar:
```

```

Nytt test `tests/test_stavning_steg3_333.py` (2 Playwright + 1 statisk):
- `test_kort_for_kand_vagg_stavas_med_a` — eldstad placerad invid vägg (0,55, 7,0 m, rg=180) i 10×14 m, kortets textContent innehåller `ytterv\u00e4gg` och inte `yttervagg`.
- `test_materialfraga_undertext_stavas_med_a` — undertext "Den ytterv\u00e4gg som ligger" visas, inte "Den yttervagg".
- `test_eldstad_js_har_inga_yttervagg_strangar` — statisk kontroll att `': yttervagg '` och `'Den yttervagg'` saknas i `static/js/eldstad.js`.

Berörda tester mot lokal server:
```
............................................                             [100%]
44 passed in 376.51s (0:06:16)
```

0 failed, 0 skipped. Mål uppfyllt.

Status: OK

## BP — avslut

Nyckelord: granska.

STATUS.md uppdaterad: session 333 överst, "Senast uppdaterad: 2026-10-30 (session 333)", session 330 flyttad till `docs/status_arkiv.md` (överst).

Dok-storlekstest:
```
   16921 /Users/max/StartKlart/STATUS.md
   29994 /Users/max/StartKlart/CLAUDE.md
   46915 total
```

```
.....                                                                    [100%]
5 passed in 0.10s
```

Commit och push på main:
```
[main bc7665d] fix(session333): stavning yttervagg i steg 3
 4 files changed, 124 insertions(+), 13 deletions(-)
 create mode 100644 tests/test_stavning_steg3_333.py
To https://github.com/MaxWallin/StartKlart.git
   6d5a529..bc7665d  main -> main
```

spegla_docs:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri:
```
stoppad
exit=1
```

granska för session 333:
```
SKREV /Users/max/StartKlart/output/granskning/333.md
```

Fallna kommandon (ur `output/granskning/333.md` ## FALLNA KOMMANDON):
- 2026-10-30T14:51:40Z `lsof -i :8000` exit=1 — port är fri, lsof returnerar 1 vid 0 träffar (förväntat, inte ett verkligt fel).
- 2026-10-30T14:51:45Z `lsof -nP -iTCP:8000 -sTCP:LISTEN` exit=1 — samma orsak, port fri.

VPS: ej kontrollerad.

Status: OK

## Förslag

- Lägg till en pytest-kontroll som grep-ar `static/js/*.js` och `static/index.html` efter ett smalt mönster `(?<![\w\u00c0-\u017f])(yttervagg|yttervagg(en|ar|arna))(?![\w\u00c0-\u017f])` i stränglitteraler och faller om träff finns utanför variabel-/datanamn (nytta: fångar ASCII-stavfel vid granskning utan Playwright-start; risk: regex kan behöva finjusteras för att inte träffa `data-attributnamn`).
- `scripts/server.sh status` ger `stoppad`/`igang`; byt sista port-kontrollen i avslutet från `lsof -i :8000` (som ger exit 1 när porten är fri och räknas som "fallet kommando" i granska) till `bash scripts/server.sh status` som alltid exit 0 (nytta: färre falska "fallna" rader i granskningen; risk: minimal).
- `_ELD_SYNLIGA_KUNDTEXTER`-array i JS för att samla kundtexter som har både visningsform (med `\u00e4`) och ascii-form för tester, så framtida säkert kan grep-as (nytta: standardiserad sökyta; risk: dubbellagring kräver synk).

## HEAD

HEAD lokalt: bc7665d7e40df7df6342f6b4fc0b38dce77ef378
origin/main: bc7665d7e40df7df6342f6b4fc0b38dce77ef378
VPS: ej kontrollerad
