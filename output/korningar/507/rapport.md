# AVSLUTSRAPPORT session 507 — Fyra NVI som kandidat

Spec: `output/spec/507_deploy_data_nvi_kandidat4.md` (2660 B, verifierad).
Rapportrad: AAG, AAH, AAI.

## AAG — baslinje, skript, torrkorning — Status: OK

Nyckelord: BASLINJE.

git switch/pull + HEAD:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
514b0ce586c880da569b0f01a213f17ee04e367a   (HEAD)
514b0ce586c880da569b0f01a213f17ee04e367a   (origin/main)
```

SELECT alla skorstensrader NVI/Premodul/Schiedel sparade till `output/korningar/507/fore.json` (23 rader). De 4 nya modellerna finns inte i produkt:
```
rows=23
NVI | NVI 3000 T450 | verifierad
NVI | NVI 3000 T450 Combi | verifierad
Premodul | 130 | verifierad
Premodul | 150 | verifierad
Premodul | 200 | verifierad
Schiedel | PERMETER 25 DN (80-300) Bet.1 | kandidat
Schiedel | PERMETER 25 DN (80-300) Bet.2 | kandidat
Schiedel | PERMETER 25 DN (80-300) Bet.3 | kandidat
Schiedel | PERMETER 25 DN (80-300) Bet.4 | kandidat
Schiedel | PERMETER 25 DN (80-300) Bet.6 | kandidat
Schiedel | PERMETER 25 DN (80-300) Bet.7 | kandidat
Schiedel | PERMETER 25 DN (80-700) Bet.5 | kandidat
Schiedel | PERMETER SMOOTH 130 | verifierad
Schiedel | PERMETER SMOOTH 150 | verifierad
Schiedel | PERMETER SMOOTH 160 | verifierad
Schiedel | PERMETER SMOOTH 180 | verifierad
Schiedel | PERMETER SMOOTH 200 | verifierad
Schiedel | PERMETER SMOOTH AIR 120 | kandidat
Schiedel | PERMETER SMOOTH AIR 130 | kandidat
Schiedel | PERMETER SMOOTH AIR 150 | kandidat
Schiedel | PERMETER SMOOTH AIR 160 | kandidat
Schiedel | PERMETER SMOOTH AIR 180 | kandidat
Schiedel | PERMETER SMOOTH AIR 200 | kandidat
```

Nytt skript `scripts/nvi_kandidat_507.py` laser `output/dop/dryrun_502.csv` och bygger exakt 4 kandidat-rader. Nytt test `tests/test_nvi_kandidat_507.py` (13 fall, ingen Neon-kontakt). Dry-run: 4 rader identiska med csv:n.

Kundfloedets skorstenslista NVI (filtret `status='verifierad' AND NOT (specs ? 'dold')` i `startklart/routes/produkter.py:174`):
```
NVI 3000 T450 | EN 1856-1:2009
NVI 3000 T450 Combi | EN 1856-1:2009
Totalt modeller NVI i kundfloedet: 2
KANDIDAT I LISTAN? NVI 2000 T450 -> False
KANDIDAT I LISTAN? NVI 2000 T450 Combi -> False
KANDIDAT I LISTAN? NVI 2000 T600 -> False
KANDIDAT I LISTAN? Bastu 3000 -> False
```

Testkorning (nytt + test_skriv_dop_489 + test_docs_storlek):
```
============================== 32 passed in 0.40s ==============================
```

Dry-run slutrader:
```
SUMMA = 4
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 4)
```

## AAH — skrivning och kontroll — Status: OK

Nyckelord: kandidat.

Kommandot ur prompten, ordagrant, kort:
```
$ bash scripts/k.sh python3 scripts/nvi_kandidat_507.py --apply --bekrafta 4
```

Skript-slutrader:
```
inforde id=5ee195b4-ff8e-4253-8856-a5e3e6ecac60 modell=NVI 2000 T450
inforde id=539c9621-f2f1-4fa0-87b1-55e6e6ac654c modell=NVI 2000 T450 Combi
inforde id=43cf4789-c9f2-4315-a86d-3eb4c77916a4 modell=NVI 2000 T600
inforde id=08888f65-9106-45ce-a9be-7da03f2c4a77 modell=Bastu 3000
skrivna=4
```

SELECT efterat + diff mot `fore.json`:
```
fore=23 efter=27
NYA rader (efter \ fore): 4
   NVI | Bastu 3000 | kandidat
   NVI | NVI 2000 T450 | kandidat
   NVI | NVI 2000 T450 Combi | kandidat
   NVI | NVI 2000 T600 | kandidat
