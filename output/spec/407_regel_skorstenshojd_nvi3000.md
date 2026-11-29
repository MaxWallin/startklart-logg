# Session 407 — Regel: skorstenshojd over tak enligt NVI 3000 (ren regel + tester i regelregistret). Dagtid pa main. Ingen UI-andring, ingen deploy.

Max 2026-11-05: 'fullt fokus pa nya berakningar och regelverk'. Facit: docs/regler/skorstenshojd_nvi3000.md + foto nvi3000_skorstenshojd_foto_2026-11-05.jpg (las fotot med Read). Kartlaggning: output/spec/405_kartlaggning_resultat.md (LB, Session A). Regelregistret finns sedan session 406 (startklart/regelregister.py, data/regler/, docs/ref/regelregister.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under LH, LI, LJ, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md), men: inga befintliga tester andras alls; nya tester i tests/test_nvi3000_407.py. Generatorer, routes, UI och fasadritningen andras INTE i denna session.

## LH — baslinje
Krav output/ko/406/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## LI — regeln
1. data/regler/skorstenshojd_nvi3000.json enligt registrets schema (id 'skorstenshojd_nvi3000', kalla 'NVI Skorstenssystem - NVI 3000, avsnitt Skorstenshöjd över tak', dokument/foto under docs/regler/, version 'okänd utgåva', ikraft 'okant', senast_kontrollerad '2026-11-05', status 'facit') med parametrarna: min_over_taktackning_m 1.0, nock_grans_m 2.3, min_over_nock_m 0.4, lutning_grans_grader 25, horisontellt_m 2.3, tolerans_ovriga 0.10, lathund [[27,1200],[34,1550],[45,2300]], samt texterna for fall 1-3 och 'skorsten utanför fasad' ordagrant ur facit (fall 'utanfor_fasad' markeras berakning:false — ej implementerad, hojden pa linjens andpunkt ar ej verifierad).
2. Ny modul startklart/rules/nvi3000.py som laser parametrarna ur registret (inga hardkodade tal i modulen):
   - avstand_till_nock_m(takform, bredd, langd, sx, sy, nocklinje=None): horisontellt avstand fran skorstenens centrum till nocken. sadeltak: abs(sy - bredd/2) (samma koordinatsystem som fasadritning.py/_takbelaggning_hojd — las den och anvand samma axlar); valmat: avstand till nocklinjens segment i planet; pulpettak: avstand till hoga sidan; platt: None (ingen nock).
   - krav(takform, lutning_grader, avst_nock_m, takbel_m, nock_m) -> dict: fall (1|2|3), min_mynning_m (absolut hojd), min_over_taktackning_m, min_over_nock_m (bara fall 1, annars None), text (fallets facittext), kalla. Fall 1 om avst < 2,3: max(takbel+1,0 ; nock+0,4). Annars fall 2 om lutning > 25: max(takbel+1,0 ; takbel + 2,3*tan(lutning)). Annars fall 3: takbel+1,0. platt/None-avstand: fall 3.
   - kontroll(topp_m, ...) -> dict med uppfyllt (bool) och marginal_m, for att i en senare session kunna markera en befintlig skorsten.
3. tests/test_nvi3000_407.py: lathunden (27->1172 mm, 34->1551 mm, 45->2300 mm inom facits ±10 % mot 1200/1550/2300); gransvarden exakt (avst 2,29 -> fall 1, 2,30 -> inte fall 1; lutning 25,0 -> fall 3, 25,1 -> fall 2); fall 1 dar 0,4 m over nock styr och dar 1,0 m over taktackning styr; platt tak; pulpet; valmat; att modulen inte innehaller talen 2.3/0.4/25 (grep i kallkoden) utan laser registret; de tre exemplen ur 405 (Lahall 12:9, 27 grader, nara nock/mitt/nara takfot) ger 1,00 / 1,20 / 1,17 m over taktackning (anvand samma geometri som 405 och visa hur den togs fram). Kor tests/test_nvi3000_407.py, tests/test_regelregister.py, tests/test_docs_storlek.py: 0 failed, 0 skipped.
Nyckelord: NVI.

## LJ — avslut
docs/ref/regelregister.md: lagg till regeln och modulens API (kort). Commit med STATUS.md i SAMMA commit ('## Session 407 (2026-11-05) — Regel skorstenshöjd NVI 3000' overst, 'Senast uppdaterad: 2026-11-05 (session 407)', under 20000 byte); test_docs_storlek passerar. Push main. spegla_docs.py. granska.py --session 407 --bas <HEAD fran LH, alla 40 tecken> sist; rapporten aven till output/korningar/407/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
