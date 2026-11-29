test_faktaruta_rokror_387.py / test_rokror_stos150_282.py / test_rokror_forifyllning_211.py: de tre "uppgift saknas"-fallen for i51 ar inaktuella sedan registret fatt rokror_diameter_mm pa i51 (session 386/387). Byt till ett produkt-ID som fortfarande saknar rokrorsvarde, eller markera som skip/xfail — nytta: sviten blir gron fore nasta deploy; risk: ta fel pa vilken i-serie som fortfarande saknar varde, kolla registret fore.
test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva forvantar 5 kort men Bygga nytt togs bort i 396. Uppdatera forvantningen till 4 kort — nytta: sviten passar 396-andringen; risk: minimal, testet ligger utanfor "Tillatna testandringar"-listan for 396.
svit.sh:s krav skipped <= 10 ar snart hotat (9 skipped idag + planerade skip ovan): hoj gransen eller avmarkera flygbilds-skip explicit i konfig — nytta: slipper STOPP pa helt vantat skipped-tal; risk: doljer verkligt stigande skipped-matal.
HEAD lokalt: 96eda7f
HEAD origin/main: 96eda7f
HEAD VPS: ej avlast (JZ ej kord; sessionens enda VPS-utdata kommer fran JX, som ej heller kord).
