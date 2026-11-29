# Rapport session 451 — Kallrad och kolumner i kontrollplanen

## SA — baslinje och orsak
Status: OK.
HEAD lokalt = origin/main vid start:
```
8f5ed88a2e368a155d60b73dddb8e30a04db42b0
```

Orsak till buggen i kallraden (`startklart/generators/kontrollplan_eldstad.py:69-72`):
```python
kalla = regel.get('kalla', '')  # kalla ar ett dict ur regelregistret
sk = regel.get('senast_kontrollerad', '')
L.rita_kallrad(c, f, y,
               'K\u00e4lla: %s, kontrollerad %s.' % (kalla, sk))
```

Fanns buggen fore 450? Ja. `git show e35a96f:startklart/generators/kontrollplan_eldstad.py` rad 195-200 har samma monster:
```
195:    kalla = regel.get('kalla', '')
...
200:                 'K\u00e4lla: %s, kontrollerad %s.' % (kalla, sk))
```

Andra generators med samma monster? Nej. Grep i `startklart/generators/` efter `kalla`-anvandning ger bara:
```
startklart/generators/kontrollplan_eldstad.py:69:    kalla = regel.get('kalla', '')
startklart/generators/kontrollplan_eldstad.py:72:                   'K\u00e4lla: %s, kontrollerad %s.' % (kalla, sk))
startklart/generators/fasadritning.py:1093:        meta['nvi_kalla'] = nvi_info['kalla']  # meta-dict, inte PDF-text
```

Grep i `tests/` efter 'Källa' i PDF-text: bara snapshot-fil `tests/data/kontrollplan_eldstad_befintlig_fore.txt:67` (baslinjefixtur fran 450).

Tabellhuvudet: `_BREDDER = [10.0, 107.0, 86.0, 82.0, 86.0, 26.0, 32.0, 130.0]` — Datum 26 pt och Signatur 32 pt gor att rubrikerna krockar i "DatumSignatur".

Rivningens underrubrik: `kontrollplan_rivning.py:124` har `c.drawString(20*mm, y, 'Enligt PBL 10 kap. 6\u20138 \u00a7\u00a7')` dar 20mm = 56.7pt, medan eldstadens rubrik ligger pa MARGIN_X = 18 pt via `L.rita_header`.

Nyckelord: BASLINJE.

## SB — rattning
Status: OK (SB.1 + SB.2); STOPP (SB.3).

**SB.1 — kalltext som lasbar mening:** Ny funktion `startklart.regelregister.kalltext(regel)`:
```python
def kalltext(regel):
    kalla = regel.get('kalla') or {}
    text = (kalla.get('citat') or regel.get('titel') or '').strip()
    utgivare = (kalla.get('utgivare') or '').strip()
    sk = (regel.get('senast_kontrollerad') or '').strip()
    delar = [d for d in (text, utgivare) if d]
    huvud = ', '.join(delar)
    if sk:
        return 'K\u00e4lla: %s, kontrollerad %s.' % (huvud, sk)
    return 'K\u00e4lla: %s.' % huvud
```
Anvands i `kontrollplan_eldstad.py:69` som nu ar `L.rita_kallrad(c, f, y, _kalltext(regel))`. Granskningsfil fran regelexpert: `output/regelexpert/451_kalltext.md` (godkant; en reservation: rekommendation att ocksa ta med `kontrollerad_av` — valt att folja specen SB.1 exakt).

**SB.2 — bredare Datum/Signatur-kolumner:** `_BREDDER` fran `[10, 107, 86, 82, 86, 26, 32, 130]` till `[10, 100, 76, 74, 78, 52, 60, 109]` pt (summa 559 oforandrad). Datum 26->52, Signatur 32->60. Brodtext 7,5 pt behallen (ryms utan overlapp enligt `test_eldstad_ingen_textoverlapp`). Spec: ">= 8 pt om det ryms utan overlapp; annars 7,5 och redovisa" — 8 pt skulle gora prestandadeklarationstexten overfull pga smalare anmarkningskolumn, darfor 7,5 pt behallet.

**SB.3 — rivningens underrubrik:** STOPP. For att andra x-koordinaten `20*mm` i `kontrollplan_rivning.py:124` kravs andring av raden. Det andrar `citat_norm` for posten i `data/regler/_sparrar/kanda_forekomster.json:124` (PBL-matchning) och triggar `test_sparr1_inga_okanda_regelforekomster`. Specen sager "data/regler rors inte". Underrubriken ar aterstalld till det ursprungliga `c.drawString(20*mm, y, 'Enligt PBL 10 kap. 6\u20138 \u00a7\u00a7')`.

