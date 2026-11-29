# Session 486 — Utredning: NVI:s skorstensregister — omfattning, format, villkor och plan for inlasning. Ingen inlasning till Neon, ingen deploy. Max 2026-11-10 19:50: 'läs in hela NVI:s skorstensregister. Här är tex prestanda deklaration: https://www.nvi.se/files/general/file/119'.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WZ, XA, XB, exakt de och inga andra.

## Regler
- Som output/spec/485_dop_premodul_schiedel.md ## Regler (las den), med kallan nvi.se. Hamta bara offentliga sidor/filer utan inloggning; hogst 1 anrop/s; respektera robots.txt. Inga regler (NVI 3000 m.m.) lases in — bara produktdata. Sparade filer under output/dop/nvi/ (utanfor git).

## WZ — omfattning och villkor
Hamta https://www.nvi.se/files/general/file/119 och las den (vad ar det: DoP, certifikat, P-markning, typgodkannande? utgivare, produkt). Hitta registret pa nvi.se: lista sidor, hur manga produkter/tillverkare, format (HTML-tabell, PDF-lankar, sokfunktion), om filnumren ar fortlopande (file/1..N — prova INTE alla nummer blint; folj bara lankar fran registersidor). Las nvi.se:s villkor/upphovsratt/anvandarvillkor och robots.txt: far innehallet hamtas och ateranvandas i en kommersiell tjanst? Citera ordagrant med URL. Skriv omfattning.
Nyckelord: omfattning.

## XA — prov
Om villkoren tillater (annars hoppa over och skriv varfor): hamta hogst 10 produkters dokument fran registret, las ut samma falt som 485 WX, jamfor mot tillverkarnas egna DoP (Premodul/Schiedel fran output/dop/ om de finns) — samma varden? Bedom kvalitet och vilken kalla som ska galla (tillverkarens nyaste DoP ar forsta kalla enligt regeln 'nyaste DoP-utgavan').
Nyckelord: prov.

## XB — plan, avslut
output/dop/nvi/resultat.md (hogst 25 rader): vad registret ar, antal, format, villkor (citat), provresultat, rekommendation (las in allt / bara som lankkalla / kontakta NVI for tillstand), uppskattad tid, och fragor till Max. Commit STATUS.md ('## Session 486 (2026-11-10) — Utredning NVI:s skorstensregister' overst, 'Senast uppdaterad: 2026-11-10 (session 486)', under 20000 byte) + ev. skript. Push main. spegla_docs.py. granska.py --session 486 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/486/rapport.md. Skriv ordet granska.
Nyckelord: granska.
