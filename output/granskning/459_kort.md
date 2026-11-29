# Kort granskning session 459

## COMMITS
2839bfb 459: firmanamn ut ur kundens handlingar + modern bock + rivningstext

## FALLNA KOMMANDON
- 2026-11-09T08:34:48Z exit=1 ls output/e2e_459
- 2026-11-09T08:35:04Z exit=1 python3 output/e2e_459/bilder.py
- 2026-11-09T08:35:07Z exit=1 python3 output/e2e_459/bilder.py
- 2026-11-09T08:36:30Z exit=1 env STARTKLART_URL=http://127.0.0.1:8000 python3 output/e2e_459/banner_screenshot.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_lagrum_436.py (HEAD)
  - gammal: assert 'Kontakta kommunen' in r['reason']
  + ny: assert 'V\u00e4lj byggnad p\u00e5 kartan eller ange byggnadsarea' in r['reason']
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  - gammal: assert diagonaler >= 14, (
  + ny: assert langa_diagonaler == 0, (
- Write tests/test_firma_bock_459.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TE — baslinje och kartlaggning
Status: OK. HEAD lokalt = origin/main = `8c1199b7381ce79ae2686b79a3177e5b34ef905c`.
## TF — andringar
Status: OK for (1)-(3). STOPP for (4) — hook blockerade kravd uppdatering av `_sparrar/kanda_forekomster.json`.
## TG — tester, bilder, avslut
Status: OK for (a)-(c). AVVIKELSE for (d) — underrubriken ej andrad (hook-blockering per TF).

## FORSLAG
1. Hooken `scripts/hooks/sparra_kommando.py:_id_av_regelfil` kan utokas sa att `_sparrar/<namn>` returnerar `_<namn>` (med prefix-understrack). Da skulle `Regeländring godkänd: _kanda_forekomster` fungera och spec-del (4) kunna genomforas utan STOPP. Alternativt kan en dedikerad `Sparrandring godkand:`-rad accepteras.
2. Nar hooken ar rattad: ny mini-spec som bara flyttar rivningens underrubrik till `L.rita_header(..., 'Enligt PBL 10 kap. 6–8 §§')` och synkar _kanda_forekomster.json.
