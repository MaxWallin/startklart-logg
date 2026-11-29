StartKlart — startfil for ny chatt (skriven 2026-11-23 ca 19:15 av Claude, dagchatten 2026-11-23; ersatter START_ny_chatt_2026-11-22.md)

DU AR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FORST I VARJE NY CHATT, LARDOMAR galler). Max 2026-11-15: spara tokens. Attefallshus ar UTANFOR SCOPE tillsvidare (Max 2026-11-23).

NATTEN (fore dagchatten 2026-11-23)
- 605 natt/2026-11-23 (granska.py foljer natt-gren) - ihopslagen i 611, i produktion via 616.

MINA BESLUT 2026-11-23 (alla i beslutsloggen med 'Angras')
- Max: Jotul prio 1, darefter deploy. 606/607 Jotul-skordare (DOC = EU-forsakran, inte produktblad; 28/57 energidatablad, 53/57 mattritningar).
- Deploy 604 STOPP (svit 13) -> 608/609/609b -> deploy 610b PRODUKTION c9f9202 (Max Godkanns 'deploy direkt vid 0 failed').
- Max: SKR ar ingen kalla (bara rekommendationer); HUBO = Huddinges automatiska eldstadsbeslut (Sokigo).
- Max: formulering A - 'Skorstenen mynnar minst 1,0 m över taktäckningen (BFS 2024:7 4 kap. 16 §). Höjden över nock följer tillverkarnas anvisningar (bl.a. Premodul, NVI).' + regelandring kontrollplan_eldstad/kanda_forekomster Godkanns. Berakningen fall 1-3 oforandrad (614/614b/615c).
- Max: Åre fore deploy. Kartlagt med Max BankID: e-tjansten har inget eldstadsval -> PDF-blanketten, byggenheten@are.se (Max bekraftat), testfastighet ÅRE LIEN 3:18 (615/615c).
- Max: Gmail-utkast till Östersund (kundcenter@ostersund.se) och Åre med Täby-mejlet som mall + Lahäll-paket (615d) - UTKAST, ej skickade.
- Max deploy 616 Godkanns -> PRODUKTION 1b9edf2.

LAGE 2026-11-23 19:15
- Produktion 1b9edf2, VPS 38ba23d, main c4ae37e (617 Åre-guide + 618 Not 1/varning, ej deployade). Deploy 619 skriven, prompt sha256 d1937c46..., UTAN DEPLOY_GODKAND/KOR. Nasta nummer 620, beteckning AVQ.

OBESVARADE FRAGOR TILL MAX
- Deploy 619 Godkanns? (kontrollera sha och main = c4ae37e eller bara docs)
- Lidingö: mattskisser/mattritningar = produktblad? Migration 006 i produktion Godkanns?
- Ar Conturas mattskisser / Jotuls mattritningar 'produktblad'?
- Skicka utkasten till Östersund/Åre (Max gor sjalv eller ber Claude).

PIPELINE (oppet, prio)
1. [Max] Deploy 619 (617 Åre-guide + 618 neutral Not 1/varning; Max beslut 19:25: varna, ingen kryssruta).
2. [Max] Lidingö Produktinformation: produktblad-definition + migration 006; Åre dop_skorsten obligatorisk.
3. [Claude] Fastighetsnamn ur sokandens inmatning i stallet for Lantmateriets beteckning (routes/eldstad.py:890/895).
4. [Claude] 601 output-volym (las-bara), ERROR/Traceback-raden i produktion.
5. [Max/Claude] Produktblad Schiedel/Nordpeis; Jotul-modeller i lokala listan.
6. [Claude natt] teckenforklaring klipps, planskiss 'Eldstad / skorsten'-markering, dold skorsten pa motsatt takfall, if False-stadning, pilotklart MATRIS 2321/2380/2580.

LARDOMAR 2026-11-23
- Bevakaren kanner inte igen kosuffix 'a' (614a) - anvand b, c ...
- Regelandringsrad i prompten: 'Regeländring godkänd: _<filnamn utan .json>'.
- Lagg aldrig en ny session nar foregaende kan ha lamnat smutsig arbetskopia (614b avbrott -> 615 committade allt).
- Kommunprofil-/namnandringar: kor alla tester som har hardkodade kommunlistor (grep) fore deployspec.
- Paket till kommuner: kontrollera fastighetsnamnet med å/ä/ö i PDF-texten.
- Tva sakkallor: verifiera foreskrift direkt (rinfo) innan vi andrar regeltexter.
