# Session 504 — Kon: deploy utanfor 07:00-22:59 nar Max uttryckligen godkant natten (Max 2026-11-12 'Godkänns'). Pa main. Ingen deploy.

Bakgrund: deploy 503 AVVISAD 03:09Z ('utanfor 07:00-22:59 Stockholm') trots att Max i chatten godkant deploy i natt (beslutslogg 2026-11-11 20:40). Fonstret ska kunna oppnas per godkannande, inte generellt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAA, AAB, exakt de och inga andra.

## Regler
- Bara scripts/ko/bevakare.py, dess testfil(er) och output/ARBETSSATT.md (en rad) andras. Hooken, .claude/, data/regler, docs/regler, startklart/ rors inte.
- Alla ovriga kontroller i _deploy_godkand (sha256 mot prompt.md, tid <= 3 h, inte mer an 5 min i framtiden, rad 1 'Deploy') ar oforandrade och galler aven nattetid.
- Tillatna testandringar: bara nya testfall; befintliga tester for bevakaren andras inte.

## AAA — andring och test
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). I scripts/ko/bevakare.py:
1. DEPLOY_GODKAND far ha en valfri tredje rad, exakt 'nattfonster: ja'. Utan den: 2 rader som idag. Annat innehall pa rad 3 eller fler rader: 'DEPLOY_GODKAND har fel format'.
2. Med 'nattfonster: ja' hoppas kontrollen 07:00-22:59 Stockholm over; allt annat i punkt Regler galler. Bevakaren loggar '<nnn> nattfonster (Max-godkannande)' i bevakare.log nar det anvands.
3. Inga andra beteendeandringar.
Hitta befintlig testfil for bevakaren (grep _deploy_godkand i tests/). Nya testfall (monkeypatcha klockan/_stockholm_timme): (a) 2 rader kl 03 -> 'utanfor 07:00-22:59 Stockholm'; (b) 3 rader med 'nattfonster: ja' kl 03 -> godkand; (c) 3 rader med 'nattfonster: ja' men fel sha256 -> avvisad; (d) 3 rader men aldre an 3 h -> avvisad; (e) rad 3 'nattfonster: nej' -> fel format; (f) 4 rader -> fel format. Kor bevakarens testfil(er) + test_docs_storlek. 0 failed, inga nya skipped.
I output/ARBETSSATT.md under 'Gräns för beslut' en rad: 'Deploy utanför 07:00-22:59: Claude skriver tredje raden nattfonster: ja i DEPLOY_GODKAND bara när Max i chatten uttryckligen godkänt deploy i natt (beslutsloggen hänvisar till det).'
Bevakaren laddas om automatiskt av launchd vid nasta jobb? Ta reda pa det (las scripts/ko/ och launchd-plist i repot) och redovisa; starta inte om nagot sjalv.
Nyckelord: nattfonster.

## AAB — avslut
STATUS.md '## Session 504 (2026-11-12) — Nattfönster för deploy' overst, 'Senast uppdaterad: 2026-11-12 (session 504)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. granska.py --session 504 --bas <HEAD fran AAA, 40 tecken> sist; rapporten aven till output/korningar/504/rapport.md. Skriv ordet granska.
Nyckelord: granska.
