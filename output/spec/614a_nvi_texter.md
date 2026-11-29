# 614a — Kartlaggning: var star 'NVI 3000'/'NVI3000'/'branschstandard' i texter som kund eller kommun ser. Bara las. Ingen kodandring.

Dagsession 2026-11-23. Max valde formulering A: 'Skorstenen mynnar minst 1,0 m över taktäckningen (BFS 2024:7 4 kap. 16 §). Höjden över nock följer tillverkarnas anvisningar (bl.a. Premodul, NVI).' Berakningen (fall 1-3) andras inte, bara hanvisningarna. Denna session listar exakt vad som ska andras i nasta session (614).

## AUJ — Sok
grep -rn -i -E 'nvi ?3000|branschstandard|bbr 5:4|1 m över nock|over nock' i startklart/, static/, data/ (inkl. data/regler och data/regler/_sparrar/kanda_forekomster.json), templates om de finns, och tests/. Utesluts: output/, docs/ (redovisa docs/regler separat, bara antal).
For varje traff: fil:rad, ordagrann rad (kortad till 160 tecken), typ: (K) text som hamnar i handling/kundguide/mejl/UI, (R) regel-id/filnamn/variabel/kommentar (andras INTE), (T) testforvantan, (S) sparrlista.

## AUK — Forslag
For varje (K): ny text enligt formulering A, kort och konsekvent: grundkravet med BFS 2024:7 4 kap. 16 §, och dar fallet anges: '(fall 2 enligt tillverkarnas anvisningar)' i stallet for '(NVI 3000 fall 2)'. For varje (T): vilken assert som maste andras. For (S): vilka poster i kanda_forekomster.json som tas bort/laggs till. Lista testfilerna som maste andras (exakta sokvagar) pa EN rad sist: 'Testfiler: a.py, b.py'.

## AUL — Avslut
Rapport output/korningar/614/rapport.md med tabellen och raden Testfiler. Inga commits. Sist: HEAD main, git status (ren), raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
