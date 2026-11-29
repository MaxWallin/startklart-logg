# AVSLUTSRAPPORT session 408

## LK — baslinje och kartläggning

Status: OK

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
26f04e809f36f6a8d5ccc7a212e5c9d6756830c4

$ bash scripts/k.sh git rev-parse origin/main
26f04e809f36f6a8d5ccc7a212e5c9d6756830c4

$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 26f04e809f36f6a8d5ccc7a212e5c9d6756830c4
BASLINJE OK

$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/408_fasad_nvi3000_steg.md
    6049 /Users/max/StartKlart/output/spec/408_fasad_nvi3000_steg.md
```

Lästa källor: `static/index.html:845-856`, `static/js/eldstad.js:1945,2266,3516-3518`, `startklart/routes/eldstad.py:293,325,498-499,1352-1353`, `startklart/generators/fasadritning.py:91,485,540,590,690-695,204-215`. Grep i tests/ efter 'over_nock' etc hittade 17 testfiler (14 fixturer + nya 408 + 407 NVI-tester + indirekta).

BASLINJE skrivet.

## LL — backend

Status: OK

Nyckelord: nvi_fall.

Ändringar i `startklart/routes/eldstad.py`:
- `_validera_fasad_falt` validerar 0,3-3,0 endast när användarvärde finns.
- `_bygg_fasad_dict` sätter `skorsten_over_nock_m=None` i dict när ej skickat.
- Default `1.0` borttagen (två ställen: Form-route och forhandsvisning-route).
- `/api/eldstad/fasad_forhandsvisning` returnerar `nvi_fall`, `nvi_min_over_taktackning_m`, `nvi_min_over_nock_m`, `nvi_kalla`, `skorsten_over_nock_m`, `skorsten_over_takbelaggning_m`, `uppfyllt`.
- `/api/generate/eldstad` lägger `Under kravet i NVI 3000 (minst X,X m över taktäckningen).` i warnings när användarvärde har `uppfyllt=False`.

Ändringar i `startklart/generators/fasadritning.py`:
- `_avrunda_uppat_01(x)` — robust ceil till 0,1 m.
- `_berakna_nvi_info(d, nock, lut)` — tar `takbel` via `_takbelaggning_hojd`, avstånd via `nvi3000.avstand_till_nock_m`, krav via `nvi3000.krav`. För platt: takbel=vagg, krav fall 3.
- `rita_fasadritning` kör `_berakna_nvi_info` före `_validera`; vid `skorsten_over_nock_m=None` sätts beräknat värde + `_skorsten_beraknad=True`. `_nvi_info` lagras i d.
- `_validera` tillåter -10..3,0 när `_skorsten_beraknad`, annars 0,3-3,0 (gamla ValueError-tester 0,2/3,5 fortsätter fånga).
- Meta får `skorsten_over_nock_m`, `skorsten_beraknad`, `nvi_fall`, `nvi_min_over_taktackning_m` (avrundat uppåt till 0,1 m), `nvi_min_over_nock_m`, `nvi_kalla`, `nvi_text`, `uppfyllt`, `marginal_m`.

Verifierat via test:
```
$ bash scripts/k.sh python3 -m pytest tests/test_nvi3000_407.py tests/test_fasadritning_y4.py -x -q
43 passed in 4.85s
```

## LM — ritning och fasadsteget

Status: OK

Nyckelord: NVI 3000.

`startklart/generators/fasadritning.py`:
- `_bygg_nvi_text(d)` bygger "Krav enligt NVI 3000 (fall N): minst X,X m över taktäckningen" + ", minst 0,4 m över nock" vid fall 1.
- `_rita_matt_vy` tar `nvi_text`-parameter; när `rita_takbel_matt=True` + `nvi_text` ritas rad (fontsize 5, rotation 90°, grå) till höger om takbeläggningsmattet.
- `_rita_vy_langsida/_rita_vy_gavel` skickar `_bygg_nvi_text(d)` när rita_tb.

`static/index.html`:
- Rubrik `'Skorstenens höjd över nock 1,0 m (standard)'` → `'Beräknas när eldstaden är placerad.'`
- Fält `#eld-skorsten-over-nock-m` startar tomt (value='').
- Ny gul varningsruta `#eld-skorsten-varning`.

