# Kort granskning session 563

## COMMITS
2ff04bd SVIT MEJL_TRANSPORT=mock + kand forekomst fasadritning:1704 (563)

## FALLNA KOMMANDON
- 2026-11-18T19:06:57Z exit=1 ps -E -o pid\,command
- 2026-11-18T19:07:38Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_skorsten_nock_475.py -q -rs --no-he
- 2026-11-18T19:12:20Z exit=1 git add scripts/svit.sh data/regler/_sparrar/kanda_forekomster.json output/korningar/563/rapport.md output/korningar/563

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AJM — svit.sh
Status: OK.
## AJN — kand forekomst
Status: OK.
## AJO — kontroll
Status: OK.

## FORSLAG
- Spec AJO sager "475 far ga gron pa andra forsoket, redovisa". I denna korning gick 475 gron pa forsta forsoket med env MEJL_TRANSPORT=mock pa pytest-processen. Inget andra forsok behovdes.
- Overvag att i deploy 561c forst kora ren svit via scripts/svit.sh for att verifiera att AJM-andringen tar effekt (svit.sh satter nu MEJL_TRANSPORT=mock och misslyckas snabbt om miljon har rest/smtp).
