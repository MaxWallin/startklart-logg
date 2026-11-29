# Granskning session 408

Bas: 26f04e809f36f6a8d5ccc7a212e5c9d6756830c4
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 7353fdfd92d467227be22f7accfd5bd3ab283d50

Commits sedan 26f04e809f36f6a8d5ccc7a212e5c9d6756830c4:
```
7353fdf docs: uppdatera CLAUDE.md och STATUS.md
```

Diff --stat 26f04e809f36f6a8d5ccc7a212e5c9d6756830c4..HEAD:
```
 STATUS.md                                     |  20 +--
 docs/status_arkiv.md                          |   8 +
 startklart/generators/fasadritning.py         |  98 +++++++++++-
 startklart/generators/kontrollplan_eldstad.py |  15 +-
 startklart/routes/eldstad.py                  |  30 +++-
 static/index.html                             |   5 +-
 static/js/eldstad.js                          |  66 +++++++-
 tests/test_fasad_nvi3000_408.py               | 215 ++++++++++++++++++++++++++
 tests/test_kontrollplan_facit_406.py          |  27 ++++
 9 files changed, 445 insertions(+), 39 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_fasad_nvi3000_408.py
```

## FALLNA KOMMANDON
- 2026-11-05T17:01:16Z  exit=1
  cmd: python3 -m pytest tests/test_fasad_nvi3000_408.py -q
  sista: 4 failed, 15 passed, 1 warning in 7.40s
- 2026-11-05T17:01:55Z  exit=1
  cmd: python3 -m pytest tests/test_fasad_nvi3000_408.py -q
  sista: 4 failed, 15 passed, 1 warning in 7.22s
- 2026-11-05T17:03:33Z  exit=1
  cmd: python3 -m pytest tests/test_fasad_nvi3000_408.py -q
  sista: 2 failed, 17 passed, 1 warning in 7.11s
- 2026-11-05T17:09:45Z  exit=2
  cmd: python3 /Users/max/StartKlart/output/e2e_408/kor_eldstad_rutt.py
  sista: body: {"detail":"Placeringen ligger utanför byggnaden"}
- 2026-11-05T17:11:12Z  exit=1
  cmd: python3 /Users/max/StartKlart/output/e2e_408/screenshots_fasadsteg.py
  sista:   - navigating to "http://localhost:8000/", waiting until "networkidle"
- 2026-11-05T17:17:37Z  exit=1
  cmd: git add STATUS.md docs/status_arkiv.md startklart/generators/fasadritning.py startklart/generators/kontrollplan_eldstad.py startklart/routes/eldstad.py static/index.html static/js/eldstad.js tests/test_kontrollplan_facit_406.py tests/test_fasad_nvi3000_408.py output/e2e_408/
  sista: hint: "git config advice.addIgnoredFile false"

Totalt per kommando (korningar/fallna):
- 4 korningar, 3 fallna: python3 -m pytest tests/test_fasad_nvi3000_408.py -q
- 3 korningar, 1 fallna: python3 /Users/max/StartKlart/output/e2e_408/kor_eldstad_rutt.py
- 2 korningar, 1 fallna: python3 /Users/max/StartKlart/output/e2e_408/screenshots_fasadsteg.py
- 1 korningar, 1 fallna: git add STATUS.md docs/status_arkiv.md startklart/generators/fasadritning.py startklart/generators/kontrollplan_eldstad.py startklart/routes/eldstad.py static/index.html static/js/eldstad.js tests/test_kontrollplan_facit_406.py tests/test_fasad_nvi3000_408.py output/e2e_408/

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-11-05T16:59:34Z  43 passed in 4.85s
- 2026-11-05T16:59:46Z  81 passed, 5 skipped, 6 warnings in 26.62s
- 2026-11-05T17:00:21Z  16 passed, 6 skipped, 6 warnings in 7.18s
- 2026-11-05T17:01:16Z  4 failed, 15 passed, 1 warning in 7.40s
- 2026-11-05T17:01:55Z  4 failed, 15 passed, 1 warning in 7.22s
- 2026-11-05T17:03:33Z  2 failed, 17 passed, 1 warning in 7.11s
- 2026-11-05T17:04:13Z  19 passed, 1 warning in 6.94s
- 2026-11-05T17:04:46Z  5 passed, 5 warnings in 1.29s
- 2026-11-05T17:08:00Z  185 passed, 6 warnings in 192.34s (0:03:12)
- 2026-11-05T17:09:04Z  185 passed, 6 warnings in 192.34s (0:03:12)
- 2026-11-05T17:17:16Z  5 passed in 0.18s

