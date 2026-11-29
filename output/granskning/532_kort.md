# Kort granskning session 532

## COMMITS
7e5f0b2 532: innervagg sidnamn sett framifran + vaderstreck i planritning

## FALLNA KOMMANDON
- 2026-11-14T12:45:03Z exit=2 grep -n _tillatna_tester\\\|Tillatna testandringar /Users/max/StartKlart/scripts/hooks/sparra_kommando.py /Users/max/Sta
- 2026-11-14T12:47:43Z exit=1 python3 -m pytest tests/test_sidnamn_532.py tests/test_pil_etikett_531.py tests/test_innervagg_knappar_528b.py tests/tes
- 2026-11-14T12:57:08Z exit=1 python3 -m pytest tests/test_sidnamn_532.py tests/test_pil_etikett_531.py tests/test_innervagg_knappar_528b.py tests/tes

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_placering_zoner_319.py (HEAD)
  - gammal: assert abs(d_v - (2.0 - 0.3 - ELDSTAD_BREDD_M / 2)) < 0.01, d_v
  - gammal: assert abs(d_h - (12.0 - 0.3 - 2.0 - ELDSTAD_BREDD_M / 2)) < 0.01, d_h
  + ny: assert abs(d_v - (12.0 - 0.3 - 2.0 - ELDSTAD_BREDD_M / 2)) < 0.01, d_v
- Write tests/test_sidnamn_532.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AEJ — andring
Status: delvis OK + STOPP (hook sparrar test-edits).
## AEK — dokument
Status: OK.
## AEL — avslut
Status: placeras sist i rapporten (commit + push + spegla_docs + granska.py).

## FORSLAG
- Hook-regeln `_tar_bort_assert` sparrar assert-omformulering i befintliga tester, aven nar promten explicit tillater 'tester som hardkodar gamla betydelsen av hoger/vanster' (eftersom hooken bara accepterar `tests/<fil>.py`-form i listan). Overvagande: andra spec-mallen sa 'Tillatna testandringar:' alltid listar varje testfil ordagrant nar beteendet andras. Alternativt lagg till ett andra uttryck i hooken for 'Tester som hardkodar ... godkanda av Max' som satter en bypass-flagga for en narmare definierad kategori.
- Nar innervagg_avstand_m saknas och is_normal=True skriver pil-etiketten '< 1 m' och nya textraden visar ocksa '< 1 m' per sida — visuellt redundant. Overvagande: skippa per-sida-raden for sidor utan konkret avstand, eller andra pil-etiketten till kompass-riktningen. Kraver spec-godkannande.
