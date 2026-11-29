# AVSLUTSRAPPORT — Session 210

## IZ — baslinje och kontroll fore
Nyckelord: BASLINJE.

HEAD = origin/main, arbetskatalog ren, `output/ko/209/KLAR` finns, CSV har 48 anvisning-rader (alla Contura, alla 150), inga av de 48 ids har `rokror_diameter_mm` eller `kalla_falt.rokror_diameter_mm` satt i Neon.

```
ff75ab3b7556dfa4450e58b5b3acccbc34d62eb4
```

```
    2909 /Users/max/StartKlart/output/spec/210_rokror_48_in_i_registret.md
```

```
     271 inbox/dop/rokror_204.csv
```

```
48
```

```
rader_ur_db=48
har_rokror_diameter_mm=0
har_kalla_falt_rokror=0
skrev /Users/max/StartKlart/output/korningar/210/fore.json
```

Status: OK.

## JA — skript med torrkorning
Nyckelord: torrkörning.

Nytt `scripts/skriv_rokror_210.py` lager CSV:n, filtrerar pa `kalla='anvisning (contura jsonl)' + varumarke='Contura' + foreslaget=150`, visar vad som skulle skrivas utan `--apply`. Nytt `tests/test_skriv_rokror_210.py` med patchad DB (6 tester). Torrkorning: exakt 48 rader.

```
rader_att_skriva=48
  Contura 410 = 150 (kalla=anvisning)
  Contura 420 = 150 (kalla=anvisning)
  Contura 510 Style = 150 (kalla=anvisning)
torrkorning klar. inga db-andringar.
```

```
6 passed in 0.12s
```

Status: OK.

## JB — skrivning och kontroll
Nyckelord: rokror_diameter_mm.

```
rader_att_skriva=48
skrivna=48
```

SELECT efterat (via `scripts/efter_210.py`):

```
rader_48_rokror_150=48
rader_48_kalla_anvisning=48
totalt_produkter_med_rokror_diameter_mm=62
stos_ytterdiameter_mm_andrad=0
skrev /Users/max/StartKlart/output/korningar/210/efter.json
```

AVVIKELSE: forvantat `totalt antal produkter med rokror_diameter_mm = 48`, fick 62. De 14 extra ar skorsten/stos-produkter (3 Contura 130/150/200 + 11 Schiedel PERMETER SMOOTH och SMOOTH AIR), alla med `kalla=katalog`, satta i tidigare sessioner. Skriptets `WHERE ... AND (specs->>'rokror_diameter_mm') IS NULL` sakerstallde att inget av dem rordes. De 48 anvisning-raderna skrivna exakt enligt plan; stos_ytterdiameter_mm orord.

Status: AVVIKELSE (globala totalen 62 inte 48; forandringen pa de 48 ar korrekt, inga andra rader rordes).

## JC — avslut
Nyckelord: granska.

Hela sviten mot standardserver:

```
2306 passed, 1 skipped, 54 warnings in 1359.41s (0:22:39)
```

Nya tester (test_skriv_rokror_210.py) + docs-storlek:

```
11 passed in 0.16s
```

`docs/ref/rokror_dop_tackning.md` fick ny rad `Inläst i registret 2026-10-19 (session 210): 48 Contura, 150 mm; ytterdiametern används bara som ledtext (Max 2026-10-19).` STATUS.md: session 210 overst, session 204 flyttad till `docs/status_arkiv.md`. Commit + push:

```
[main 68c8b4d] data(session210): 48 rokrorsdiametrar inlasta i registret
 8 files changed, 378 insertions(+), 12 deletions(-)
```

```
   ff75ab3..68c8b4d  main -> main
```

Spegla docs:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

Server stoppad, port 8000 fri:

```
stoppad
```

```
port 8000 fri
```

Granskning: `output/granskning/210.md` skriven. FALLNA KOMMANDON: 2026-10-19T18:56:13Z `lsof -ti :8000` exit=1 (normalt — ingen lyssnar).

```
SKREV /Users/max/StartKlart/output/granskning/210.md
```

VPS: ej kontrollerad (inga serverkommandon).

Status: OK.

## HEAD lokalt och origin/main

```
68c8b4d0d7576cee91380135019894e9859f3f68
```

```
68c8b4d0d7576cee91380135019894e9859f3f68
```

## Forslag

1. De 14 skorsten/stos-produkter (Contura 130/150/200 + Schiedel PERMETER SMOOTH) som har `rokror_diameter_mm` i specs skiljer sig fran eldstadsregistret logiskt — en flagga `produkttyp=skorsten` eller egen schema-separering skulle gora framtida eldstad-SELECT (och spec-ratter som denna) enklare att formulera.
2. Nasta rokror-session bor hamta Jotul (72) och Schiedel-eldstader (5) via produktsidorna (Jotul JSON) + anvisningar (Schiedel PDF); `scripts/skriv_rokror_210.py` ar ett generellt monster for en csv-driven `--apply --bekrafta N` som kan ateranvandas.
3. `inbox/dop/rokror_204.csv` kan nu flyttas till `inbox/dop/arkiv_rokror_204.csv` for att framtida sessioner inte tror att det ar en ny osparad korning.
