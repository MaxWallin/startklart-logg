# AVSLUTSRAPPORT session 391

Kartlaggning (ingen skrivning till Neon): stosmatt for de 68 Contura utan rokrorsdiameter. Max 2026-11-04 'fyll i sa mycket som mojligt'. Rapportrad: JE, JF.

## JE — kartlaggning

Status: OK (KARTLAGGNING genomford; 68 rader grupperade G1-G4).

Baslinje:

```
BASLINJE anvander HEAD cc12ea16e741e8e9bac2cc42dca5f26b28e4bb12
BASLINJE OK
HEAD = origin/main = cc12ea16e741e8e9bac2cc42dca5f26b28e4bb12
```

SELECT (bash scripts/k.sh python3 output/kartlaggning_391/select_68.py):

```
RADER: 68
FIL: /Users/max/StartKlart/output/kartlaggning_391/select_68.csv
```

Fordelning efter alla extraktionssteg (inkl. steg 3 + manuell komplettering + korrigering):

```
G1 (stos 150 mm -> 150 mm rokror per Contura-svar 2026-11-04): 48
G2 (annat stosmatt - 125/126/200 mm): 10
G3 (ingen stosuppgift hittad): 0
G4 (kakelugn/kassett - 200- och 500-serien): 10
SUMMA: 68
```

G2-detalj (10 rader, kalla www.contura.eu-anvisningar):

```
210  (x2)  125 utv  Anslutningsstosens diameter ... utvandig 125 mm
i5   (x2)  125 utv  Anslutningsstosens ytterdiameter ar 125 mm
i6   (x2)  125 utv  Anslutningsstosens ytterdiameter ar 125 mm
i4   (x2)  126 inv  Anslutningsstosens innerdiameter ar 126 mm
i10        200 utv  Anslutningsstosens diameter O200 mm utv.
i20        200 utv  Anslutningsstosens diameter O200 mm utv.
```

G4-modeller (10 st, kakelugnar/kassetter som ansluts till befintlig murad eldstad - ingen separat stosdiameter i anvisningen):

```
Allmoge 520, 521, 523, 524   (500-serien, DoP C500-CPR-130625-SE-1)
Carina 522                    (500-serien)
Sonya 503                     (500-serien)
Duo 103                       (200-serien, DoP C200-CPR-130625-SE-1)
Herrgard Classic 201          (200-serien)
Rustik 101                    (200-serien)
Safir Classic 205             (200-serien)
```

Artefakter:

```
output/kartlaggning_391/select_68.csv            (68 rader + rubrik)
output/kartlaggning_391/contura_68.csv           (68 rader, gruppkolumn)
output/kartlaggning_391/stos_per_rad.json        (detaljer per produkt-id)
output/kartlaggning_391/cache_pdf/*.pdf          (30+ anvisnings-PDF hamtade fran contura.eu, 2 s delay)
output/spec/391_kartlaggning_resultat.md         (8373 B sammanfattning + forslag)
```

Forslag pa skript (G1, kraver Max godkanner):

```
Mall: scripts/skriv_rokror_388.py
UPDATE specs.rokror_diameter_mm = 150 + kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04 (stos enligt anvisning)'
Dry-run default; --apply --bekrafta 48 pa de 48 G1-produkterna.
G2/G3/G4: separat utredning per modell.
```

KARTLAGGNING

## JF — avslut

Status: OK.

STATUS.md + arkiv:

```
Senast uppdaterad: 2026-11-04 (session 391)
STATUS.md: 16406 B (under 20000)
Session 387 flyttad till docs/status_arkiv.md (overst)
tests/test_docs_storlek.py -> 5 passed in 0.11s
```

Commit + push main:

```
[main 687b428] docs(session391): kartlaggning stosmatt 68 Contura
 2 files changed, 17 insertions(+), 10 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   cc12ea1..687b428  main -> main
```

spegla_docs.py:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server (ingen startad i sessionen):

```
bash scripts/server.sh status -> stoppad
port 8000 fri
```

granska.py --session 391 --bas cc12ea16e741e8e9bac2cc42dca5f26b28e4bb12:

```
SKREV /Users/max/StartKlart/output/granskning/391.md
```

Fallna kommandon (ur output/granskning/391.md - alla ar iterationer under JE som sedan rattades):

```
2026-11-04T13:18:57Z  exit=1  ls output/kartlaggning_391/               (katalogen fanns inte innan mkdir -p)
2026-11-04T13:19:32Z  exit=1  python3 output/kartlaggning_391/select_68.py  (SQL referade dop_nummer och en_standard som kolumner; de bor i specs jsonb - rattat i samma skript, nast korning OK)
2026-11-04T13:23:00Z  exit=1  python3 (inline)                           (set andrade storlek i iteration - rattat)
2026-11-04T14:10:42Z  exit=1  git add ... output/... (output/ ar gitignored - stage utan output/ gick igenom)
```

VPS: ej kontrollerad (ingen deploy).

granska

## Forslag

1. Skriv skriptet `scripts/skriv_rokror_391.py` (kopia av `skriv_rokror_388.py`) som satter de 48 G1-raderna till `rokror_diameter_mm = 150` + kalla `Contura 2026-11-04 (stos enligt anvisning)`. Dry-run default, `--apply --bekrafta 48` kraver Max Godkanns.
2. Lagg till ny rad i `docs/ref/rokror_dop_tackning.md`: `Inlast i registret <datum> (session <NNN>): 48 Contura G1 (stos 150 mm i anvisning)` nar skrivningen genomforts.
3. De 10 G2-raderna behover egna skrivningar med varsin kalla (125/126/200). Lagg upp som separat session efter G1.
4. De 10 G4-raderna (kakelugnar/kassetter): utred om de ens behover `rokror_diameter_mm` i registret, eller om de ar dolda/undantagna i UI:t idag. Deras DoP delas pa seriens blad och de har ingen stos_ytterdiameter_mm.

HEAD lokalt: 687b428794367ad4ffee702db8a06385d9427f18
origin/main : 687b428794367ad4ffee702db8a06385d9427f18
VPS         : ej kontrollerad
