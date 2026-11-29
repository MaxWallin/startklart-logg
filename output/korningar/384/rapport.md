# AVSLUTSRAPPORT — Session 384

## IE — kartlaggning

Status: OK.

**Baslinje + HEAD:**
```
$ git rev-parse HEAD
2ae5b905db8d00ef4b8b8b18cef948f7c4474646
$ git rev-parse origin/main
2ae5b905db8d00ef4b8b8b18cef948f7c4474646
$ python3 scripts/baslinje.py
BASLINJE anvander HEAD 2ae5b905db8d00ef4b8b8b18cef948f7c4474646
BASLINJE OK
$ ls output/ko/383/
KLAR  KOR  PAGAR  fortsatt.md  prompt.md
```

**Registret (SELECT, se `output/kartlaggning_384/select_rokror.py`):**
```
=== per tillverkare: antal verifierade eldstader + med/utan diameter/flagga ===
Contura 192 0 48 144
J\u00f8tul 72 72 0 0
Schiedel 5 0 0 5
```

Siffrorna (totalt | riktig | endast_ytterdiameter | utan varde). De 48 Contura
har `rokror_diameter_mm=150`, `kalla_falt.rokror_diameter_mm='anvisning'` och
flaggan `endast_ytterdiameter` (sattes 210 via `scripts/skriv_rokror_210.py`).
De 144 utan varde har ofta `stos_ytterdiameter_mm=150` men saknar
`rokror_diameter_mm` i specs. Jotul: alla 72 har riktig varde. Schiedel
(skorstentillverkare, felklassad som eldstad) saknar bade `rokror_diameter_mm`
och `stos_ytterdiameter_mm`.

Lagring: `produkt.specs` jsonb — `rokror_diameter_mm`, `stos_ytterdiameter_mm`,
`flaggor[]`, `kalla_falt.rokror_diameter_mm`.
Historik: 209/210/214/225/234/296 `scripts/skriv_rokror_*.py` skrev varden ur
`inbox/dop/rokror_*.csv` (kalla "anvisning (contura jsonl)" m.fl.).
Inga migrations ror `rokror`.

Forslag till 385 (dry-run, Max avgor): `scripts/skriv_rokror_384.py` tar bort
flaggan `endast_ytterdiameter` och satter `kalla_falt='Contura 2026-11-04'`
for urval A (48 med flagga + diam=150) samt satter `rokror_diameter_mm=150`
for urval B (Contura utan diameter dar `stos_ytterdiameter_mm=150`). Mall
redovisad i `output/spec/384_kartlaggning_resultat.md`.

**Faktarutan:**

Byggs i `static/js/eldstad.js:3144-3171` (`eldByggMattRuta(mod)`): titel
(3149-3150), Nominell effekt (3151), Verkningsgrad (3152), Rokgastemperatur
med/utan " (tillverkarens uppgift)" (3153-3160), Vikt + " (tillverkarens
uppgift)" (3161-3165), Provad enligt (3166), Prestandadeklaration (3167),
fotnot (3168). Helper `_eldRad(label, val)` pa 3141-3143. HTML-hallare
`<div id='eld-matt-ruta' class='matt-ruta'...>` i `static/index.html:574`.
Data finns i `mod.rokror_diameter_mm` (returneras av `_bygg_eldstad_post`
i `startklart/routes/produkter.py:76`). Forslag till 386: ny rad analogt med
vikt, placering efter rokgastemp och fore vikt.

**Sektionen med rokrorsvalen (`eld-rokror-wrap`):**

HTML `static/index.html:628-646`. IDs: `eld-rokror-wrap`, `eld-rok-hint`,
`eld-rokror-forifylld`, `eld-rokror-forifylld-text`, `eld-rokror-justera-lank`,
`eld-rokror-redigering`, `eld-rokror-seg` (knappar 100/150/200/Annat),
`eld-rokror-diam`, `eld-rokror-diam-err`, `eld-rokror-diam-badge`.
JS: `static/js/eldstad.js` 90-95, 960-964, 1021-1030, 1855, 2430, 2627,
2688-2697, 2985-2990, 3097-3102, 3173-3178, 3180-3191, 3193-3230,
3255-3291. Routes: `POST /api/generate/eldstad`
(`startklart/routes/eldstad.py:456, 580-585, 643`). Vardet anvands bara i
`validate_produktdata` (`startklart/rules/produktdata.py:94-97`). **INGEN
generator/mejl/kundguide/etjanst-faltmappning laser `rokror_diameter_mm`**
(grep i `startklart/generators`, `startklart/mejl`, `startklart/etjanst`,
`startklart/data/byggr/*.json`).

Konsekvens om sektionen tas bort helt: 0160/0115/0117/0162 utan registret-
varde → 400 fran API; 0188 oforandrad; manuellt lage → 400. Forslag (386):
visa sektionen bara nar vardet saknas och i manuellt lage.

**Bilder FORE** (lokal server KUNDFLODE=1, 0160 LAH\u00c4LL 12:9,
dator 1440x900 scale 2 + iPhone 390x844):
```
$ curl -sS http://127.0.0.1:8000/health
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
$ python3 output/kartlaggning_384/bilder.py
=== dator ===
510 Style dator {'modell_text': '510 Style', 'rokror_wrap_visible': True, 'forifylld_text': 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)', ...}
i51 dator {'modell_text': 'i51', 'rokror_wrap_visible': True, 'forifylld_text': '...', 'diam_value': '', 'seg_val': None}
F305LL dator {'modell_text': 'F 305 LL', 'rokror_wrap_visible': False, ...}
=== iphone === (samma monster)
```
Sex PNG i `output/kartlaggning_384/` — oppnade med Read. Faktarutan visar
inte rokrorsdiameter for nagon modell. Sektionen synlig for 510 Style och
i51, dold for F 305 LL.