## SKIPPADE
- 2026-11-05T16:59:34Z  0 skipped
- 2026-11-05T16:59:46Z  5 skipped
- 2026-11-05T17:00:21Z  6 skipped
- 2026-11-05T17:01:16Z  0 skipped
- 2026-11-05T17:01:55Z  0 skipped
- 2026-11-05T17:03:33Z  0 skipped
- 2026-11-05T17:04:13Z  0 skipped
- 2026-11-05T17:04:46Z  0 skipped
- 2026-11-05T17:08:00Z  0 skipped
- 2026-11-05T17:09:04Z  0 skipped
- 2026-11-05T17:17:16Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
(inga trafftecken)

## KORMAPPAR

### output/e2e_408

#### output/e2e_408
```
       15422  1_Situationsplan.pdf
       11872  2_Planritning.pdf
       15555  3_Fasadritning.pdf
      568822  4_Prestandadeklaration_eldstad.pdf
        4743  5_Kontrollplan.pdf
       72919  fasadritning.png
      106627  fasadsteg_dator.png
       53561  fasadsteg_iphone.png
      178170  kontrollplan.png
        2906  kor_eldstad_rutt.py
       50131  kundguide.pdf
        3103  meta_resp.json
        1957  screenshots_fasadsteg.py
```

**kundguide.pdf**
```
Antal sidor: 1
StartKlart
Så lämnar du in din anmälan
Anmälan om eldstad / rökkanal  ·  Täby kommun  ·  Lahall 12:9
Tar cirka 10–15 minuter
Du behöver BankID
5 filer att ladda upp
Det här har du fått i mejlet
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
Frågor? Kontakta din montör
Test
AVX Test
070-0000000
test@example.com
Öppna e-tjänsten och logga in
Enklast
på
en
dator,
eftersom
filerna
ska
laddas
upp.
Logga
in
med
BankID.
Öppna e-tjänsten  ·  service.taby.se
Skanna med mobilen
Välj fastighet
Din
fastighet
visas
automatiskt
när
du
loggat
in.
Klicka
Nästa.
Peka ut byggnad på kartan
Peka
ut
byggnaden/området
på
kartan.
Klicka
Nästa.
Välj åtgärd
Välj
Eldstad
i
listan.
Klicka
Nästa.
Fyll i uppgifter
Fyll
i
följande
värden
i
formuläret:
Fråga i e-tjänsten
Skriv så här
Märke och modell på eldstaden eller rökkanalen
Contura 510 Style
Vikt på eldstaden
150 kg
Vem eller vilket företag som utför installationen
AVX Test (Test)
Om det finns några tilluftsintag på grannhus som kan störas av
röken
Nej – ingen bostadsbyggnad inom 10 m enligt Lantmäteriets
byggnadsdata (beräknat avstånd 11,5 m)
Påverkas fasad av installationen eller ändringen?
Nej
Ladda upp handlingar
Ladda
upp
filerna
i
rätt
bilagefält
i
e-tjänsten:
Fält i e-tjänsten
Fil från mejlet
Situationsplan
1_Situationsplan.pdf
Planritning
2_Planritning.pdf
Fasadritning
3_Fasadritning.pdf
Övriga filtyper
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
Sökanderoll
Välj
Privatperson
när
frågan
dyker
upp.
Kontrollera
e-post
och
telefon
och
klicka
Nästa.
Granska och skicka in
Kontrollera
uppgifterna
och
klicka
Skicka
in
.
Du
får
en
bekräftelse
via
e-post
från
kommunen.
1
2
3
4
5
6
7
8
Bra att veta
Installationen får inte börja förrän kommunen har gett startbesked. Skicka startbeskedet vidare till din montör.
Kommunen ska ge besked inom fyra veckor från att anmälan är komplett, och tar ut en avgift enligt sin taxa.
Elda inte förrän du har fått slutbesked.
Vad händer sen?
Anmälan inlämnad
2
Startbesked
3
Montören installerar
4
Sotaren besiktar
5
Slutbesked
Guiden är ett hjälpmedel från StartKlart. Kommunernas e-tjänster kan ändras — StartKlart garanterar inte att e-tjänsten ser ut exakt så här.
Sida 1 av 1
```