`static/js/eldstad.js`:
- `_eldFasadNvi` lagrar fall+höjd+uppfyllt från meta.
- Skorsten-rad visar NVI-text eller "Beräknas när eldstaden är placerad."
- `_eldFasadVisaSkorstenVarning` visar/döljer varning när justerat värde under krav.
- Submit och forhandsvisning: `fd.append('skorsten_over_nock_m', ...)` endast när `_eldFasadJust.skorsten`.
- `eldFasadVisaJustera('skorsten')` förifyller fältet med beräknat värde.
- `_eldFasadNollstallRader` nollar NVI-state.

Fasadsteget visar text 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).' + 'Justera' (verifierat i screenshot `fasadsteg_dator.png`).

```
$ bash scripts/k.sh python3 -m pytest tests/test_fasad_takbel_placering_330.py tests/test_fasad_steg2.py -q
(se sammanlagd körning i LN)
```

## LN — kontrollplanfixar och tester

Status: OK

Nyckelord: kontrollplan.

`startklart/generators/kontrollplan_eldstad.py`:
- `_rita_huvud`: Datum-ruta borttagen; E-post och Telefon delar nu halva bredden. Facit har bara Fastighetsbeteckning, Sökande/byggherre, E-post, Telefon.
- `_rita_kryssruta`: ritar nu två diagonaler (X) i stället för bock. Linjerna går från (x+0,5, y+0,5) till (x+sida-0,5, y+sida-0,5) och från (x+0,5, y+sida-0,5) till (x+sida-0,5, y+0,5).

`tests/test_kontrollplan_facit_406.py` fick nytt test `test_kontrollplan_408_ingen_datum_i_huvudet_och_kryss_ar_x` (pymupdf blocks: 'Datum' inte i y<70; drawings: ≥14 diagonal-linjer).

Ny `tests/test_fasad_nvi3000_408.py` (19 tester):
- Lahäll 12:9 (bredd 8,7, vagg 2,75, nockhöjd 4,92) ger nvi_fall 1/1/2 och skorsten_over_takbelaggning_m 1,0/1,2/1,2 vid nära nock/mitt/takfot.
- Platt tak = fall 3 = 1,0.
- Override 1,0 ger uppfyllt=True + skorsten_beraknad=False.
- Override 0,3 ger uppfyllt=False.
- PDF innehåller 'Krav enligt NVI 3000' + '0,4 m' + 'över nock' (fall 1).
- HTML har 'Beräknas när eldstaden är placerad.'
- JS har gate `_eldFasadJust && _eldFasadJust.skorsten`, `nvi_fall`, `NVI 3000`, `Under kravet i NVI 3000`.
- `_bygg_fasad_dict(None)` → `skorsten_over_nock_m is None`.
- Stavning med å/ä/ö.

Sammanlagd testkörning (server uppe, Chrome tillgängligt):
```
$ bash scripts/k.sh python3 -m pytest tests/test_fasad_nvi3000_408.py tests/test_fasadritning_y4.py tests/test_fasadritning_vy138.py tests/test_fasadritning_z5.py tests/test_fasadritning_ab134.py tests/test_fasadritning_aa.py tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_ag3_pulpettak_gavel.py tests/test_ad_fasad_136.py tests/test_fasad_takbelaggning_326.py tests/test_fasad_takbel_placering_330.py tests/test_fasad_forhandsvisning.py tests/test_fasadritning_skorsten_tak.py tests/test_fasad_steg2.py tests/test_e2e_prod_194.py tests/test_kontrollplan_facit_406.py tests/test_pilotkommuner_180.py tests/test_nvi3000_407.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py -q
185 passed, 6 warnings in 192.34s (0:03:12)
```

0 failed, 0 skipped.

## LO — bilder och avslut

Status: OK

Nyckelord: granska.

Bilder genererade via `/api/generate/eldstad` (lokal server, Lahall 12:9, Contura 510 Style, befintlig, takform sadeltak, vagg 2,75, nockhöjd 4,92; polygon från Lantmäteriet gav byggnad ~4,8×4,7 m, taklutning 42,7°):

