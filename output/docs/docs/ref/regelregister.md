# Regelregister

Grund för regler som styr handlingar (kontrollplan, skorstenshöjd m.fl.). En JSON-fil per regel under `data/regler/`. Modulen `startklart/regelregister.py` exponerar `las(regel_id)` och `alla()`.

## Schema (alla fält krävs)

| Fält | Typ | Innehåll |
|------|-----|----------|
| `id` | str | Måste matcha filnamnet utan `.json` |
| `titel` | str | Kort rubrik som används i handling eller UI |
| `kalla` | str | Primärkälla, t.ex. 'Åkersberga Vedspisars kontrollplan (Boverkets nya byggregler 2025-07-01)' |
| `dokument` | str | Relativ sökväg till md-källan (under `docs/regler/`) |
| `foton` | lista | Relativa sökvägar till fotobelägg (under `docs/regler/`) |
| `version` | str | Versionssträng eller datum |
| `ikraft` | str | ISO-datum eller `'okant'` |
| `senast_kontrollerad` | str | ISO-datum när regeln senast granskats mot källan |
| `status` | str | `'facit'` eller `'utkast'` |

Regelspecifika fält (t.ex. `rader`, `kolumner`, `syftesruta`, `slutbesked`) läggs efter kärnschemat. Generatorerna läser dem direkt ur den returnerade dict:en.

## Lägga till en regel

1. Lägg md-källan under `docs/regler/<slug>.md` och eventuella foton bredvid.
2. Skriv `data/regler/<id>.json` med `id` lika med filnamnet.
3. Verifiera med `python3 -c 'from startklart import regelregister; regelregister.las("<id>")'`.
4. `tests/test_regelregister.py` validerar schemat, sökvägar och datum på hela mappen.

## 183-dagarsregeln

`senast_kontrollerad` får inte vara i framtiden och får inte vara äldre än 183 dagar räknat från dagens datum. `startklart/regelregister.py` kastar `ValueError` annars, och `tests/test_regelregister.py` faller. Kontroll mot källan varje halvår håller registret aktuellt.

## Första regeln

`kontrollplan_eldstad` (facit från Åkersberga Vedspisars kontrollplan 2025-07-01). Används av `startklart/generators/kontrollplan_eldstad.py` som bygger alla rader, kolumner, fotnot och slutbeskedsdel ur JSON. Inga BBR/BFS-strängar finns kvar i generatorn.

## Andra regeln

`skorstenshojd_nvi3000` (facit från NVI Skorstenssystem — NVI 3000, avsnitt *Skorstenshöjd över tak* och *Skorsten utanför fasad*). Parametrarna (`min_over_taktackning_m`, `nock_grans_m`, `min_over_nock_m`, `lutning_grans_grader`, `horisontellt_m`, `tolerans_ovriga`, `lathund`) och fallen (fall 1–3 + `utanfor_fasad` med `berakning:false`) ligger i `data/regler/skorstenshojd_nvi3000.json`. Regeltexterna är ordagranna ur facit.

Modulen `startklart/rules/nvi3000.py` läser värdena ur registret (inga hårdkodade tal i modulen — testet `test_modulen_har_inga_hardkodade_talen` bevakar det):

- `avstand_till_nock_m(takform, bredd, langd, sx, sy, nocklinje=None) -> float|None` — horisontellt avstånd från skorstenens centrum till nocken. Samma axlar som `fasadritning.py:_takbelaggning_hojd` (sadeltak: `abs(sy - bredd/2)`; valmat: avstånd till nocklinjens segment; pulpettak: avstånd till höga sidan; platt: `None`).
- `krav(takform, lutning_grader, avst_nock_m, takbel_m, nock_m) -> dict` — returnerar `fall` (1/2/3), `min_mynning_m`, `min_over_taktackning_m`, `min_over_nock_m` (bara fall 1), `text`, `kalla`. Fall 1 om `avst_nock_m < nock_grans_m`; annars fall 2 om `lutning_grader > lutning_grans_grader`; annars fall 3.
- `kontroll(topp_m, takform, lutning_grader, avst_nock_m, takbel_m, nock_m) -> dict` — returnerar `uppfyllt` (bool) och `marginal_m` för att markera en befintlig skorsten mot kravet i en senare session.

Generatorer, routes och fasadritningen rör ännu inte denna modul — det görs i en senare session (session B i kartläggningen 405).
