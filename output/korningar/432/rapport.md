# AVSLUTSRAPPORT — Session 432

## PJ — baslinje och kartläggning (BASLINJE)

Status: OK

Baslinje + HEAD-kontroll:

```
Already on 'main'
Already up to date.
8920bb277006572a1aa13b4dc4611a27fdb6df86
8920bb277006572a1aa13b4dc4611a27fdb6df86
BASLINJE anvander HEAD 8920bb277006572a1aa13b4dc4611a27fdb6df86
BASLINJE OK
```

`output/ko/434/KLAR` finns (sparrarna):

```
drwx------@   7 max  staff    224 Nov  6 21:58 .
drwxr-xr-x  321 max  staff  10272 Nov  6 22:26 ..
-rw-r--r--    1 max  staff    149 Nov  6 21:58 KLAR
-rw-------@   1 max  staff      0 Nov  6 21:30 KOR
-rw-r--r--    1 max  staff     37 Nov  6 21:31 PAGAR
```

Kartlagda ställen i eldstads- och rivningsflödet (PBL/PBF/4,5 m/allm.):

```
startklart/actions/__init__.py:57:            'Anmälan krävs enligt PBL 6 kap 5 § vid installation/'
startklart/actions/resolver.py:118:                '(PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked.'
startklart/actions/resolver.py:129:                '(PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked.'
startklart/routes/rivning.py:317:                    '(krav >= 4.5 m enligt PBL 9 kap 4a).' % avstand_vag
```

Rivningen använder lov-regel (`resolve_legal_type('rivning')` → anmalan/bygglov), så `pbf_6_1_anmalan_rivning` ska skapas enligt spec.

Inga tester läser den gamla felaktiga texten (`grep` i `tests/` på `PBL 6 kap 5|9 kap 4a|allmän väg` → inga träffar). Fallna kommandot `grep -l ... tests/` 2026-11-06T21:30:42Z (använde `-l` mot katalog utan `-r`) var en harmlös felanvändning, bytte till rätt syntax direkt efteråt.

## PK — register och kod (lagrum)

Status: OK

Tre nya facit-regler lagda i `data/regler/` och lästa:

```
plan- och byggförordningen 6 kap. 1 §
plan- och byggförordningen 6 kap. 1 §
PBL 9 kap. 34 § 4.5
```

Resolvern ger ny motivering med lagrumstext hämtad ur registret:

```
Anmälan krävs vid installation eller väsentlig ändring av eldstad enligt plan- och byggförordningen 6 kap. 1 §. Sotarbesiktning krävs innan slutbesked.

Anmälan krävs vid installation av eldstad med ny rökkanal enligt plan- och byggförordningen 6 kap. 1 §. Sotarbesiktning krävs innan slutbesked.

Rivningsanmälan krävs enligt plan- och byggförordningen 6 kap. 1 § utanför detaljplan om byggnaden krävde bygglov vid uppförandet. Handlingar: kontrollplan för rivning, materialinventering.
```

`data/regler/_sparrar/kanda_forekomster.json` regenererad (89 → 86 träffar) av ett engångsskript som skannar `startklart/` + `static/` med samma mönsterlista som `test_regelgaranti_434`.

## PL — tester, bilder och avslut (granska)

Status: OK

Nya `tests/test_lagrum_432.py` (8 tester) + berörda tester + regelgaranti/regelregister/frontend_kontrakt/docs_storlek, kört mot lokal server:

```
........................................................................ [ 50%]
......................................................................   [100%]
142 passed, 1 warning in 230.55s (0:03:50)
```

Fallet `python3 -m pytest tests/test_lagrum_432.py` 2026-11-06T21:40:51Z var 1 failed (grep i rivning.py:s källa krockade med ASCII-escape `gr\u00e4nsen` vs UTF-8 `gränsen`); fixat i testet, återkörning gav `8 passed in 0.36s`.

Bilder i `output/e2e_432/`:

```
       26613  eldstad_motivering_0160.png
       31263  rivning_varning_grans.png
```

Beskrivning av bilderna:
- `eldstad_motivering_0160.png`: resultatsidans motivering för eldstad i Täby (kod 0160). legal_type=anmalan. Texten: "Anmälan krävs vid installation eller väsentlig ändring av eldstad enligt plan- och byggförordningen 6 kap. 1 §. Sotarbesiktning krävs innan slutbesked."
- `rivning_varning_grans.png`: rivningens varning vid avstånd 3,2 m. Texten: "Avståndet till gränsen är 3.2 m (krav: minst 4,5 meter enligt PBL 9 kap. 34 §)." Under texten visas lagrum och gränsvärde ur registret (PBL 9 kap. 34 §, 4,5 m).

Commit + push:

```
fa11fe0 432: ratta lagrum i eldstad och rivning mot hamtad lagtext
To https://github.com/MaxWallin/StartKlart.git
   8920bb2..fa11fe0  main -> main
```

Spegla docs och granska:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
SKREV /Users/max/StartKlart/output/granskning/432.md
```

Server stoppad, gallra_lokalt kört:

```
stoppad
Antal: 0
Raderade: 0
```

granska

## Fallna kommandon

- 2026-11-06T21:30:42Z  exit=2  grep -l mot katalog utan `-r` — använde `grep` på `tests/` som dir, syntaxfel, återkörde korrekt direkt efteråt (inga träffar).
- 2026-11-06T21:40:51Z  exit=1  pytest test_lagrum_432.py — testet för rivning.py:s källa gjorde UTF-8-match mot ASCII-escapat `gr\u00e4nsen`; testet rättat samma session.

## HEAD

- HEAD lokalt: `fa11fe0328b99521f994ebff33150fb753915211`
- origin/main: `fa11fe0328b99521f994ebff33150fb753915211`
- VPS: ej kontrollerad

## Förslag

1. När nästa regel ska läggas till i `data/regler/`, inför ett `data/regler/_lagrumstyper.json` som listar vilka regel-id som motsvarar vilken sorts beslut (anmälan/bygglov/lovfritt). I dag känner resolvern manuellt till `pbf_6_1_anmalan_eldstad`; en indirektion skulle göra att nytt lagrum i register syns direkt i kod utan ny hårdkoppling.
2. Flytta de lagrum som fortfarande är fel (PBL 9 kap 2 § för utanpåliggande skorsten i resolver.py:116, PBL 9 kap 15 § 3 är rätt) till register i en kommande session — spec avgränsade den här sessionen till eldstads- och rivningsflödets tre helt felaktiga lagrum, men punkt #4 i 431 ligger kvar och syns för kund när utanpåliggande skorsten väljs.
3. Spär att `scripts/e2e_201.py:69` (speglar den gamla eldstadsreason-texten enligt 431 nr 8) kan plocka den ur `pbf_6_1_anmalan_eldstad` i registret i stället för att hårdkoda strängen i skriptet.
