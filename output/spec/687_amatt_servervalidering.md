# Session 687 - A-matt-validering pa servern (hogst 6,0 m). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGC, BGD, BGE, exakt de och inga andra.

## Bakgrund (Max 2026-11-29: prio 1 i dag)
Klienten (static/js/eldstad.js:588 ELD_AMATT_MAX_M = 6.0, rad 819-821 och 1897-1909) klampar avstandet eldPlacement -> eldGenomforing till 6,0 m. Servern har konstanten _A_MATT_MAX_M = 6.0 i startklart/routes/eldstad.py:392 men anvander den inte: _parse_genomforing (rad 395) kontrollerar bara att punkten ligger i byggnaden. En manipulerad klient kan alltsa skicka A-matt > 6,0 m (676-kartlaggningen).

Facit (samma matt som klienten): L = hypot(genomforing_x - placement_x, genomforing_y - placement_y) i formularets lokala koordinater (meter, samma frame som skickas). Galler bara nar genomforing_x/y ar angivna och rokkanal_typ != 'utanpaliggande' (da returnerar _parse_genomforing redan (None, None)).
- L <= 6,0 + 0,005 (tolerans for flyttal): accepteras som i dag.
- L > 6,005: HTTPException(400, 'A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m'). Texten skrivs med \u-escapes som ovriga felmeddelanden i filen.
static/ rors inte (klienten klampar redan, UX oforandrad).

## BGC - kod
1. Las startklart/routes/eldstad.py: _parse_genomforing och alla anrop (grep -n '_parse_genomforing'). Redovisa anropen med radnummer och vilket placement_x/placement_y som finns i varje anropare.
2. Lagg till valfria parametrar placement_x=None, placement_y=None i _parse_genomforing. Efter innehallskontrollen: om bada inte ar None, rakna L enligt facit och kasta 400 enligt ovan. Anvand _A_MATT_MAX_M.
3. Skicka placement_x/placement_y (som float, samma varden som anroparen redan parsar) fran varje anropare. Saknar en anropare placement: lamna den utan kontroll och redovisa varfor.
Nyckelord: amatt.

## BGD - tester
1. Ny tests/test_amatt_grans_687.py:
   a) Direkt mot _parse_genomforing med en rektangel 10 x 8 m (shapely box): L = 3,0 -> ok; L = 6,0 -> ok; L = 6,004 -> ok; L = 6,01 -> 400 med exakt text; L = 9,0 inom byggnaden -> 400; rokkanal_typ 'utanpaliggande' med L = 9,0 -> (None, None); utan placement -> som i dag.
   b) Minst ett endpoint-test via TestClient mot en route som tar genomforing_x (folj monster fran ett befintligt test som skickar genomforing_x; hitta med grep -rln genomforing_x tests/): L = 9 m inom byggnaden -> 400 med texten.
2. Kor riktat: tests/test_amatt_grans_687.py + alla befintliga testfiler som innehaller 'genomforing_x' (lista dem). Befintliga forvantningar andras inte; faller ett befintligt test = regression, ratta koden, STOPP om det inte gar.
Nyckelord: tester.

## BGE - svit och commit
1. Sviten EXAKT EN GANG: bash scripts/svit.sh 687 (nohup & disown + sleep i forgrunden). Redovisa SVIT RESULTAT.
2. Grona: commit 'Ko 687: A-matt hogst 6,0 m valideras pa servern' och push pa main. Inte grona: ingen commit, arbete till output/parkerat_687/, STOPP.
3. Redovisa git show --stat HEAD och diffen for startklart/routes/eldstad.py.
Nyckelord: SAMLAT.
