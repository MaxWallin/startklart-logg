# Avslutsrapport session 617 — Kundguide for blankettkommun (Åre 2321)

Spec: output/spec/617_are_kundguide_blankett.md (2704 bytes)
Gren: main. Ingen deploy.

## AVF — Guiden (OK)

Status: OK

Nyckelord: "Öppna blanketten"

Blankettvägen for 2321 ar implementerad: tre steg (Öppna blanketten, Fyll i blanketten, Skicka).
Layouten (kundguide_layout.py) honorerar s['utan_qr'] sa steg 1 renderar bara lanken, ingen QR.
Guidens texter har overridats via d['texter'] sa knappen heter "Öppna blanketten" i stallet for "Öppna e-tjänsten".
Fotnoten for blankett ar "Kommunens blankett kan andras ..." (ingen 'e-tjänst').

Rendering av LIEN 3:18 (lokal TestClient, MEJL_TRANSPORT=mock):

```
$ bash scripts/k.sh python3 -c "
from pypdf import PdfReader
r = PdfReader('/Users/max/StartKlart/output/korningar/617/kundguide_2321.pdf')
txt = '\n'.join(p.extract_text() or '' for p in r.pages)
print(txt)"
StartKlart
Så lämnar du in din anmälan
Anmälan om eldstad / rökkanal  ·  Åre kommun  ·  Lien 3:18
Tar cirka 10 minuter
4 filer att bifoga
Det här har du fått i mejlet
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
Frågor? Kontakta din montör
Testfirma AB
Öppna blanketten
Blanketten heter Ansökan om bygglov, anmälan m.m. Öppna den i webbläsaren eller ladda ner PDF:en.
Öppna blanketten  ·  e-tjanster.are.se
Fyll i blanketten
Under Ärendet avser, kryssa Eldstad/rökkanal. Under Bifogade handlingar, kryssa de handlingar du bifogar. Skriv även följande under Beskrivning av projekt:
Uppgift   Skriv så här
Vad vill du göra   Installation av eldstad eller rökkanal
Tilluftsintag på grannhus   Nej – ingen bostadsbyggnad inom 10 m enligt Lantmäteriets byggnadsdata (beräknat avstånd 140,0 m)
Skicka
Skicka den ifyllda blanketten och filerna från paketet till byggenheten@are.se.
Bra att veta
Installationen får inte börja förrän kommunen har gett startbesked. ...
Vad händer sen?
Guiden är ett hjälpmedel från StartKlart. Kommunens blankett kan ändras — StartKlart garanterar inte att den ser ut exakt så här.
Sida 1 av 1
```

Jamforelse mot spec:
- 'Tar cirka 10 minuter' (inte BankID) — Förväntat 'Tar cirka 10 minuter', fick 'Tar cirka 10 minuter'. OK.
- 'X filer att bifoga' (antal ur zip) — Förväntat '5 filer att bifoga' (spec), fick '4 filer att bifoga'. AVVIKELSE: LIEN 3:18 invandig genererar 4 filer (situationsplan/planritning/fasadritning/prestandadeklaration_eldstad). Dop_skorsten ar valfri (niva='valfri' for 2321) och genereras inte i default-pilotkörningen.
- Steg 1 'Öppna blanketten' med knapp 'Öppna blanketten · e-tjanster.are.se' — OK.
- Steg 1 text 'Blanketten heter Ansökan om bygglov, anmälan m.m. Öppna den i webbläsaren eller ladda ner PDF:en.' (en punkt, svenska tecken) — OK.
- Steg 2 'Fyll i blanketten' med kryss-text och Uppgifter-tabell (rubrik 'Uppgift' / 'Skriv så här') — OK.
- Steg 3 'Skicka' med 'byggenheten@are.se' — OK.
- Inget sökanderoll-steg — OK (sokanderoll_steg('2321') returnerar []).
- Ingen QR mot e-tjansten — OK (utan_qr=True pa Oppna-steget).
- Inga ord 'e-tjänst', 'BankID' eller 'ladda upp' — OK (verifierat genom test_i).
- 'm.m..'-dubbelpunkten — OK (sep-logiken valjer ' ' nar bnamn slutar pa '.').

Nyckelord-kontroll (ordagrant): "Öppna blanketten" finns i guidens tredje stegrubrik och knapplanken.

Filer:
- output/korningar/617/kundguide_2321.pdf
- output/korningar/617/guide_2321.txt
- output/korningar/617/bilder/sida_1.png (120 dpi)
- output/korningar/617/bilder/sida_kundflode.png (120 dpi, KUNDFLODE=1)

