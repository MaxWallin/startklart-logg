# Session 683 — Larm vid onormal anvandning per pilotkod (mejl direkt till Max). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFP, BFQ, BFR, exakt de och inga andra.

## Bakgrund
Max 2026-11-28 (klickfraga): mejl direkt; granser 'halva sparren'. Taket (startklart/skydd/tak.py) stoppar vid TAK_KOMMUNER_PER_DYGN=12 och TAK_GENERERINGAR_PER_DYGN=40 per pilotkod och dygn (in-memory per process, Europe/Stockholm). Larmet ska komma FORE sparren:
- kommuner per dygn >= 6, eller
- genereringar per dygn >= 20, eller
- fler an 10 raknade anrop (rakna_generering + rakna_kommun) inom 60 sekunder.
Hogst ETT larmmejl per pilotkod och dygn (oavsett vilken grans). Pilotkoder i TAK_UNDANTAG larmar aldrig (e2e-koden). Utan pilotkod-id: inget larm.

## BFP — kod
1. Finns output/ko/682/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main (fd177e3 eller senare), git pull --ff-only.
2. Las startklart/config.py, startklart/skydd/tak.py, startklart/skydd/spar.py, startklart/mejl/utskick.py och hur befintliga mejl byggs (startklart/mejl/byggare.py, routes/mejl.py). Redovisa vilken befintlig intern adress som tar emot kopior/admin-mejl (konstant eller miljovariabel) - den anvands som mottagare. Ingen ny e-postadress hardkodas; finns ingen intern adress: ny miljovariabel LARM_MEJL_TILL, och saknas den skickas inget (logg '[larm] mottagare saknas').
3. config.py: LARM_KOMMUNER_PER_DYGN = 6, LARM_GENERERINGAR_PER_DYGN = 20, LARM_ANROP_PER_MINUT = 10 (miljovariabler med dessa standardvarden, som TAK_*).
4. Ny startklart/skydd/larm.py: kontrollera(pid, rad) anropas fran tak.py inne i rakna_generering och rakna_kommun (efter raknandet, under samma las for tillstandet, men sjalva utskicket UTANFOR laset i en daemon-trad). Tillstand i tak-raden: 'tider' (tidsstamplar senaste 60 s), 'larmat' (bool per dygn). Larmorsak: 'kommuner', 'genereringar' eller 'takt'. Mejlet: amne 'StartKlart larm: onormal anvandning (pilotkod <id>)', text med pilotkod-id, pilotkodens namn/etikett om pilotkod_store har en, orsak, antal kommuner, antal genereringar, antal anrop senaste minuten, datum och tid. Inga IP-adresser, ingen cookie, ingen klartext-pilotkod, inget SPAR_SALT. Skickas via startklart.mejl.utskick.skicka_mejl (MEJL_TRANSPORT styr: mock i test). Fel vid utskick: logg '[larm] fel' och ignoreras; anropet till kunden paverkas aldrig. Logg vid larm: '[larm] typ=<orsak> kod=<spar.h(pid)>'.
5. Funktion larm.nollstall() for tester; tak.nollstall() anropar den.
Nyckelord: larm.

## BFQ — tester
Ny tests/test_larm_683.py (MEJL_TRANSPORT=mock, MEJL_MOCK_DIR=tmp_path, monkeypatch av datumfunktion och tid, vanta pa traden med join eller kort polling hogst 2 s):
(a) 5 kommuner: inget mejl; 6:e kommunen: exakt ett mejl med orsak kommuner.
(b) 19 genereringar: inget; 20:e: ett mejl med orsak genereringar.
(c) 11 anrop inom 60 s: ett mejl med orsak takt; 10 anrop spridda over 61 s: inget.
(d) efter forsta larmet ger fler granspassager samma dygn inga fler mejl; nytt dygn larmar igen.
(e) pid i TAK_UNDANTAG: inget mejl; pid None: inget mejl.
(f) mejlets text saknar IP, cookie och SPAR_SALT-vardet; innehaller pilotkod-id och orsak.
(g) utskick som kastar MejlFel: rakna_generering returnerar som vanligt, ingen exception.
(h) taket 12/40 och 429-svaren oforandrade (kor tests/test_skydd_632.py och tests/test_skydd_632b.py).
Nyckelord: tester.

## BFR — svit och commit
1. Riktat: tests/test_larm_683.py tests/test_skydd_632.py tests/test_skydd_632b.py tests/test_skydd_631.py tests/test_skydd_678.py tests/test_mejl_vakt_555.py.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 683. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355, 532).
3. Grona: commit pa main ('Ko 683: larm vid onormal anvandning per pilotkod') och git push origin main. Annars: spara diff + nya filer till output/parkerat_683/, git checkout -- . och ta bort nya filer, STOPP.
4. git show --stat HEAD. Redovisa om deployen behover en ny miljovariabel pa servern (LARM_MEJL_TILL) - i sa fall namn, inte varde.
Nyckelord: SAMLAT.
