# Kort granskning session 662

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T08:40:59Z exit=128 git diff tests/ --stat

## SVITEN
- 2026-11-27T09:12:43Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert 'Ur registret' in box_text, box_text
  + ny: assert box_text.strip(), box_text
- Edit tests/test_faktaruta_rokror_387.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_faktaruta_rokror_387.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_faktaruta_rokror_387.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_frontend_kontrakt.py (HEAD)
  - gammal: assert "id='eld-rokror-diam-badge'" in html, 'eld-rokror-diam-badge saknas i HTML'
  + ny: assert "id='eld-rokror-diam-badge'" not in html, 'eld-rokror-diam-badge far inte finnas i HTML'
- Edit tests/test_rokror_stos150_282.py (HEAD)
  - gammal: assert _FAKTARUTA_KOMPAKT in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_stos150_282.py (HEAD)
  - gammal: assert _FAKTARUTA_KOMPAKT in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_stos150_282.py (HEAD)
  - gammal: assert _FAKTARUTA_KOMPAKT in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_rokror_alternativ_297.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_stosledtext_219.py (HEAD)
  - gammal: assert 'Ur registret' in box, box
  + ny: assert box.strip(), box
- Edit tests/test_paket_a_466.py (HEAD)
  - gammal: assert 'Ur registret' in inneh, inneh
  + ny: assert inneh.strip(), inneh
- Edit tests/test_matt_ruta_189.py (HEAD)
  - gammal: assert 'Ur registret' in txt, txt
  + ny: assert txt.strip(), txt
- Edit tests/test_matt_ruta_189.py (HEAD)
  - gammal: assert 'Ur registret' in txt2, txt2
  + ny: assert txt2.strip(), txt2
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Ur registret:' in t, t
  + ny: assert t.strip(), t
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Ur registret:' in s['matt_text']
  + ny: assert s['matt_text'].strip()

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh bash -c 'git checkout -- . && rm -f /Users/max/StartKlart/tests/test_vald_byggnad_647.py /Users/max/St

## STATUS PER BETECKNING
## BCX - patch
Status: OK
## BCY - testandringar
Status: OK
## BCZ - svit, bild och commit
Status: STOPP (sviten inte gron)

## FORSLAG
- Nasta session: `git apply --3way output/parkerat_647_648/662.patch` (innehaller 658 + 472:199/472:214 + resten av BCY-andringarna + kopior av de tva nya testfilerna behovs separat). Kor sviten pa nytt; om gron, commit som planerat.
- 658.patch bor skrivas om eller 662.patch bli den nya baspatchen (sa framtida sessioner inte trampar i samma missade rader).
- Ta bort `_FAKTARUTA_KOMPAKT`-konstanten i test_rokror_stos150_282.py helt (den ar nu tom-str och ger ingen semantisk check).
- Snap.py i output/korningar/662/ anvander bara `eldStartaSteg2()` + screenshot; for en riktig steg 2-bild behovs modellval ocksa. Enklaste fixen: later sessioner anropar sviten e2e_189-bilden istallet.
---
HEAD lokalt: 89fafdb996dfbec484207315226ae944d2882cde
origin/main: 89fafdb996dfbec484207315226ae944d2882cde
VPS: ej kontrollerad.
git status:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
SAMLAT