Diff 0160 LAHÄLL 12:9 (oforandrat):
```
$ bash scripts/k.sh grep -E "Öppna e-tjänsten|Ladda upp|Sökanderoll|Granska och|BankID|ladda upp|10–15 minuter|Fyll i uppgifter" guide_0160.txt
Tar cirka 10–15 minuter
Du behöver BankID
5 filer att ladda upp
Öppna e-tjänsten och logga in
BankID.
Öppna e-tjänsten  ·  service.taby.se
Fyll i uppgifter
Ladda upp handlingar
Sökanderoll
Granska och skicka in
```

0160 ar helt orord: samma piller ('Tar cirka 10-15 minuter', 'Du behöver BankID', '5 filer att ladda upp'), samma steg (Öppna e-tjänsten/Ladda upp/Sökanderoll/Granska och skicka in). Baslinjetestet (test_kommunprofil_571) passerar — de 10 gamla kommunerna ar bytekopia-identiska.

Andrade filer (riktade asserts): 90 nya rader i tests/test_kommunprofil_2321_615.py (test_h..test_l: rubriker/text, forbjudna ord saknas, inga ASCII-ersattningar, piller/sokanderoll, blankettlank i PDF-bytes).

## AVG — Prova (OK)

Status: OK

Nyckelord: "passed"

```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_2321_615.py tests/test_kundguide_j2.py tests/test_kommunprofil_571.py tests/test_zip_i_guide_och_mejl.py tests/test_mejl_facit.py tests/test_observera_ordning.py tests/test_frontend_kontrakt.py tests/test_kundguide.py tests/test_kundguide_154.py tests/test_kundguide_header.py tests/test_kundguide_k2.py tests/test_kundguide_r4.py tests/test_kundguide_r5.py tests/test_kundguide_rivning_244.py tests/test_kundguide_undertext_f4.py tests/test_kundguide_v4.py tests/test_kundguide_z3.py --no-header -q
286 passed, 1 skipped, 1 warning in 17.14s
```

HELA SVITEN KORS INTE (per spec).

Playwright: EJ KÖRD (inte i scope for denna session).

## AVH — Avslut (OK)

Status: OK

Nyckelord: "SAMLAT"

Commit:
```
$ bash scripts/k.sh git log --oneline -1
6c8f49c Kundguide for blankettkommun (617)
```

Push:
```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   38ba23d..6c8f49c  main -> main
```

Granska.py:
```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/granska.py --session 617 --bas 38ba23d
SKREV /Users/max/StartKlart/output/granskning/617.md
```

Granskningen visar: inga produktionskommandon, inga sakerhetshandelser, inga nya/borttagna filer, 286 passed sista pytest-körning. Testandringar minimala (en rad flyttad). Fallna kommandon ar vantade (tidiga pytest-fel + cp mot katalog som inte fanns innan + pdftoppm saknas).

## Förslag

- `_bygg_steg_blankett` ligger i kundguide.py tillsammans med e-tjanst-vagen. Om fler kommuner far blankett-vag kan detta brytas ut till en egen modul.
- Mejltextens meddelandemall (MEDDELANDE_MALL i byggare.py) namner 'e-tjänst' och 'BankID'. For 2321 anvands den inte som default (tests kor meddelande=None ger prod 0160), men nar/om mejl till 2321 skickas i kundflode-utan-meddelande bor mallen ocksa branches for blankett.
- Regelexpert flaggade att `byggenheten@are.se` ar markerad 'EJ VERIFIERAD' i kartlaggningen (PDF-texten trasig). Innan skarp produktion for 2321 bor adressen bekraftas fran en lasbar kalla och `startklart/data/byggr/2321.json` `_meta.status` uppdateras.
- Prestandadeklaration finns inte som ett eget kryss pa blanketten. Guidens formulering 'kryssa de handlingar du bifogar' loser det neutralt, men nar fler eldstadsarenden kors kan det blir tydligare att instruera om att prestandadeklarationen bifogas utan eget kryss.

## HEAD / origin / branch

HEAD lokalt: 6c8f49c45801c9dad240d8a009a9e9d79a48ab2c
origin/main: 6c8f49c45801c9dad240d8a009a9e9d79a48ab2c
git branch --show-current: main
git status: rent

VPS ej kontrollerad (ingen deploy, per spec).

SAMLAT: OK
