# AVSLUTSRAPPORT — Session 154

Kundguiden rättad efter kartläggningen av e-tjänsterna 2026-10-15 för 0188, 0115, 0117, 0162. 0160 oförändrad. Beslut `Annan byggnad` för fritidshus i Danderyd ur Max 18:00.

## AT1 — baslinje
Status: OK

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean

$ bash scripts/k.sh git log --oneline -3
dc31a13 docs: uppdatera CLAUDE.md och STATUS.md
06def7b fix(session153): tillstand som lackte till test_a7 i hela sviten
6b299fb docs: uppdatera CLAUDE.md och STATUS.md

$ bash scripts/k.sh python3 scripts/baslinje.py --head dc31a13
BASLINJE OK

$ bash scripts/k.sh ls output/e2e_154/fore/
0115_kundflode_0.pdf
0115_kundflode_0.txt
0115_kundflode_1.pdf
0115_kundflode_1.txt
0117_kundflode_0.pdf
0117_kundflode_0.txt
0117_kundflode_1.pdf
0117_kundflode_1.txt
0162_kundflode_0.pdf
0162_kundflode_0.txt
0162_kundflode_1.pdf
0162_kundflode_1.txt
0188_kundflode_0.pdf
0188_kundflode_0.txt
0188_kundflode_1.pdf
0188_kundflode_1.txt
```

Fyra kommuner i bada floden (KUNDFLODE=0 och KUNDFLODE=1) sparade till `output/e2e_154/fore/` via `scripts/baslinje_154.py`.

## AT2 — gemensamt Uppgifter om sökande (Fakturamottagare + Medsökande)
Status: OK

`startklart/mejl/innehall.py:sokanderoll_steg` for 0115/0117/0162/0188:

```
V\u00e4lj <b>Privatperson</b>. Fyll i/kontrollera dina uppgifter. V\u00e4lj <b>Samma person och adress som ovan</b> under <b>Fakturamottagare</b> och <b>Nej</b> under <b>Meds\u00f6kande</b>. Klicka N\u00e4sta.
```

0160 orört:

```
V\u00e4lj <b>Privatperson</b> n\u00e4r fr\u00e5gan dyker upp. Kontrollera e-post och telefon och klicka N\u00e4sta.
```

Verifierat via test:

```
$ bash scripts/k.sh python3 -m pytest tests/test_kundguide_154.py::test_sokanderoll_har_fakturamottagare_och_medsokande tests/test_kundguide_154.py::test_0160_sokanderoll_oandrad -q
.....                                                                    [100%]
5 passed in 0.11s
```

## AT3 — per kommun
Status: OK

**0117 Österåker:**
- `_frivilligtlov_rubrik('0117')`-steget: `V\u00e4lj alternativet <b>Lov- eller anm\u00e4lningspliktig \u00e5tg\u00e4rd</b>. Klicka N\u00e4sta.` (var gissningstext `kräver lov eller anmälan`).
- `Sök fastighet` kompletterat med `Information om fastigheten: kryssa adressen och klicka p\u00e5 huset i kartan (eller kryssa Jag har inte m\u00f6jlighet att ange punkt i kartan)` ur kartläggningen.
- `startklart/routes/eldstad.py` hoppar över `byggnadstyp`-raden när `'byggnadstyp' not in _em` — tabellen `Fyll i uppgifter` för 0117 saknar nu `Byggnadstyp`.

**0115 Vallentuna:**
- `Sök fastighet` nämner `(om fastigheten finns tv\u00e5 g\u00e5nger, v\u00e4lj den f\u00f6rsta)` + `Information om fastigheten: kontrollera adressen, peka ut byggnaden p\u00e5 kartan om ingen punkt \u00e4r vald`.

**0162 Danderyd:**
- `Typ av ansökan/anmälan`-steget: `V\u00e4lj alternativet <b>Lov- eller anm\u00e4lningspliktig \u00e5tg\u00e4rd</b>`.
- `Sök fastighet` beskriver autocomplete: `v\u00e4lj din fastighet i listan n\u00e4r f\u00f6rslagen visas` (tidigare antog ingen autocomplete).
- `startklart/data/byggr/0162.json:byggnadstyp.alternativ.fritidshus = 'Annan byggnad'` — Max beslut 2026-10-15 18:00.
- Tabellen `Fyll i uppgifter` visar enbart 4 fält Danderyd faktiskt frågar efter: `Vad vill du g\u00f6ra?`, `Byggnadstyp`, `P\u00e5verkas fasad?`, `Tilluftsintag p\u00e5 grannhus`.

**0188 Norrtälje:**
- `Sök fastighet` kompletterat med `P\u00e5 n\u00e4sta sida, Information om fastigheten: kryssa fastighetens adress`.
- `startklart/data/byggr/0188.json:etjanst_falt.eldstadstyp` ny med sju alternativ (bastukamin, braskamin, kassett_i_befintlig_oppen_spis, kalekugn, vedspis_koksspis, varmepanna, oppen_spis).
- `routes/eldstad.py` bygger ny tabellrad `Vilken typ av eldstad eller r\u00f6kkanal g\u00e4ller anm\u00e4lan?` med `Kryssa <etikett>` eller `Kryssa den typ som st\u00e4mmer, t.ex. Braskamin` när ingen koppling finns.

Skaländring (enligt spec AT3): `startklart/generators/kundguide_layout.py:_MINSTA_SKALA_EFTER = 0.72` (var 0.78) — behövs för att 0188 och 0117 ska rymmas på 1 sida efter tilläggen.

Diff-exempel 0117 KUNDFLODE=1:

```
$ bash scripts/k.sh diff -u output/e2e_154/fore/0117_kundflode_1.txt output/e2e_154/efter/0117_kundflode_1.txt | head -15
--- output/e2e_154/fore/0117_kundflode_1.txt	2026-10-15 17:20:43
+++ output/e2e_154/efter/0117_kundflode_1.txt	2026-10-15 17:22:31
@@ -26,16 +26,12 @@
 Skanna med mobilen
 Typ ansökan/anmälan
 Välj
