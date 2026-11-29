# Kort granskning session 315

## COMMITS
4c86c3a docs: STOPP session 315 (beslut 5 kraver andrade testforvantningar)

## FALLNA KOMMANDON
- 2026-10-29T08:27:26Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZF — baslinje och kartläggning. STOPP.
Status: STOPP (beslut 5 kräver ny förväntan i fem befintliga tester; Max frågas).
## ZG — backend. EJ KÖRD (STOPP efter ZF).
## ZH — frontend. EJ KÖRD (STOPP efter ZF).
## ZI — bevis. EJ KÖRD (STOPP efter ZF).
## ZJ — avslut. OK.
Status: OK.

## FORSLAG
- Max avgör beslut 5-följdfrågan: antingen (a) lägger ny prompt till med raden `Tillatna testandringar: tests/test_avstand_yttervagg.py, tests/test_steg3_nara_yttervagg.py` så sessionen kan köra ZG/ZH/ZI, eller (b) ändrar beslutet så att väggvarningen fortsätter mäta från konturen men planritningens mått räknas från den inre linjen (då påverkas inga tester). Nytta: tar bort låsningen; Risk: (a) kräver att testerna faktiskt uppdateras i samma session.
- Hooken `scripts/hooks/kontrollera_rapport.py` kräver per rapport-rad att alla beteckningar har egna rubrikrader + kodblock utom vid "EJ KÖRD"/"STOPP". När en session stoppas tidigt skulle det hjälpa om granska.py (eller granska_kort.py) listar beteckningar som saknar bevis — så att stopp-rapporter alltid blir kompletta. Nytta: färre hook-blockeringar; Risk: en extra kontroll till.
- `output/utredning_313/forslag.md` listar en Max-fråga (d) "Namnge rum även när Byggnaden saknas i Lantmäteriets data?" som ligger kvar obesvarad. Nytta: samlade beslut inför nästa försök; Risk: ingen.
Co-Authored-By: Claude Opus 4.7 (1M context) &lt;noreply@anthropic.com&gt;