**Tester (grep), ordinarie kategori a/b/c:**

Berorda med id/text: tests/test_rokror_stos150_282.py (a+b),
tests/test_rokror_forifyllning_211.py (a+b), tests/test_stosledtext_219.py
(a+b), tests/test_rokror_alternativ_297.py (a+b), tests/test_ordning_steg3_284.py
(a+b), tests/test_max_justeringar_273.py (c+a), tests/test_rokror_0188_353.py
(a), tests/test_kundflode_falt.py (c), tests/test_frontend_kontrakt.py (b),
tests/test_frontend_eldstad_behavior.py (a), tests/test_karta_steg1_354.py (a),
tests/test_eldstad_produkt_id.py (b), tests/test_eldstad_bristlista.py (b),
tests/test_produkter_api.py (b), tests/test_produktdata.py (b), plus
scripts/e2e_prod.py:246-251 (a). Full tabell + konsekvens per fil i
`output/spec/384_kartlaggning_resultat.md`.

Forslag pa byggsessioner 385 (data), 386 (faktaruta + sektionen bort) och
387 (deploy) med Tillatna testandringar-rader redovisade i resultat-md:n.

Resultatet skrivet: `output/spec/384_kartlaggning_resultat.md`.
Innehaller ordet KARTLAGGNING.

## IF — avslut

Status: OK.

```
$ wc -c STATUS.md
16307 STATUS.md
$ python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
$ git log --oneline -1
0cd1642 docs(session384): kartlaggning rokror faktaruta
$ git push origin main
   2ae5b90..0cd1642  main -> main
$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
$ bash scripts/server.sh status
stoppad
$ python3 scripts/granska.py --session 384 --bas 2ae5b905db8d00ef4b8b8b18cef948f7c4474646
SKREV /Users/max/StartKlart/output/granskning/384.md
$ python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0
```

STATUS.md 384 overst (`## Session 384 (2026-11-04) — Kartl\u00e4ggning:
r\u00f6kr\u00f6rsdiameter i faktarutan`), `Senast uppdaterad: 2026-11-04
(session 384)`, session 380 flyttad till `docs/status_arkiv.md` (overst).
Ordet granska.

**Fallna kommandon ur `output/granskning/384.md`:**

- 2026-11-04T08:48:06Z `ls output/kartlaggning_384/` exit=1 — mappen fanns
  inte an (skapades efterat).
- 2026-11-04T08:49:58Z `python3 output/kartlaggning_384/select_rokror.py`
  exit=1 — `startklart.config` har inget `load_env` i det paketet (utbytt
  mot `import startklart.config as _cfg`).
- 2026-11-04T08:50:02Z `grep -E load_dotenv|dotenv startklart/config/__init__.py
  startklart/config.py` exit=2 — `startklart/config.py` finns inte (bara
  paketet), grep gav tydlig trafftext.
- 2026-11-04T08:53:36Z `grep -lE rokror|r\u00f6kr\u00f6r data/byggr/` exit=2 —
  `data/byggr/` finns inte (riktig sokvag `startklart/data/byggr/`).
- 2026-11-04T08:53:44Z `grep -lE rokror|r\u00f6kr\u00f6r|anslutningsstos
  startklart/data/byggr/` exit=2 — sokvag ar katalog, krav `-r`.
- 2026-11-04T08:54:11Z `grep -lE rokror_diameter_mm scripts/` exit=2 — sokvag
  ar katalog, krav `-r`; anvande Grep-verktyget istallet.
- 2026-11-04T08:54:59Z `python3 -c ...rows=q("...ILIKE '%305%'...")` exit=1 —
  psycopg tolkade `%3` som ogiltigt platshallare; omformat med `LIKE 'F 305%%'`.

**Sist:**
- HEAD lokalt: 0cd1642d75012a568c984d4e9843fad411c8ed87
- origin/main: 0cd1642d75012a568c984d4e9843fad411c8ed87
- VPS: ej kontrollerad.

## Forslag

1. Session 385: `scripts/skriv_rokror_384.py --dry-run` → Max OK → `--apply --bekrafta N` for att lyfta 48 Contura (`endast_ytterdiameter` bort, `kalla_falt='Contura 2026-11-04'`) och satta `rokror_diameter_mm=150` for Contura-modeller utan diameter men med `stos_ytterdiameter_mm=150`. Nytta: Contura-beskedet 2026-11-04 blir riktig uppgift; risken sma eftersom skrivningen kraver `--bekrafta` + per-rad loggning.
2. Session 386: faktarutan far ny rad `R\u00f6kr\u00f6rsdiameter N mm` och sektionen `eld-rokror-wrap` visas bara nar vardet saknas eller manuellt lage ar aktivt. Tester per `Tillatna testandringar` i resultat-md:n. Nytta: enklare kundflode utan onodig fraga; risk: beror flera UI-tester (listade).
3. `kontrollera_integritet.py` kommer sannolikt att andras i 385 eftersom flaggan `endast_ytterdiameter` idag ger fel for de 48 Contura; nar flaggan tas bort borde den regeln fungera som den ska utan andring. Verifiera innan `--apply`.
