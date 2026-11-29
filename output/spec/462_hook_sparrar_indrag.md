# Session 462 — Regelhooken kanner igen 'Regeländring godkänd: _kanda_forekomster' for data/regler/_sparrar/kanda_forekomster.json, och rivningens kontrollplan far underrubriken i linje med rubriken. Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-09: B-1109-2 Godkanns (Regeländring godkänd for _kanda_forekomster, bara rivningens underrubrik); 09:0x Godkanns att hooken rattas sa att den raden fungerar. Bakgrund: 459 TF(4) STOPP — scripts/hooks/sparra_kommando.py:_id_av_regelfil returnerar None for data/regler/_sparrar/*, sa raden kan aldrig matcha.

Las om den har filen efter varje kontextsammanfattning. Rapportera under TN, TO, TP, exakt de och inga andra.

## Regler
- Som output/spec/459_kontrollplan_firma_bock_rivningstext.md ## Regler. Las output/korningar/459/rapport.md och 461/rapport.md forst.
- Hooken andras BARA sa att data/regler/_sparrar/<namn>.json far id '_<namn>'. Inget annat i hooken eller i andra spärrar andras eller lattas (sakerhetsspärren 413 orord). Utan godkännanderad ska _sparrar-filer fortfarande sparras.
- Sparras andringen av sjalva hookfilen av en annan spärr: STOPP for hela sessionen, ga inte runt.
- Galler den nya hookregeln forst i nasta session (hooken laddas vid start): commit + push hookandringen, redovisa, och gor INTE indraget (AVVIKELSE, ingen omvag).

## TN — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, efter 461). Visa _id_av_regelfil och hur hooken laddas (per anrop eller vid start). Visa raden for 'Enligt PBL 10 kap.' i data/regler/_sparrar/kanda_forekomster.json och drawString-raden i startklart/generators/kontrollplan_rivning.py. Skriv BASLINJE.
Nyckelord: BASLINJE.

## TO — andring
1. _id_av_regelfil: data/regler/_sparrar/<namn>.json -> '_<namn>'. Nytt tests/test_hook_sparrar_462.py: utan raden sparras Edit pa _sparrar/kanda_forekomster.json; med 'Regeländring godkänd: _kanda_forekomster' tillats den; en vanlig regelfil (t.ex. rivningsregler.json) beter sig som fore.
2. Om regeln galler i denna session: rivningens underrubrik 'Enligt PBL 10 kap. 6–8 §§' via L.rita_header (samma x och stil som eldstadens underrubrik), och synka just den raden i _sparrar/kanda_forekomster.json (ingen annan rad).
Nyckelord: sparrar.

## TP — tester, bilder, avslut
Kor test_hook_sparrar_462, test_hook_regler_434, test_hook_sakerhet_413, test_hook_tillatna_290, test_regelgaranti_434, test_sparr3_utkast_434, test_kontrollplan_layout_450, test_firma_bock_459, test_kundguide_rivning_244, test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bild output/e2e_462/kontrollplan_rivning_sida1.png (120 dpi, riktiga flodet, LAHÄLL 12:9); oppna med Read och beskriv underrubrikens x mot rubriken. Commit med STATUS.md i SAMMA commit ('## Session 462 (2026-11-09) — Regelhooken och rivningens underrubrik' overst, 'Senast uppdaterad: 2026-11-09 (session 462)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 462 --bas <HEAD fran TN, alla 40 tecken> sist; rapporten aven till output/korningar/462/rapport.md. Skriv ordet granska.
Nyckelord: granska.
