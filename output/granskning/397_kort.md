# Kort granskning session 397

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
- 2026-11-04T18:35:26Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JW — forkontroll
Status: STOPP (ett test faller aven vid omkorning — spec: STOPP, bara KA).
## JX — deploy
Status: EJ KORD (STOPP i JW). Inget mot servern. migrations ej kontrollerade.
## JY — kontroll efter deploy
Status: EJ KORD (STOPP i JW). Ingen e2e_prod_397-korning gjord.
## JZ — dokumenten
Status: EJ KORD (STOPP i JW). Ingen COMMITS mot STATUS.md eller CLAUDE.md gjord. Server-HEAD avlast endast via JW:s baslinje (ingen git pull mot VPS kord).
## KA — avslut
Status: OK (granska kord).

## FORSLAG
1. test_faktaruta_rokror_387.py / test_rokror_stos150_282.py / test_rokror_forifyllning_211.py: de tre "uppgift saknas"-fallen for i51 ar inaktuella sedan registret fatt rokror_diameter_mm pa i51 (session 386/387). Byt till ett produkt-ID som fortfarande saknar rokrorsvarde, eller markera som skip/xfail — nytta: sviten blir gron fore nasta deploy; risk: ta fel pa vilken i-serie som fortfarande saknar varde, kolla registret fore.
2. test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva forvantar 5 kort men Bygga nytt togs bort i 396. Uppdatera forvantningen till 4 kort — nytta: sviten passar 396-andringen; risk: minimal, testet ligger utanfor "Tillatna testandringar"-listan for 396.
3. svit.sh:s krav skipped <= 10 ar snart hotat (9 skipped idag + planerade skip ovan): hoj gransen eller avmarkera flygbilds-skip explicit i konfig — nytta: slipper STOPP pa helt vantat skipped-tal; risk: doljer verkligt stigande skipped-matal.
HEAD lokalt: 96eda7f
HEAD origin/main: 96eda7f
HEAD VPS: ej avlast (JZ ej kord; sessionens enda VPS-utdata kommer fran JX, som ej heller kord).