BORTTAGNA rader (fore \ efter): 0
ANDRADE rader (diff pa befintliga): 0
```

`python3 scripts/kontrollera_integritet.py` (3 FEL — 1 nytt/forvantat, 2 gamla):
```
Produkter i DB: 297
Dokument i DB: 296

FEL: 4 produkter utan dokument: ['NVI 2000 T450', 'NVI 2000 T450 Combi', 'NVI 2000 T600', 'Bastu 3000']
OK : 296 dokumentrader - alla har R2-objekt
OK : 212 R2-objekt - alla har dokumentrad
OK : 296 dokument - sha256 stammer
OK : 280 verifierade produkter - alla obligatoriska falt finns
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 297 produktrader klarar validate_produktdata
OK : Inga dop_nummer-kollisioner pa samma produkt-nyckel
OK : Alla verifierade produkter har verifierad_av
OK : Ingen rad har rokror_diameter_mm harroer fran ytterdiameter
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 T450 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 T450 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
RESULTAT: 3 FEL
```

Kommentar: det enda nya FEL:et (4 produkter utan dokument) ar forvantat per spec — DoP:erna i dryrun_502 ar helsids-skarmbilder ur InDesign-visaren, ingen PDF, ingen R2, inga dokument-rader. De 2 gamla FEL:en (AIR-omvardering + NVI 3000 parser-skillnad) fanns i baslinjen.

Kundfloedet efter skrivning (fortsatt exkluderar alla 4 kandidat):
```
NVI i kundfloedet efter skrivning: 2
  NVI 3000 T450 | EN 1856-1:2009
  NVI 3000 T450 Combi | EN 1856-1:2009
KANDIDAT I LISTAN? NVI 2000 T450 -> False
KANDIDAT I LISTAN? NVI 2000 T450 Combi -> False
KANDIDAT I LISTAN? NVI 2000 T600 -> False
KANDIDAT I LISTAN? Bastu 3000 -> False
```

omvardera_status.py: KORS INTE (per spec).

## AAI — avslut — Status: OK

Nyckelord: granska.

docs/ref/rokror_dop_tackning.md fick raden:
```
Inlast 2026-11-12 (session 507): NVI 2000 T450, T450 Combi, T600, Bastu 3000 som kandidat (DoP ur visaren, ingen innerdiameter), Max 2026-11-12
```

STATUS.md: `## Session 507 (2026-11-12) — Fyra NVI som kandidat` lagt overst, `Senast uppdaterad: 2026-11-12 (session 507)`. Session 506 flyttad till `docs/status_arkiv.md`. Storlekar:
```
   14693 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

test_docs_storlek + test_nvi_kandidat_507 slutrad:
```
============================== 18 passed in 0.24s ==============================
```

Commit + push:
```
[main 515aed6] 507: fyra NVI-skorstenar ur dryrun_502 som kandidat
 5 files changed, 431 insertions(+), 8 deletions(-)
 create mode 100644 scripts/nvi_kandidat_507.py
 create mode 100644 tests/test_nvi_kandidat_507.py

To https://github.com/MaxWallin/StartKlart.git
   514b0ce..515aed6  main -> main
```

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

granska.py --session 507 --bas 514b0ce586c880da569b0f01a213f17ee04e367a:
```
SKREV /Users/max/StartKlart/output/granskning/507.md
```

## Forslag

- Nagon av NVI:s fyra DoP:er behover en riktig PDF (eller skarp godkannande fran NVI) innan de kan ga fran kandidat till verifierad. Det kraver dessutom innerdiameter per modell, en flagga `samma_dop_nr` for NVI 2000 T450 + Combi (DELAD DOPSE-T450-CPR-265403), och Max-godkannande av modellnamnet `Bastu 3000` vs DoP-rubriken `NVI 3000`.
- Kontrollera_integritet flaggar `4 produkter utan dokument`. Det ar ett permanent FEL tills DoP-PDF:erna finns. En varning i stallet for FEL skulle beskriva situationen battre for kandidat-rader utan ladat DoP; i dag hoger integritetsrapporten "3 FEL" men inget behover rattas.

## HEAD

- Lokalt: `515aed658a33690956bde286f4cbc5d9fe2560f7`
- origin/main: `515aed658a33690956bde286f4cbc5d9fe2560f7`
- VPS: ej kontrollerad (ingen koddeploy).
