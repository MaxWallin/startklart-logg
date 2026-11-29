# Kort granskning session 466

## COMMITS
a5641ba 466: paket A - enklare eldstadsflode i kundflodet (KUNDFLODE=1), lika for invandig och befintlig

## FALLNA KOMMANDON
- 2026-11-09T12:32:38Z exit=2 grep -l mocka_karta\\\|mocka_osm\\\|mocka_tile /Users/max/StartKlart/tests/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_paket_a_466.py (ny)
- Edit tests/test_matt_ruta_189.py (HEAD)
  - gammal: assert titel == '110', titel
  - gammal: assert 'Nominell effekt' in labels and vals['Nominell effekt'] == '5 kW', vals
  + ny: assert 'Ur registret' in txt, txt
- Edit tests/test_faktaruta_rokror_387.py (HEAD)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in box, box
  - gammal: assert '150 mm' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in box, box
  - gammal: assert '150 mm' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'uppgift saknas' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_rokror_stos150_282.py (HEAD)
  - gammal: assert _FAKTARUTA_RAD in box, box
  - gammal: assert _FAKTARUTA_150 in box, box
  + ny: assert _FAKTARUTA_KOMPAKT in box, box
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert _FAKTARUTA_RAD in box, box
  - gammal: assert '150 mm' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert _FAKTARUTA_RAD in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_stosledtext_219.py (HEAD)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in box, box
  - gammal: assert '150 mm' in box, box
  + ny: assert 'Ur registret' in box, box
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert 'R\u00f6kr\u00f6rsdiameter' in box_text, box_text
  + ny: assert 'Ur registret' in box_text, box_text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UE — baslinje
Status: OK
## UF — andringar
Status: OK
### JS (static/js/eldstad.js)
### CSS (static/css/main.css)
## UG — tester, bilder, avslut
Status: OK

## FORSLAG
- `scripts/baslinje_466.py` och `scripts/bilder_466.py` blev produktionsvarda hjalpscript. Overvag att ge dem en kort rad i `docs/ref/tester.md` / `docs/ref/frontend.md` sa att framtida sessioner hittar dem (just nu enbart via grep).
- 9 pre-existerande fel i `tests/test_frontend_eldstad_behavior.py` (de atta `test_c3_0xxx_...`-testerna + `test_a7_0115_...`) har funnits sedan KUNDFLODE=1 blev default. De testar KUNDFLODE=0-beteende utan att mocka kundflode:false. En uppsnyggning (mocka kundflode via `page.route('**/api/mejl/status', ...)` i fixture per test) skulle fa suiten till 0 failed. Separat session.
- Forslag 2 (LM-forhandsfyllning av takform/vagghojd/antal_vaningar/fastighetstyp) och Forslag 6 (tilluftsintag grannhus) ur 464 ar nasta logiska steg efter paket A.
