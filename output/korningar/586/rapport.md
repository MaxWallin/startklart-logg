# 586 — Lidingo: Produktinformation = produktblad + monteringsanvisning

Bas: f90089d4ef52566b4db2d163161a2a0b5d675576 (produktion sedan 2026-11-21)
HEAD vid start: ebff6aa docs: uppdatera CLAUDE.md och STATUS.md
Specstorlek: 2271 bytes (matchar prompten)

## AQC — kartlaggning
Status: OK

Spec sagde: kolla om produktblad och/eller monteringsanvisning finns i produktregistret
for eldstad och skorsten, hur de skulle hamtas pa samma satt som DoP, och vilka
dokumentnycklar profilformatet stodjer idag.

### Git-utgangslage

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git log --oneline -3
ebff6aa docs: uppdatera CLAUDE.md och STATUS.md
f90089d Svitfel efter genomforingssteget, del 2 (584)
694944f Svitfel efter genomforingssteget, del 1 (583)
```

### Schema: migrations/001_produktregister.sql:16-27

```
CREATE TABLE IF NOT EXISTS dokument (
    id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    produkt_id   uuid NOT NULL REFERENCES produkt (id) ON DELETE CASCADE,
    doktyp       text NOT NULL CHECK (doktyp IN ('dop', 'manual', 'monteringsanvisning', 'ce')),
    sha256       text NOT NULL,
    storage_key  text NOT NULL,
    filstorlek   int,
    kalla_url    text,
    giltig_fran  date,
    upplagd      timestamptz NOT NULL DEFAULT now(),
    UNIQUE (produkt_id, doktyp, sha256)
);
```

CHECK-constraint i Neon bekraftad:

```
dokument_doktyp_check CHECK ((doktyp = ANY (ARRAY['dop'::text, 'manual'::text, 'monteringsanvisning'::text, 'ce'::text])))
```

Varken 'produktblad' eller 'produktblad_eldstad'/'produktblad_skorsten' finns som doktyp.
'manual' finns men anvands inte av nagon kod.

### Neon: raknare per doktyp (bara SELECT)

```
$ SELECT doktyp, COUNT(*) FROM dokument GROUP BY doktyp
doktyp=dop count=293
doktyp=monteringsanvisning count=3
```

Per produkttyp och verifierad status:

```
$ SELECT p.typ, d.doktyp, COUNT(*)
  FROM dokument d JOIN produkt p ON p.id = d.produkt_id
  WHERE p.status = 'verifierad'
  GROUP BY p.typ, d.doktyp ORDER BY p.typ, d.doktyp
