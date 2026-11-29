# AVSLUTSRAPPORT — Session 208

## JD — baslinje
Status: STOPP (spec-preconditions JD ej uppfyllda)

BASLINJE: `scripts/baslinje.py` OK efter att tva obekraftade session 203-skript (`scripts/e2e_203_kakelugn.py`, `scripts/tid_203.py`) arkiverats till `output/arkiv_sessionsskript/` (gitignored, pre-existerande fran tidigare session). Arbetskatalogen var dock inte ren fore arkiveringen.

Spec kraver: `output/ko/207/KLAR ska finnas och SELECT ska visa 48 produkter med rokror_diameter_mm (annars STOPP)`.

Faktiskt:
```
$ ls output/ko/207/
AVVISAD
DEPLOY_GODKAND
KOR
fortsatt.md
prompt.md
```

```
$ python3 -c "... SELECT COUNT(*) FROM produkt WHERE varumarke='Contura' AND typ='eldstad' AND specs ? 'rokror_diameter_mm'"
Contura eldstader med rokror_diameter_mm: 0
Alla eldstader med rokror_diameter_mm: 0
rokror_diameter_mm i produkt.specs: 14   (endast rokkanal: Premodul/Schiedel)
```

Forvantat: `output/ko/207/KLAR` finns + 48 Contura-eldstader med `rokror_diameter_mm`.
Fick: `output/ko/207/AVVISAD` + 0 Contura-eldstader med `rokror_diameter_mm`. Session 207 blev aldrig genomford (hooken AVVISAD-ade prompten, formodligen pa `--apply`-radens innehall, och `scripts/skriv_rokror_207.py` existerar inte).

Baslinje-korning (efter arkivering):
```
$ python3 scripts/baslinje.py --head 02075b534ef7db618ed8dec06284a8908315ece1
BASLINJE OK
```

Fallna kommandon under JD (fran `output/granskning/208.md`):
```
- 2026-10-19T17:34:16Z  exit=1  python3 -c '... DATABASE_URL ...'  (KeyError)
- 2026-10-19T17:34:20Z  exit=1  python3 -c 'from startklart.config import DATABASE_URL'  (ImportError)
- 2026-10-19T17:34:27Z  exit=1  python3 -c '... SELECT FROM produkter ...'  (UndefinedTable: tabellen heter 'produkt', inte 'produkter')
- 2026-10-19T17:35:05Z  exit=1  ls scripts/skriv_rokror_207.py  (saknas)
```

## JE — forifyllning
Status: EJ KORD (JD stoppade — ingen forifyllning av "tillverkarens uppgift" ar meningsfull utan 48 Contura-rokrorsdiametrar i registret).

## JF — tester och skarmbilder
Status: EJ KORD (ingen `rokror_forifylld.png` producerad — berodde pa JE som i sin tur berodde pa JD).

## JG — avslut
Status: STOPP (ingen commit, ingen push, ingen STATUS.md-uppdatering — JD stoppade).

granska kordes anda for att producera `output/granskning/208.md`:
```
$ python3 scripts/granska.py --session 208 --bas 02075b534ef7db618ed8dec06284a8908315ece1 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/208.md
```

Server: inte startad i denna session.
```
$ lsof -i :8000 -sTCP:LISTEN
port 8000 fri
```

## Forslag
1. Kor session 207 pa nytt via ko-mekanismen (promptens `--apply`-rad behover sta ordagrant i prompten; AVVISAD-filen i `output/ko/207/` ska tas bort fore ny KOR). Verifiera darefter 48 Contura-eldstader via SELECT fore session 208 startas om. Nytta: utan rokror_diameter_mm i registret saknar JE/JF-arbetet verklig data.
2. Lagg `scripts/e2e_<NNN>_*.py` i `scripts/sessionsskript/` eller lat `scripts/gallra_lokalt.py --radera` ta bort obekraftade sessionsspecifika skript som `scripts/e2e_203_kakelugn.py` och `scripts/tid_203.py`. Nytta: baslinjen stoppar inte framtida sessioner pa artefakter som ingen tidigare session stadade undan. Risk: om Max villar spara sadant lokalt behovs ett undantag.
3. Lagg till en pre-check i `scripts/ko/bevakare.py` som varnar nar en spec-rad av formen `output/ko/<NNN>/KLAR ska finnas` refererar till en session utan `KLAR`. Nytta: beroenden mellan sessioner upptacks fore kon startar och sparar en falld JD. Risk: for stramt kan avvisa giltiga beroenden som ska losas manuellt.

---
HEAD lokalt: 02075b534ef7db618ed8dec06284a8908315ece1
origin/main: 02075b534ef7db618ed8dec06284a8908315ece1
VPS: ej kontrollerad.
