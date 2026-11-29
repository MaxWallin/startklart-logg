# AVSLUTSRAPPORT — Session 392

## JG — baslinje, skript och torrkörning

Status: OK

```
Already on 'main'
Already up to date.
687b428794367ad4ffee702db8a06385d9427f18
687b428794367ad4ffee702db8a06385d9427f18
BASLINJE anvander HEAD 687b428794367ad4ffee702db8a06385d9427f18
BASLINJE OK
sparat 192 rader till /Users/max/StartKlart/output/korningar/392/fore.json
```

```
18 passed in 0.23s
```

```
=== URVAL (37 Contura 150 mm, stos enligt anvisning) (37 rader) ===
SUMMA = 37
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 37)
```

Alla 37 modeller finns som G1 i `output/kartlaggning_391/contura_68.csv` och varje citat innehaller '150'. BASLINJE.

## JH — skrivning och kontroll

Status: OK

```
python3 scripts/skriv_rokror_392.py --apply --bekrafta 37
SUMMA = 37
skrivna=37
```

```
KALLA Contura 2026-11-04: 124
KALLA Contura 2026-11-04 (stos enligt anvisning): 37
ovriga oforandrade: diff=0 (forvantat 0 av 155)
```

Summa 124 + 37 = 161 av 192 Contura; ovriga 155 oforandrade mot `fore.json` (diff=0). Jotul oforandrad.

```
RESULTAT: OK
```

```
=== ATERSTALLNING (dry-run) 37 rader ===
SUMMA = 37
```

Aterstallningsskriptet `output/korningar/392/aterstall.py` koer bara `--dry-run`. rokror_diameter_mm.

## JI — avslut

Status: OK

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

```
SKREV /Users/max/StartKlart/output/granskning/392.md
## FALLNA KOMMANDON
(inga)
```

`docs/ref/rokror_dop_tackning.md` fick raden `Inlast 2026-11-04 (session 392): 37 Contura 150 mm, stos enligt anvisning (session 391), Max fraga 10`. `STATUS.md` 392 overst (16006 bytes), session 388 flyttad till `docs/status_arkiv.md` (overst). `Senast uppdaterad: 2026-11-04 (session 392)`. Commit + push main (`a714b3f`). `scripts/spegla_docs.py` kort (36 filer). Server stoppad (ingen server startad). VPS: ej kontrollerad. granska.

## Forslag

- Nasta session: skriva rokror 125 mm for Contura 210 x2 (G2) och 200 mm for i10/i20 (G2) som ar entydiga ur session 391; 11 osakra G1 (110, 130, i1, i2, 510/556 TL Style) kan utredas med manuell komplettering eller mejlsvar fran Contura. Nytta: fler produkter far rokror-varde; risk: 110/130/i1/i2 har alternativt utv/inv-matt, bor diskuteras med Contura forst.
- `skriv_rokror_392.py` har SELECT med `WHERE id = ANY(...)` + `NOT (specs ? 'rokror_diameter_mm')` — om samma id-lista koors igen ger den 0 rader (inte 37), vilket brytter antal-37-spararren. Nytta: idempotent; risk: ingen (bekraftbar via rowcount).
- `output/korningar/392/aterstall.py` saknar --apply-flagga (bara dry-run). Nytta: ingen risk for oavsiktlig aterstallning; risk: om aterstallning blir nodvandig behovs ett nytt skript eller manuell SQL.

HEAD lokalt: `a714b3f40a422e3a49983e40ec79edd8bdac50cb`
origin/main: `a714b3f40a422e3a49983e40ec79edd8bdac50cb`
VPS: ej kontrollerad
