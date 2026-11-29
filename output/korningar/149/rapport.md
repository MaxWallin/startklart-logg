# AVSLUTSRAPPORT — Session 149

## AO1 — baslinje — Status: OK

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
```
a5efe93 docs: uppdatera CLAUDE.md och STATUS.md
1bb4e8e fix(session148): e2e_prod.py skickar seg-btn-klick istallet for select_option
806185e docs: uppdatera CLAUDE.md och STATUS.md
```
```
BASLINJE OK
```
Specfilens storlek: `wc -c output/spec/149_utredning_kundflode_bankid.md` → `3168` (förväntat 3168).

## AO2 — dagens kundflöde (KUNDFLODE) — Status: OK

Kartläggning skriven till `docs/ref/kundflode_bankid_utredning.md` avsnitt 1. Alla fält, filer, mejlleverans (avstängd i KUNDFLODE=1) och per-kommunens e-tjänststeg källhänvisade med fil:rad.

```
GET /api/mejl/status (prod, session 148): {"aktiv":false,"kundflode":true, ...}  (ur STATUS.md:41)
```
```
startklart/routes/mejl.py:52-54, 89-90, 173-174  — KUNDFLODE=1 => 404
static/js/eldstad.js:1232-1270                    — eld-mejl-sec doljs
startklart/generators/kundguide.py:258-262        — Fragor? Kontakta <firma>
```

Guidetexter per kommun ur `output/e2e_prod_148/<kod>/kundguide.pdf` (sammanfattade):
```
0160 Taby:      service.taby.se     8 steg  Privatperson verifierat (0160.json)
0188 Norrtalje: service.norrtalje.se 8 steg  _meta.steg = [] (okand kartlaggning)
0115 Vallentuna: byggabo.vallentuna.se 7 steg Info om fastigheten okand
0117 Osteraker: minut.osteraker.se  8 steg  Typ ansokan + Info om fastigheten okand
0162 Danderyd:  bygg.danderyd.se    9 steg  Privatperson ej verifierat separat
```

## AO3 — montörens kvarvarande roll — Status: OK

Lista i `docs/ref/kundflode_bankid_utredning.md` avsnitt 2. Montörsantaganden som finns kvar:

```
HTML required-falt i steg 2:
  static/index.html:758-788  Entreprenor-kortet (firma, kontaktperson, telefon)

Serverns validering (ingen KUNDFLODE-escape):
  startklart/routes/eldstad.py:543-548
    if not montor_firma:    raise HTTPException(400, 'Entreprenorens firmanamn saknas')
    if not montor_namn:     raise HTTPException(400, 'Entreprenorens namn saknas')
    if not montor_telefon:  raise HTTPException(400, 'Entreprenorens telefonnummer saknas')

Kundguidens texter:
  startklart/generators/kundguide.py:161-168   tidslinje 'Montoren installerar'
  startklart/generators/kundguide.py:176-183   'Skicka startbeskedet vidare till <firma>'
  startklart/generators/kundguide.py:235-240   tidslinje '<firma> installerar' (kundflode)
  startklart/generators/kundguide.py:258-262   'Fragor? Kontakta <firma>'

Kundguidens tabellrad 'Vem/vilket foretag som installerar':
  startklart/routes/eldstad.py:915-919

Fullmakt: OMBUDSMODELL=ingen stanger den av (startklart/routes/eldstad.py:869, 1042).
Mejl till kund: KUNDFLODE=1 ger 404 (startklart/routes/mejl.py:52-54, 89-90, 173-174) — fixat.
Sotare/besiktning: kunden gor det sjalv enligt kundguidens 'Bra att veta'.
```

Avstämning STATUS vs beslutslogg: STATUS `## Nästa 1` sade `Session 120 deployas inte`, arkivet (`docs/status_arkiv.md:46-53`) och CLAUDE.md:211 säger att 120–147 kör i prod. KUNDFLODE=1-ombygget är deployat, men texter/fält för montören är kvar. `## Nästa 1` omskriven i STATUS.md till en som pekar på utredningen.

## AO4 — glapp mot målet — Status: OK

Fullständigt i `docs/ref/kundflode_bankid_utredning.md` avsnitt 3. Gemensamma glapp och per kommun med risk för komplettering:

