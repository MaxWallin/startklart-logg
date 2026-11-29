# Kort granskning session 429

## COMMITS
b71db81 docs: regelinventering (session 429)

## FALLNA KOMMANDON
- 2026-11-06T19:19:35Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OT — Baslinje och sökning
Status: OK.
## OU — Klassning (nyckelord: regelregister)
Status: OK.
## OV — Sammanställning och avslut (nyckelord: granska)

## FORSLAG
1. Flytta kontrollplan_rivning (12 punkter) + kontrollplan_komplement (10 punkter) till `data/regler/*.json` med `kalla=branschstandard el. Boverket` och `status=utkast` tills kälkällan är verifierad — samma spår som 406 gjorde för eldstadens kontrollplan.
2. En gemensam `nvi3000_text.json` eller `malltext_krav` som fält i `skorstenshojd_nvi3000.json`, så att `fasadritning.py`, `kundguide.py`, `eldstad.py` och `static/js/eldstad.js` alla läser samma textmall.
3. Ny regel `tung_eldstad.json` med `vikt_grans_kg=400`, `grannhus_tilluft_m=10`, `vikt_okand_impl_tung=['EN 15250']` — ersätter de två konstanterna i `produktdata.py` och tar ur `eldstad.js` två hårdkodade textrader.