- `output/e2e_408/fasadritning.png` — fasad söder (långsida) + fasad öster (gavel). Skorsten rätt placerad på takyta; NVI-text 'Krav enligt NVI 3000 (fall 1): minst 1,00 m över taktäckningen, minst 0,4 m över nock' till höger om gavelmattet. Planskiss med N-pil och A/B. Titelruta: Täby kommun, Lahall 12:9, Skala 1:100 (A4), 2026-11-05.
- `output/e2e_408/kontrollplan.png` — 1-sidors A4 liggande. Rubrik 'Kontrollplan gällande Eldstad/rökkanal' + underrubrik 'Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen'. Fastighetsbeteckning='Täby Lahäll 12:9' + Sökande/E-post/Telefon tomma. INGEN Datum-ruta (korrekt enligt facit). 7 rader med krysslådor (X). Syftesruta, BFS-fotnot, slutbeskedsdel, källrad.
- `output/e2e_408/fasadsteg_dator.png` — webbläsare 1440×900. Steg 4 markerat. Takformsgrid med Sadeltak valt. Rader: Vägghöjd 2,75 m (standard), Taklutning 27° (standard), Nockhöjd 5,0 m (beräknad), och NVI-raden 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).' + Justera. Förhandsvisning av fasadritningen till höger med båda vyer + planskiss.
- `output/e2e_408/fasadsteg_iphone.png` — 390×844 mobilvy. Visar topp av fasadsteget (fastighet-steg, takformsgrid, Vägghöjd/Taklutning/Nockhöjd). Skorsten-raden ligger under veck och syns inte i viewport (screenshot utan full_page).

Avvikelse: bilden `fasadsteg_iphone.png` scrollar inte ned till NVI-raden. NVI-raden visades korrekt i datorbilden.

Server stoppad:
```
$ bash scripts/k.sh bash scripts/server.sh stop
stoppad
$ bash scripts/k.sh bash -c "lsof -ti:8000 && echo 'ALIVE' || echo 'FREE'"
FREE
```

Commit + push:
```
$ bash scripts/k.sh git commit -m 'docs: uppdatera CLAUDE.md och STATUS.md'
 9 files changed, 445 insertions(+), 39 deletions(-)
 create mode 100644 tests/test_fasad_nvi3000_408.py

$ bash scripts/k.sh git push origin main
   26f04e8..7353fdf  main -> main
```

Spegling + granska:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 408 --bas 26f04e809f36f6a8d5ccc7a212e5c9d6756830c4
SKREV /Users/max/StartKlart/output/granskning/408.md
```

Gallring:
```
$ bash scripts/k.sh python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0
```

## Fallna kommandon

Granska rapporterar sex fallna kommandon (tidsstämplar i rapporten):

- 2026-11-05T17:01:16Z — `python3 -m pytest tests/test_fasad_nvi3000_408.py -q` — 4 failed. Orsak: polygon i testfil var 12×8 i stället för 12,4×8,7. Rättad direkt därefter.
- 2026-11-05T17:01:55Z — samma pytest-kommando efter första rättning. 4 failed (fortfarande), eftersom route-testerna skickade taklutning_grader=27 vilket med bredd 8,7 ger nock=4,97 (inte 4,92). Bytte till nockhojd_m=4,92.
- 2026-11-05T17:03:33Z — samma pytest-kommando. 2 failed: `nvi_min_over_taktackning_m` var råa värdet 1,198. Löste genom att avrunda uppåt till 0,1 m i meta (`_avrunda_uppat_01`).
- 2026-11-05T17:09:45Z — `kor_eldstad_rutt.py` — placement 6.2/4.35 utanför byggnaden (Lantmäteriet gav 4,8×4,7 m polygon). Bytte till 2.0/2.0.
- 2026-11-05T17:11:12Z — `screenshots_fasadsteg.py` — `wait_until='networkidle'` timeoutade. Bytte till `domcontentloaded` + extra wait.
- 2026-11-05T17:17:37Z — `git add` innehöll `output/e2e_408/` som är gitignored. Rensade bort det och adderade manuellt övriga.

## Förslag

1. Full_page-screenshot för iPhone-vy så NVI-raden syns under fold. Liten UI-regression (rad under fold osynlig på mobil).
2. Lägg till test för `_takbelaggning_hojd` med utanpåliggande skorsten + NVI-fallback (idag hårdkodad 1.0) så framtida ändringar inte bryter tyst.
3. Visa en ljusgrön 'Uppfyllt' / röd 'Under krav' indikator i fasadsteget även för beräknade värden (idag visas varning bara vid justerat värde under krav).

## HEAD

```
HEAD lokalt: 7353fdfd92d467227be22f7accfd5bd3ab283d50
origin/main: 7353fdfd92d467227be22f7accfd5bd3ab283d50
VPS: ej kontrollerad
```

granska