```
Gemensamt:
  firmauppgifter i steg 2 kraver montor-input       -> risk hog
  guidens texter antar montor                       -> risk lag/forvirring
  fasadritning skiss (uppladdningsflik dold)        -> okant per kommun
  egenkontroll efter startbesked ej i guiden        -> risk medel
  slutbesked/sotarflode ej i guiden                 -> risk medel

Per kommun:
  0160 Taby:      verifierat Privatperson -> risk lag
  0188 Norrtalje: steg = [] -> okant alternativtexter -> risk medel-hog
  0115 Vallentuna: Info om fastigheten okand -> risk medel
  0117 Osteraker: Typ ansokan + Info om fastigheten okand -> risk medel-hog
  0162 Danderyd:  Typ ansokan + Privatperson ej verifierat -> risk medel
```

## AO5 — förslag — Status: OK

Numrerad lista med 12 förslag i `docs/ref/kundflode_bankid_utredning.md` avsnitt 4, viktigast först, med vad/varför/storlek/Max-krav/kön. Nedan som kodblock för rapporten:

```
 1. S  Max  Kon  Entreprenor-kortet valfritt i KUNDFLODE=1 (HTML + server)
 2. S  Max  Kon  Guidens texter utan montor nar firma saknas
 3. M  Max      Kartlagg Typ ansokan + Info om fastigheten i 4 kommuner (BankID)
 4. S  Max  Kon  'Guiden efter startbesked'-sida i kundguide.pdf
 5. M  Max      Verifiera sokande_privatperson i 0117 och 0162 (BankID)
 6. S  Max  Kon  Pilotbox-text pa resultatsidan (vad gor jag nu?)
 7. XS Max  Kon  Byt namn 'Entreprenor' -> 'Installator (om du har valt en)'
 8. S  Claude Kon Test: KUNDFLODE=1 kraver inte montor_firma
 9. XS Max  Kon  0162:s Observera-ruta i webb-UI steg 1
10. S  Claude Kon Logga tomt montor_firma i KUNDFLODE=1
11. XS Max  Kon  'Du behover eget BankID' i kundguidens pillerrad
12. S  Max  Kon  'Jag har inte BankID'-stod i steg 1
```

## AO6 — dokument och avslut — Status: OK

```
docs/ref/kundflode_bankid_utredning.md     21213 bytes (ny)
STATUS.md                                  13013 bytes
CLAUDE.md                                  29989 bytes
```
```
Commit 1: e0b8961 docs(session149): utredning kundflode med eget bankid
Commit 2: 3dacda9 docs: uppdatera CLAUDE.md och STATUS.md
Push: a5efe93..3dacda9  main -> main
```
```
tests/test_docs_storlek.py + tests/test_inga_personnummer.py: 6 passed in 0.55s
```
```
Speglat 28 filer till /Users/max/StartKlart/output/docs
server status: stoppad
port 8000 ledig
```
```
SKREV /Users/max/StartKlart/output/granskning/149.md
FALLNA KOMMANDON:
- 2026-10-15T05:47:43Z  exit=2  python3 scripts/baslinje.py — saknade --head (korrigerat omedelbart)
- 2026-10-15T05:48:03Z  exit=1  ls data/byggr/ — fel path (korrekt path: startklart/data/byggr/)
```

## Förslag

Se AO5 ovan. Prioriterade (högst nytta):

1. Gör Entreprenör-kortet valfritt i KUNDFLODE=1 (nytta: utan den här ändringen behöver kunden fortfarande veta montörens kontaktuppgifter; risk: ändrar vad som visas i guidens tabell `Vem/vilket företag installerar`).
2. Byt ut texterna i kundguiden när `firma` saknas (nytta: tar bort montörsantagandet i tre texter; risk: liten).
3. Kartlägg sidorna `Typ av ansökan/anmälan` och `Information om fastigheten` i 0115/0117/0162/0188 med en BankID-session (nytta: tar bort tre `okänt (kräver BankID-inloggning)`; risk: kräver Max + BankID + Playwright MCP).

## Status per punkt

- AO1 — OK
- AO2 — OK
- AO3 — OK
- AO4 — OK
- AO5 — OK
- AO6 — OK

## HEAD lokalt / origin / VPS

- HEAD lokalt: `3dacda998d28f2e3280babb11e73919a910a638a` (`3dacda9`)
- origin/main: `3dacda998d28f2e3280babb11e73919a910a638a` (`3dacda9`)
- VPS: ej kontrollerad i denna session (ingen deploy; prod kör `806185e` enligt CLAUDE.md:211)
