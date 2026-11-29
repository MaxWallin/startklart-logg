# Session 475 — Rattning: skorsten_over_nock_m blir -0,3 m (465 forslag B). Dagtid pa main. Ingen deploy. Max 2026-11-10 06:5x: 'Fixa skorstenen forst och eventuella andra fel', samlad deploy i eftermiddag.

Bakgrund: 465 (rapport rad 75/83/198): for Taby 0160 LAHALL 12:9, invandig, eldstad placerad nara vagg, returnerar startklart/generators/fasadritning.py meta.skorsten_over_nock_m = -0.3 och klienten speglar in -0,3 i #eld-skorsten-over-nock-m trots att reglaget har min='0.3'. Kunden ser '1,2 m over taktackningen', men det dolda faltet (och ev. payload/e-tjanstfalt/PDF) far ett varde utanfor reglagets intervall.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VM, VN, VO, exakt de och inga andra.

## Regler
- Som output/spec/473_ren_skorsten.md ## Regler (las den, och 472 som den hanvisar till). data/regler, docs/regler, data/byggr, hooken och .claude/ rors inte. Ingen ny regeltext, inga andrade regelvarden. Kraver rattningen andring av en regel eller ett regelvarde: STOPP for den delen och redovisa.
- Montorsflodet (KUNDFLODE=0) oforandrat. Inga befintliga tester andras, tas bort eller skippas. Hela sviten kors inte.

## VM — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (99e0465 eller senare, alla 40 tecken). Reproducera -0,3 lokalt (0160 LAHALL 12:9, invandig, eldstaden nara ytterväggen som i 465). Visa: var i fasadritning.py vardet raknas (rader), vad det betyder (skorstenstoppen under nocken? fall 1/fall 2 enligt regelregistret skorstenshojd), var klienten speglar in det (eldstad.js rader), vilka falt som far vardet (dolt falt, payload till /api/generate/eldstad, e-tjanstfalt, fasadritningens PDF-text). Ar -0,3 ett riktigt varde (skorstenen far sluta under nocken enligt regelregistret) eller ett raknefel? Underagenten regelexpert granskar svaret mot data/regler (output/granskning_regel/475.md). Skriv BASLINJE.
Nyckelord: BASLINJE.

## VN — rattning
1. Raknefel: rattas i fasadritning.py sa att vardet blir ratt enligt befintlig regel i data/regler.
2. Riktigt varde (negativt tillatet): dolt falt, payload och PDF ska bara inte motsaga varandra — faltet far inte klampas till 0,3 om det andrar vad som skickas; lat faltets min tillata vardet eller hall isar 'beraknat' och 'kundens reglage'. Valj den minsta andringen, redovisa varfor.
3. Kundens synliga text oforandrad om den redan ar ratt. Visa fore/efter for e-tjanstfalt och PDF-text for 0160 och 0188.
Nyckelord: skorsten.

## VO — tester, bilder, avslut
Nytt tests/test_skorsten_nock_475.py: enhetstest pa fasadritning.py for LAHALL-fallet (vardet ratt enligt VM) + Playwright (riktiga /api/eldstad/*, bara unpkg/OSM/kartbilder mockas, riktiga flodet med Nasta-knapparna, aktivt steg kontrolleras): dolda faltets varde = serverns, inget varde utanfor faltets min/max. Kor nya + test_befintlig_skorsten_424 + test_hojdreglage_449 + test_steg4_rader_414 + test_rattning_416 + test_frontend_kontrakt + test_docs_storlek (+ fasadritningens testfiler som ror skorsten, grep) med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Bild via riktiga flodet -> output/e2e_475/steg4_invandig_dator.png (fasadsteget, LAHALL, eldstad nara vagg). Oppna med Read och beskriv skorstensraden ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 475 (2026-11-10) — Skorsten over nock' overst, 'Senast uppdaterad: 2026-11-10 (session 475)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 475 --bas <HEAD fran VM, alla 40 tecken> sist; rapporten aven till output/korningar/475/rapport.md. Skriv ordet granska.
Nyckelord: granska.
