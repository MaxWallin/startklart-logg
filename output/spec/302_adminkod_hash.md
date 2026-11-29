# Session 302 — Rattning: Max adminkod fungerar inte (hashen i pilotadmin.json ar gjord pa onormaliserad kod). Ingen deploy.

Max 2026-10-27 ca 21:15: kommer inte in pa startklart.ai med adminkoden. Claudes kontroll: startklart/config/pilotadmin.json har sha256 av koden i originalform (versaler och bindestreck), men pilotkod_store.admin_cookie_varde_fran_kod hashar den NORMALISERADE koden (normalisera(): gemener, utan mellanslag/bindestreck/understreck, aao) — de kan aldrig matcha. Ratt hash for Max kod (normaliserad, verifierad av Claude) ar:
665c4cf28c0aed9138d08ed9d5a656a2eca5c2ff74db34f8cb92d4c58eebbf24
Koden sjalv skrivs aldrig i repot, spec, prompt, loggar eller rapport.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XO, XP, XQ, exakt de och inga andra.

## Krav
1. pilotadmin.json: posten id 'max' far sha256 ovan (inget annat andras).
2. Hindra att felet upprepas: scripts/pilotkod.py (eller ett nytt litet kommando i det) som skriver ut sha256 for en adminkod ska hasha den normaliserade koden; finns ingen sadan funktion, lagg till 'admin-hash' som laser koden fran stdin och skriver sha256 av normalisera(kod) (koden ekas aldrig). Kort rad i docs/ref (dar pilotkod beskrivs): admin-hashen gors pa normaliserad kod.
3. Ingen annan andring av pilotsparren (felforsok, cookies, /pilotkoder).

## Regler
Som 292_rivning_varning_pilotruta.md ## Regler (las den). Inget befintligt test andras, tas bort eller skippas; nya tester i tests/test_adminkod_hash_302.py. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

## XO — baslinje
Krav output/ko/301/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa med grep normalisera() och admin_cookie_varde_fran_kod. Skriv BASLINJE.

## XP — hashen och verktyget
Krav 1-3. Nyckelord: pilotadmin.

## XQ — tester och avslut
tests/test_adminkod_hash_302.py: med en temporar pilotadmin.json vars hash ar gjord pa normaliserad testkod fungerar inloggning med testkoden i versaler, med bindestreck och med mellanslag (POST /api/pilot/kod ger admin: true och /pilotkoder visas); en hash gjord pa onormaliserad kod med versaler ger inte admin; admin-hash-kommandot ger samma hash for 'AB-12 cd' och 'ab12cd'; den riktiga pilotadmin.json innehaller exakt hashen ovan. Hela sviten: 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_302.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Mal 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 302 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 302)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 302 --bas <HEAD fran XO> sist; rapporten aven till output/korningar/302/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