ptyp=eldstad doktyp=dop count=270
ptyp=skorsten doktyp=dop count=10
ptyp=skorsten doktyp=monteringsanvisning count=3
```

De tre monteringsanvisningarna ar skorstens-modeller Premodul 130/150/200:

```
rel: monteringsanvisning Premodul 130 skorsten
rel: monteringsanvisning Premodul 150 skorsten
rel: monteringsanvisning Premodul 200 skorsten
```

Alltsa: 0 eldstad har 'monteringsanvisning' och 0 produkter (av vilken typ som helst) har
'produktblad' som doktyp. Produktblad existerar overhuvudtaget inte som doktyp i schemat.

### Hur DoP hamtas i dag (fil:rad)

- `startklart/routes/eldstad.py:704-720`: SELECT storage_key FROM dokument WHERE
  produkt_id = %s AND doktyp = 'dop' ORDER BY upplagd DESC LIMIT 1, sedan
  `_storage.get(storage_key)`. Krasch undviks via try/except som ger 503.
- `startklart/routes/eldstad.py:804-820`: samma monster for skorstens-DoP.
- Hela produktionskoden referer bara till `doktyp = 'dop'`. Grep i `startklart/`
  matchar bara 'dop' som literal i doktyp-sammanhang. `admin.py:374` och `:1066`
  skriver bara 'dop'. Inget lasarbete mot 'manual', 'monteringsanvisning' eller 'ce'.

### Logiska dokumentnycklar som profilformatet stodjer

`startklart/rules/bilagor.py:5-19` definierar `_DOKUMENT_FILNAMN`:

```
'situationsplan', 'planritning', 'fasad',
'dop_eldstad', 'dop_skorsten',
'kontrollplan', 'konstruktionshandling',
'etjanst_underlag', 'handlingspaket', 'rivningsplan',
'fasad_foto', 'fullmakt', 'kundguide'
```

Inga nycklar for 'produktblad_eldstad', 'produktblad_skorsten',
'monteringsanvisning_eldstad' eller 'monteringsanvisning_skorsten' finns. Koden
som bygger alternativlistan (`bygg_bilagor`) loopar bara over keys som finns
i `_DOKUMENT_FILNAMN`, sa nya nycklar maste laggas in har for att overhuvudtaget
accepteras av e-tjanstens bilageflod.

### Andra profiler som anvander 'konstruktionshandling'

Grep i `startklart/data/kommuner/`:

```
0115.json 0117.json 0123.json 0160.json 0162.json 0163.json 0186.json 0188.json
```

I alla kommuner utom Lidingo (0186) ligger 'konstruktionshandling' tillsammans
med 'kontrollplan' och/eller 'fullmakt' i ett `ovriga`-falt (t.ex. 0160.json:76-78).
Lidingo (0186.json:50-58) ar den enda kommunen dar 'konstruktionshandling' star
ensam i ett eget separatfalt med etiketten "Produktinformation".

## AQD — andring
Status: STOPP (dokumenten saknas i registret for minst en modell).

Orsaker (specens villkor: "bara om dokumenten finns i registret for minst en modell"):
1. 'produktblad' finns inte som doktyp overhuvudtaget. CHECK-constraint pa
   `dokument.doktyp` tillater bara ('dop', 'manual', 'monteringsanvisning', 'ce').
   En INSERT med doktyp='produktblad' skulle avvisas av databasen.
2. 'monteringsanvisning' finns i schemat men 0 eldstad-modeller har en sadan rad.
   Bara 3 skorstens-modeller (Premodul 130/150/200) har monteringsanvisning.
3. Inga logiska dokumentnycklar for produktblad eller monteringsanvisning finns
   i `startklart/rules/bilagor.py:5-19`, och ingen kodvag fetchar annat an
   doktyp='dop' fran dokument-tabellen.

Per spec gors ingenting i koden; `0186.json` behalls oforandrad med
`produktinformation.dokument = ['konstruktionshandling']`. Inga tester skrivs.

SAMLAT: STOPP

## Forslag

Tre steg kravs innan AQD kan koras:

1. Schema-andring (ny migration under `migrations/`): utoka CHECK-constraint pa
   `dokument.doktyp` till att inkludera 'produktblad' (eller besluta att 'manual'
   ar synonymt med produktblad och anvanda det). Beslut om namn behovs innan
   databackfill, eftersom `UNIQUE (produkt_id, doktyp, sha256)` later samma fil
   lagras under flera doktyper om vi vill ha bada.

2. Skordeplan for att fylla registret: `startklart/dop/katalog.py:167-178`
   har redan `hamta_anvisningar(tillverkare)` for Contura och Schiedel (Montage-
   filter). Produktblad/manualer finns t.ex. pa Conturas "instruktioner-och-
   anvisningar"-sida (`_KALLOR['contura_anvisningar']`). En analog `hamta_produktblad`
   behovs for broschyr/produktblad, plus en skorde-pipeline som matar in filerna
   i `dokument`-tabellen (motsvarighet till `scripts/granska_dop.py` som i dag
   skriver `INSERT INTO dokument (... doktyp ... sha256 ...)` for DoP).

3. Nar punkt 1 och 2 ar gjorda for minst en eldstad- och en skorstens-modell:
   - Lagg logiska nycklar 'produktblad_eldstad', 'produktblad_skorsten',
     'monteringsanvisning_eldstad', 'monteringsanvisning_skorsten' i
     `startklart/rules/bilagor.py:_DOKUMENT_FILNAMN` + `_HANDLINGSNAMN`.
   - Fetcha dem i `startklart/routes/eldstad.py` pa samma satt som DoP (ny
     SELECT per doktyp, `_storage.get`, saknas -> inget i zip, ingen krasch).
   - Byt `0186.json:51-58` till `dokument: [...de fyra nya nycklarna...]`.
   - Skriv `tests/test_lidingo_produktinfo_586.py` enligt specens plan.

Overvag ocksa om "manual" (existerande doktyp, 0 rader i produktion) ska anvandas
istallet for ny doktyp 'produktblad' — det kraver inga schemandringar men
betydelsen av 'manual' maste da fastslas officiellt (produktblad vs
monteringsanvisning kan sammanblandas i tillverkarnas filnamn).

## HEAD

- HEAD lokalt (main): ebff6aa docs: uppdatera CLAUDE.md och STATUS.md
- origin/main: ebff6aa (ingen push gjord — inga kodandringar)
- VPS: ej kontrollerad (ingen deploy, ingen kontakt med produktion)

SAMLAT: STOPP
