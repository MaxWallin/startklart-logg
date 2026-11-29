# AVSLUTSRAPPORT - Session 200 (Utredning: vikt saknas för verifierade eldstäder)

Gren: `natt/2026-10-19c`. Ingen deploy, ingen DB-ändring, inga serverkommandon,
ingen webbhämtning.

## HX - BASLINJE och gren

Baslinje enligt CLAUDE.md.

```
3f6c8fd2852d7d956d25eea8b559eeec7f4835d3
3f6c8fd2852d7d956d25eea8b559eeec7f4835d3
BASLINJE OK
```

Gren skapad och pushad:

```
Switched to a new branch 'natt/2026-10-19c'
branch 'natt/2026-10-19c' set up to track 'origin/natt/2026-10-19c'.
```

Fallet kommando: 2026-10-19T12:01:43Z `python3 scripts/baslinje.py` exit=2
("the following arguments are required: --head"). Rättat genom att köra om med
`--head 3f6c8fd` som gav `BASLINJE OK`.

Nyckelord: BASLINJE. Status: OK.

## HY - utredningen

SELECT i Neon (72 av 269 verifierade eldstäder saknar vikt_kg). Alla 72 har
DoP i tabellen `dokument` (doktyp='dop'). Lokal anvisnings-jsonl finns för
en delmängd Contura men ingen entydig vikt kan plockas (flera_varden eller
inget värde).

```
Totalt verifierade (ej dold): 269
Saknar vikt_kg: 72
Per varumarke:
  Contura: 60
  Jøtul: 12
```

Dokument-tabellen:

```
Dokumentation per doktyp (produkter med vikt saknad):
  dop: 72
Produkter helt utan dokument i dokument-tabellen: 0
```

Klassning A/B/C:

```
A=0 B=72 C=0 (summa=72)
A per varumarke: Counter()
B per varumarke: Counter({'Contura': 60, 'Jøtul': 12})
C per varumarke: Counter()
```

B uppdelat och tunga grupper:

```
B1: 24 B2: 48
B1 med minst en kandidat > 400 kg: 3
  Contura i31 EN 13240:2001 [350.0, 425.0, 385.0]
  Contura i41 EN 13240:2001 [355.0, 425.0, 390.0]
  Contura i41 EN 16510-2-1:2022 [355.0, 425.0, 390.0]
EN 15250 i B2: 10
B2 per varumarke: Counter({'Contura': 36, 'Jøtul': 12})
```

Fil skrevs: `docs/ref/eldstad_vikt_saknas.md`.

```
     235 docs/ref/eldstad_vikt_saknas.md
   10082 docs/ref/eldstad_vikt_saknas.md
```

Nyckelord: eldstad_vikt_saknas.md. Status: OK.

## HZ - avslut

Dokumentstorlek-test (test_docs_storlek) passerar efter STATUS.md-uppdatering:

```
.....                                                                    [100%]
5 passed in 0.07s
```

Commit och push:

```
[natt/2026-10-19c 259b303] docs(session200): utredning vikt saknas for eldstader
 3 files changed, 253 insertions(+), 12 deletions(-)
 create mode 100644 docs/ref/eldstad_vikt_saknas.md
To https://github.com/MaxWallin/StartKlart.git
   3f6c8fd..259b303  natt/2026-10-19c -> natt/2026-10-19c
```

Spegla_docs:

```
Speglat 31 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/200.md
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000: ingen lyssnare
```

Nyckelord: granska. Status: OK.

## Förslag

1. **Vikt för piloten är inte blockerande** - ingen av de 72 produkterna
   används utanför pilotkommunerna (0160/0162/0117/0115/0188) på ett sätt
   som gör konstruktionshandling tvingande, så länge resultatsidan bara
   visar vikt när den finns. Status: avvakta beslut.
2. **Skördningsturen (B2 Contura 36 rader)** är billigast att åtgärda:
   kör `scripts/skorda_anvisning.py` mot `www.contura.eu` under en
   session, parsa med `startklart/dop/anvisning.py`, låt resultatet
   bli nya rader i `inbox/dop/contura_anvisning5.jsonl`. Många av de 36
   kommer att hamna i B1 (flera_varden) efter skördningen.
3. **Jøtul 12 rader** - `scripts/hamta_saknad_vikt.py` har en
   `_jotul_produktsida_vikt`-sökväg som läser produktsidan JSON direkt;
   kräver att `www.jotul.com` + `documents.jotulgroup.com` läggs till i
   `config/playwright_origins_bas.txt` (robots.txt kollas automatiskt).
4. **EN 15250-kakelugnar (10 rader)** är ett eget spår - Contura
   publicerar inte installationsanvisning som PDF för dem. Antingen
   hämta vikt från produktbladet eller sätt en varning i registret
   `tung_typ=true` för EN 15250 utan vikt.

## Baslinje

- HEAD lokalt: `259b3039558a969e7b11c1f6f89c4930c01b4a42`
- origin/natt/2026-10-19c: `259b3039558a969e7b11c1f6f89c4930c01b4a42`
- origin/main: `3f6c8fd2852d7d956d25eea8b559eeec7f4835d3`
- VPS: ej kontrollerad (inga serverkommandon enligt specifikationen).
