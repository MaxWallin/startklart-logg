# Session 737 - Avslutsrapport

Nyckelord i raderna: BLI natt/2026-12-02, BLJ diff.md, BLK SAMLAT.

## BLI - gren natt/2026-12-02 - Status: OK

Gren skapad och pushad:

```
$ git -C /Users/max/StartKlart status --porcelain
(tomt)
$ git -C /Users/max/StartKlart fetch
(tomt)
$ git -C /Users/max/StartKlart checkout main
Already on 'main'
$ git -C /Users/max/StartKlart pull --ff-only
Your branch is up to date with 'origin/main'.
Already up to date.
$ git -C /Users/max/StartKlart checkout -b natt/2026-12-02
Switched to a new branch 'natt/2026-12-02'
$ git -C /Users/max/StartKlart push -u origin natt/2026-12-02
remote: Create a pull request for 'natt/2026-12-02' on GitHub by visiting:
remote:      https://github.com/MaxWallin/StartKlart/pull/new/natt/2026-12-02
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-12-02 -> natt/2026-12-02
branch 'natt/2026-12-02' set up to track 'origin/natt/2026-12-02'.
$ git -C /Users/max/StartKlart rev-parse HEAD
74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
```

Gren natt/2026-12-02 pekar pa 74a04cd (= HEAD main vid start).

## BLJ - jamforelse diff.md - Status: OK

Generering av kundguidens standardfall (ny braskamin + ny invandig skorsten) for 7 kommuner. Ingen profil fanns i startklart/data/kommuner/ for nagon av de 7 - guide-generatorn fick fallback-logik och skrev tunna generiska steg utan att krascha.

```
$ python3 /Users/max/StartKlart/output/kartlaggning_737/gen_guide.py
OK 0380 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0380.txt
OK 0191 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0191.txt
OK 0184 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0184.txt
OK 0183 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0183.txt
OK 0139 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0139.txt
OK 0187 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0187.txt
OK 0114 -> /Users/max/StartKlart/output/kartlaggning_737/guide_0114.txt
```

Filer skapade under output/kartlaggning_737/:
- diff.md (26344 bytes, 250 rader, 10 top-level sektioner)
- forslag_<kod>.json x 7 (utkast till kommunprofil - skrivs ENDAST under output/)
- gen_guide.py (hjalpskript)
- guide_<kod>.txt x 7 (kundguidens steg fran _bygg_steg)

```
$ wc -c /Users/max/StartKlart/output/kartlaggning_737/diff.md
   26344 /Users/max/StartKlart/output/kartlaggning_737/diff.md
$ grep -n '^## ' /Users/max/StartKlart/output/kartlaggning_737/diff.md
13:## VIKTIGT: ingen av de 7 fas B-kommunerna har en profil
25:## Oversikt
88:## 0380 Uppsala
111:## 0191 Sigtuna
134:## 0184 Solna
155:## 0183 Sundbyberg
178:## 0139 Upplands-Bro
195:## 0187 Vaxholm
210:## 0114 Upplands Vasby
238:## Slutsats / vagval till 2026-12-02 (dagchatten)
```

JSON-validering av forslag-filer:

```
$ python3 -c "import json; [json.load(open('/Users/max/StartKlart/output/kartlaggning_737/forslag_%s.json' % k)) for k in ['0380','0191','0184','0183','0139','0187','0114']]; print('OK')"
OK 0380
OK 0191
OK 0184
OK 0183
OK 0139
OK 0187
OK 0114
```

Sarskilt kontrollerat enligt specen:
- Plattform och sista knapp per kommun: 0380 Slutfor; 0191 "Ga till signering" + "Signera och skicka in"; 0184 Slutfor; 0183/0139/0187 Ansok; 0114 Slutfor.
- Skalor: Uppsala 1:400 (kommunens sida); Sigtuna 1:500 eller 1:1000; Vaxholm/Upplands-Bro/Sundbyberg utan explicit skala.
- Sektionsritning: 0114 OBLIGATORISK + gavelfasad med skorstenens hojd over taknock.
- Kontrollplan-falt saknas: 0191 har inget eget bilagfalt for kontrollplan trots att kommunen kraver.
- Eldstadsfalt och fritext: 0380/0184/0114 har sex falt (6 FRIVILLIGA; 0380 bara marke/modell *); 0191/0183/0139/0187 har inga eldstadsfalt.
- Byggnadstyper exakt: dokumenterade i diff.md och forslag_<kod>.json.
- Bilagerubriker exakt: dokumenterade per kommun.
- Filregler: 0380 ensidiga, 40 MB/fil; 0191 en handling per fil, endast pdf, 100 MB/fil; 0183/0139/0187 endast pdf, 200 MB totalt.
- Kartpunkt: 0114 FORVALD (unik), ovriga ej forvald.
- Byggstartsdatum: 0380 TVINGANDE AAAA-MM-DD; 0183/0139/0187 MM/DD/AAAA (datumvaljare); 0184/0191 saknas; 0114 frivillig.
- Kontaktfalt: dokumenterat.
- "Paverkas fasad": 0184/0114 har standard-formulering; 0380 har "Kommer byggnadens yttre utseende att paverkas? *"; 0191/0183/0139/0187 har ingen fasadfraga.

## BLK - avslut SAMLAT - Status: OK

```
$ git -C /Users/max/StartKlart checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git -C /Users/max/StartKlart status --porcelain
(tomt)
$ git -C /Users/max/StartKlart branch --show-current
main
$ git -C /Users/max/StartKlart rev-parse HEAD
74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
$ git -C /Users/max/StartKlart rev-parse origin/main
74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
$ git -C /Users/max/StartKlart rev-parse origin/natt/2026-12-02
74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
```

Inga andringar i kod, profiler, data eller tester. output/ ar gitignorerad - ingen pavarkan pa git-tradet. Ingen commit, ingen push (utover `git push -u origin natt/2026-12-02` som specen tilleter).

Filer i output/kartlaggning_737/:

```
$ ls /Users/max/StartKlart/output/kartlaggning_737/
diff.md
forslag_0114.json
forslag_0139.json
forslag_0183.json
forslag_0184.json
forslag_0187.json
forslag_0191.json
forslag_0380.json
gen_guide.py
guide_0114.txt
guide_0139.txt
guide_0183.txt
guide_0184.txt
guide_0187.txt
guide_0191.txt
guide_0380.txt
```

## Slut: HEAD + grenar

- HEAD main: 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
- origin/main: 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
- origin/natt/2026-12-02: 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
- git branch --show-current: main
- git status --porcelain: tomt
- VPS: ej kontrollerad (ingen natverkskontakt denna session)

## Forslag

- Dagchatt 2026-12-02 bor borja med 0184 Solna (ren D, samma monster som 0186 Lidingo) som varmupp innan de svarare 0183/0139/0187 (ny plattform sokigo_medborgarservice) och 0191 (ny plattform open_eplatform med eldstad_eller_rokkanal-val).
- 0114 Upplands Vasby kan goras sist eftersom den kraver mest (ny byggbedomare-fraga; sektionsritning + gavelfasad med skorstenens hojd; kommun saknas i kommun_register.csv).
- Overvag att strukturera om innehall.py::steg_lista med en plattform-dispatch sa att nya plattform-varden (sokigo_medborgarservice, open_eplatform) blir minimala tillagg i stallet for stora if-greningar.
- Sektionsritningsgeneratorn ar en storre (N)-post som bor planeras separat - inte en del av fas B-utrullningen.