-det
-alternativ
-som
-gäller
-åtgärd
-som
-kräver
-lov
+alternativet
+Lov-
 eller
-anmälan.
+anmälningspliktig
+åtgärd
+.
```

## AT4 — tester
Status: AVVIKELSE

Nya tester: `tests/test_kundguide_154.py` (20 tester, alla PASS).

```
$ bash scripts/k.sh python3 -m pytest tests/test_kundguide_154.py -q
....................                                                     [100%]
20 passed in 1.59s
```

**AVVIKELSE 1 — `tests/test_kundflode_installator.py::test_aq_sidantal_0162_tva_sidor`.** Före: `assert len(PdfReader(path).pages) == 2` (session 151). Efter: 0162 ryms på 1 sida eftersom tabellen `Fyll i uppgifter` enbart listar fält Danderyds e-tjänst faktiskt frågar efter (`atgard`, `byggnadstyp`, `fasad_paverkas`, `tilluftsintag`). Källa: `output/spec/kartlaggning_0162_2026-10-15.md` ("Inga fält för märke/modell, vikt, installatör, konstruktion, förbränningsluft."). Testet orört enligt spec; chatten beslutar.

Fallna körningar under sessionen (ur granska.py):

```
2026-10-15T15:22:36Z
2026-10-15T15:22:53Z
2026-10-15T15:22:56Z
2026-10-15T15:23:04Z
2026-10-15T15:23:08Z
2026-10-15T15:23:17Z
2026-10-15T15:23:48Z
2026-10-15T15:24:33Z
2026-10-15T15:25:20Z
2026-10-15T15:25:48Z
2026-10-15T15:26:28Z
2026-10-15T15:26:58Z
2026-10-15T15:27:37Z
2026-10-15T15:38:34Z
2026-10-15T15:40:21Z
2026-10-15T16:09:02Z
2026-10-15T16:20:02Z
2026-10-15T16:32:57Z
```

Flertalet är `diff -u fore efter`-körningar som returnerar exit=1 när diffen är tom-ej (väntat). Två är `pytest` som visade AVVIKELSE innan testerna justerats, en är ett sökt exit-pattern (16:09:02 = temporärt test av testerna, redan omjusterat i senare körning).

## AT5 — riktig körning
Status: OK

Server med `KUNDFLODE=1`.

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1
SERVER OK

$ bash scripts/k.sh python3 scripts/e2e_154.py
OK 0188
OK 0115
OK 0117
OK 0162

$ bash scripts/k.sh python3 -c "from pypdf import PdfReader; [print(k, 'sidor=', len(PdfReader('output/e2e_154/'+k+'/kundguide.pdf').pages)) for k in ('0188','0115','0117','0162')]"
0188 sidor= 1
0115 sidor= 1
0117 sidor= 1
0162 sidor= 1
```

Bildbeskrivning (Read av `output/e2e_154/<kod>/kundguide.png`):
- **0188 Norrtälje** (1 sida): 8 steg (Öppna, Typ av ansökan, Sök fastighet med Information om fastigheten-mening, Vad ska du göra?, Fyll i uppgifter, Ladda upp handlingar, Sökanderoll och dina uppgifter, Granska). Tabellen `Fyll i uppgifter` har ny rad `Vilken typ av eldstad eller r\u00f6kkanal g\u00e4ller anm\u00e4lan?` med värde `Kryssa den typ som st\u00e4mmer, t.ex. Braskamin`. Sökanderoll-texten innehåller `Fakturamottagare` + `Meds\u00f6kande`.
- **0115 Vallentuna** (1 sida): 7 steg. Sök fastighet-texten nämner `(om fastigheten finns tv\u00e5 g\u00e5nger, v\u00e4lj den f\u00f6rsta)` + `Information om fastigheten: kontrollera adressen, peka ut byggnaden p\u00e5 kartan om ingen punkt \u00e4r vald`. Sökanderoll-texten innehåller Fakturamottagare + Medsökande.
- **0117 Österåker** (1 sida): 8 steg. Typ ansökan/anmälan-steget skriver `V\u00e4lj alternativet Lov- eller anm\u00e4lningspliktig \u00e5tg\u00e4rd`. Sök fastighet beskriver kartan + `Jag har inte m\u00f6jlighet att ange punkt i kartan`. Tabellen saknar `Byggnadstyp` (Österåker frågar inte). Sökanderoll-texten innehåller Fakturamottagare + Medsökande.
- **0162 Danderyd** (1 sida): 9 steg inkl. Observera om situationsplan. Typ av ansökan/anmälan-steget skriver `V\u00e4lj alternativet Lov- eller anm\u00e4lningspliktig \u00e5tg\u00e4rd`. Sök fastighet nämner autocomplete. Tabellen `Fyll i uppgifter` visar enbart 4 rader (Vad vill du göra?, Byggnadstyp, Påverkas fasad?, Tilluftsintag på grannhus) — inte märke/modell, vikt, konstruktion, installator, förbränningsluft. Sökanderoll-texten innehåller Fakturamottagare + Medsökande.

