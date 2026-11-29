# Session 502 — Data (dry-run, ingen skrivning): de fyra NVI-prestandadeklarationerna som bara finns i InDesign-visaren pa nvi.se. Ingen deploy, inget till Neon eller R2.

Max 2026-11-11 21:15: 'Ja gör det' (lasa NVI 2000 T450, NVI 2000 T450 Combi, NVI 2000 T600 och Bastu 3000 ur visaren i stallet for att vanta pa NVI:s svar). Max OK i samma svar: lasning (bara GET/visning) fran nvi.se och indd.adobe.com i denna session. Underlag: output/dop/nvi/resultat.md (486: de 4 DoP:erna finns som indd.adobe.com-lankar pa https://www.nvi.se/page/ladda_ner), output/dop/dryrun_489.md och scripts/skriv_dop_489.py (format), 490f (NVI 3000 i registret).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZP, ZQ, exakt de och inga andra.

## Regler
- Som output/spec/485_dop_premodul_schiedel.md ## Regler (las den). Bara nvi.se och indd.adobe.com (plus de CDN-filer visaren sjalv laddar). Minst 2 s mellan sidanrop, Referer satt, ingen inloggning, inga formular. Mot Neon bara SELECT. Inga andringar i startklart/, static/, tests/, data/. Python playwright (headless, egen Chromium) far anvandas for visaren; Playwright MCP-listan andras inte.
- Kalla for varje varde = DoP:en sjalv (sida/vy i visaren + skarmbild). Inget ur minnet, ingen gissning; innerdiameter bara om den star i DoP:en (RISE-dokument ar inte kalla har).

## ZP — hamtning och utlasning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Las https://www.nvi.se/page/ladda_ner (spara html), hitta de fyra visarlankarna. For varje: finns nedladdningsbar PDF i visaren (knapp/lank)? Spara da PDF:en (kontrollera %PDF) i output/dop/nvi/. Annars: rendera varje sida (skarmbild PNG 150 dpi) och spara den textlager/HTML visaren levererar; lasa ut text (DOM-text, eller OCR med tesseract om det finns — redovisa metod). Per DoP: modell, DoP-nr, datum, EN-standard, hela produktbeteckningen per temperaturklass, G-varde(n), L-kod, max skorstenslangd, innerdiameter OM den star i DoP:en, kalla (fil/lank + sida). Visa textutdrag per DoP. Spara manifest.csv (fil, sha256, url).
Nyckelord: produktbeteckning.

## ZQ — dry-run, avslut
output/dop/dryrun_502.md/.csv i 489:s format: atgard (ny/oforandrad/konflikt), varumarke NVI, modell, status som foreslas ('verifierad' bara med DoP-kalla OCH innerdiameter ur DoP:en; annars 'kandidat' — obligatoriskt falt rokror_diameter_mm), specs-nycklarna som 489, kalla. SELECT for att visa att raderna inte redan finns. Ingen skrivning. STATUS.md '## Session 502 (2026-11-11) — NVI-DoP ur visaren (dry-run)' overst, 'Senast uppdaterad: 2026-11-11 (session 502)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. granska.py --session 502 --bas <HEAD fran ZP, 40 tecken> sist; rapporten aven till output/korningar/502/rapport.md. Skriv ordet granska.
Nyckelord: granska.