Nyckelord: kalltext.

## SC — tester, bilder, avslut
Status: OK.

Nytt `tests/test_kalltext_451.py` (11 tester):
- ingen genererad PDF (eldstad befintlig/invandig/utanpaliggande kontrollplan, rivning kontrollplan, kundguide, kundguide_rivning, fasadritning x3) innehaller `{'`, `'dokument'` eller `docs/regler/`
- tabellhuvudets kolumner Datum/Signatur/Eventuell anmärkning har minst 4 pt lucka i Inter Semibold 8 pt (pymupdf)

Tillatna teständringar (fil:rad gammal -> ny):
- `tests/test_kontrollplan_facit_406.py:65` `assert 'Se inskickad prestandadeklaration' in text` -> rad 65-69 `text_ren = text.replace('\n', ' ').replace('  ', ' ')` + `assert '...' in text_ren` (motsvarande for `Se Besiktningsprotokoll`, `Ansökan om slutbesked`). Rad 70 `'tilltr\u00e4desanordningar p\u00e5 tak' in text` -> `in text_ren`. Skal: smalare anmarkningskolumn (109 vs 130 pt) gor att pypdf bryter cellens text med `\n`.
- `tests/test_rattning_425.py:67-74` gammal `for span ... if 'kontrollerad p\u00e5 plats mot' in t: y_rad = span.get('bbox')[1]` -> samlar alla spans, verifierar strangen i sammanslaget `' '.join(t for t, _ in alla)` + letar y via `'kontrollerad p\u00e5 plats'` (utan "mot"). Skal: cellen bryts pa flera rader, "mot NVI 3000" ligger pa egen rad.

Testkorning (`test_kalltext_451` + `test_kontrollplan_layout_450` + `test_kontrollplan_facit_406` + `test_rattning_425` + `test_steg4_rader_414` + `test_regelgaranti_434` + `test_kundguide_154` + `test_docs_storlek` med lokal server):
```
94 passed, 6 warnings in 149.95s (0:02:29)
```
0 failed, inga nya skipped.

Bilder i `output/e2e_451/` (120 dpi, sida 1):
- `kontrollplan_eldstad_befintlig_sida1.png`: kallraden ordagrant "Källa: Åkersberga Vedspisars kontrollplan enligt Boverkets nya byggregler (BFS 2024:7 och BFS 2024:8) i kraft 2025-07-01., Åkersberga Vedspisar AB (kontrollplansmall), kontrollerad 2026-11-05." — ingen Python-dict, ingen docs/regler-sokvag. Tabellhuvudet visar "Kontrollen avser | Kontrollant | Kontrollmetod | Kontroll mot (underlag)* | Datum | Signatur | Eventuell anmärkning" med tydlig lucka mellan Datum, Signatur och Eventuell anmärkning.
- `kontrollplan_rivning_sida1.png`: rivningens underrubrik "Enligt PBL 10 kap. 6–8 §§" ligger fortfarande indragen (ca 20mm) jamfort med rubriken (ca 18pt) — SB.3 STOPP.

Commit och push till main: `850ddc2 451: kallrad utan dict + kolumner Datum/Signatur/Anmarkning bredare`.
spegla_docs.py kord: 37 filer till `/Users/max/StartKlart/output/docs`.
Servern stoppad.
granska.py kord: `output/granskning/451.md`.

Nyckelord: granska.

## Forslag
- SB.3 rivningens underrubrik bor fixas i en senare session dar en explicit "Regeländring godkänd" lamnas sa att posten i `data/regler/_sparrar/kanda_forekomster.json:124` kan uppdateras — enkel fix: `L.rita_header(c, f, 'Kontrollplan \u2013 Rivning', 'Enligt PBL 10 kap. 6\u20138 \u00a7\u00a7')` istallet for separat `drawString(20*mm, ...)`.
- Regelexperts rekommendation: overvag att ta med `kontrollerad_av` i kallraden (strikt arligare — namnger vem som kontrollerat), t.ex. "Källa: <citat>. Utgivare: <utgivare>. Kontrollerad <datum> av <kontrollerad_av>." Ligger utanfor dagens spec.

## HEAD
HEAD lokalt: `850ddc218d2c849600c1218a22ff72b5d6284329`
origin/main: `850ddc218d2c849600c1218a22ff72b5d6284329`
VPS: ej kontrollerad.