Diff fore vs efter (0188 KUNDFLODE=1, auszuzug):

```
+Vilken typ av eldstad eller rökkanal gäller anmälan?
+Kryssa den typ som stämmer, t.ex. Braskamin
...
+Fyll
+i/kontrollera
+dina
+uppgifter.
+Välj
+Samma
+person
+och
+adress
+som
+ovan
+under
+Fakturamottagare
+och
+Nej
+under
+Medsökande
```

```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

## AT6 — svit, dokument, avslut
Status: AVVIKELSE

Server i standardmiljö.

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh python3 -m pytest tests/ -q 2>&1 | tail -3
FAILED tests/test_kundflode_installator.py::test_aq_sidantal_0162_tva_sidor
1 failed, 2158 passed, 1 skipped, 54 warnings in 752.29s (0:12:32)
```

Fallet testet = AVVIKELSE i AT4.

```
$ bash scripts/k.sh grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log
0

$ bash scripts/k.sh python3 scripts/pilotklart.py 2>&1 | tail -2
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt

$ bash scripts/k.sh python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ bash scripts/k.sh python3 scripts/kontrollera_integritet.py 2>&1 | tail -1
RESULTAT: OK

$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Dokument: STATUS.md (session 154 överst, session 151 → arkiv, raden `Alternativens namn ... är inte kartlagda` uppdaterad med hänvisning till kartläggningsfilerna), `docs/ref/kommuner_byggr.md`, `docs/ref/tester.md`, `docs/ref/eldstad_mejl.md`, `docs/status_arkiv.md`.

```
$ bash scripts/k.sh git commit -m "fix(session154): kundguiden efter kartlaggning av e-tjansterna"
[main c574741] fix(session154): kundguiden efter kartlaggning av e-tjansterna
 8 files changed, 606 insertions(+), 23 deletions(-)
 create mode 100644 scripts/baslinje_154.py
 create mode 100644 scripts/e2e_154.py
 create mode 100644 tests/test_kundguide_154.py

$ bash scripts/k.sh git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 11fc51f] docs: uppdatera CLAUDE.md och STATUS.md
 5 files changed, 41 insertions(+), 24 deletions(-)

$ bash scripts/k.sh git push
To https://github.com/MaxWallin/StartKlart.git
   dc31a13..11fc51f  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 28 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 154 --bas dc31a13
SKREV /Users/max/StartKlart/output/granskning/154.md
```

## Förslag

1. **Avgör om `test_aq_sidantal_0162_tva_sidor` ska uppdateras** till `<= 2` (eller `== 1`) eftersom 0162 numera inte behöver 2 sidor med kartläggningens filtrerade tabell. Alternativ: lägg till en skip-markör med motivering (kartläggning 2026-10-15). Nytta: hela sviten blir grön. Risk: om framtida tillägg gör guiden 2 sidor igen förlorar vi warning-signal.
2. **Dokumentera `_MINSTA_SKALA_EFTER = 0.72` i CLAUDE.md eller docs/ref/frontend.md** så framtida ändringar vet att skalan sänkts för session 154-tilläggen. Nytta: färre överraskningar nästa gång guiden växer. Risk: kommentar i koden räcker och är synlig där det används.
3. **Kartlägg sidan Sökanderoll (DinaUppgifter) i 0188, 0117, 0162** på nästa Max-BankID-session (de kommer in på steg 73%/steg 28/71%). Alternativens namn på `Fakturamottagare` och `Medsökande` är nu kartlagda, men själva fältnamnen på personuppgifterna (Projektnummer/Fakturamärkning/Peppol-ID etc.) varierar mellan kommunerna och är inte lagda i `startklart/data/byggr/<kod>.json:etjanst_falt`. Nytta: ännu säkrare guide. Risk: kräver BankID-session + ingen känslig data får sparas.

HEAD lokalt: `11fc51f` docs: uppdatera CLAUDE.md och STATUS.md
origin/main: `11fc51f`
VPS: `806185e` (session 148, oförändrad — ingen deploy i session 154 enligt spec)
