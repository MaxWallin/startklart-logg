Kor session 207 pa nytt via ko-mekanismen (promptens `--apply`-rad behover sta ordagrant i prompten; AVVISAD-filen i `output/ko/207/` ska tas bort fore ny KOR). Verifiera darefter 48 Contura-eldstader via SELECT fore session 208 startas om. Nytta: utan rokror_diameter_mm i registret saknar JE/JF-arbetet verklig data.
Lagg `scripts/e2e_<NNN>_*.py` i `scripts/sessionsskript/` eller lat `scripts/gallra_lokalt.py --radera` ta bort obekraftade sessionsspecifika skript som `scripts/e2e_203_kakelugn.py` och `scripts/tid_203.py`. Nytta: baslinjen stoppar inte framtida sessioner pa artefakter som ingen tidigare session stadade undan. Risk: om Max villar spara sadant lokalt behovs ett undantag.
Lagg till en pre-check i `scripts/ko/bevakare.py` som varnar nar en spec-rad av formen `output/ko/<NNN>/KLAR ska finnas` refererar till en session utan `KLAR`. Nytta: beroenden mellan sessioner upptacks fore kon startar och sparar en falld JD. Risk: for stramt kan avvisa giltiga beroenden som ska losas manuellt.
--
HEAD lokalt: 02075b534ef7db618ed8dec06284a8908315ece1
origin/main: 02075b534ef7db618ed8dec06284a8908315ece1
VPS: ej kontrollerad.
