Tre steg kravs innan AQD kan koras:
Schema-andring (ny migration under `migrations/`): utoka CHECK-constraint pa
`dokument.doktyp` till att inkludera 'produktblad' (eller besluta att 'manual'
ar synonymt med produktblad och anvanda det). Beslut om namn behovs innan
databackfill, eftersom `UNIQUE (produkt_id, doktyp, sha256)` later samma fil
lagras under flera doktyper om vi vill ha bada.
Skordeplan for att fylla registret: `startklart/dop/katalog.py:167-178`
har redan `hamta_anvisningar(tillverkare)` for Contura och Schiedel (Montage-
filter). Produktblad/manualer finns t.ex. pa Conturas "instruktioner-och-
anvisningar"-sida (`_KALLOR['contura_anvisningar']`). En analog `hamta_produktblad`
behovs for broschyr/produktblad, plus en skorde-pipeline som matar in filerna
i `dokument`-tabellen (motsvarighet till `scripts/granska_dop.py` som i dag
skriver `INSERT INTO dokument (... doktyp ... sha256 ...)` for DoP).
Nar punkt 1 och 2 ar gjorda for minst en eldstad- och en skorstens-modell:
Lagg logiska nycklar 'produktblad_eldstad', 'produktblad_skorsten',
'monteringsanvisning_eldstad', 'monteringsanvisning_skorsten' i
`startklart/rules/bilagor.py:_DOKUMENT_FILNAMN` + `_HANDLINGSNAMN`.
Fetcha dem i `startklart/routes/eldstad.py` pa samma satt som DoP (ny
SELECT per doktyp, `_storage.get`, saknas -> inget i zip, ingen krasch).
Byt `0186.json:51-58` till `dokument: [...de fyra nya nycklarna...]`.
Skriv `tests/test_lidingo_produktinfo_586.py` enligt specens plan.
Overvag ocksa om "manual" (existerande doktyp, 0 rader i produktion) ska anvandas
istallet for ny doktyp 'produktblad' — det kraver inga schemandringar men
betydelsen av 'manual' maste da fastslas officiellt (produktblad vs
monteringsanvisning kan sammanblandas i tillverkarnas filnamn).
