# CLAUDE.md — StartKlart

> **Syfte:** Arbetsregler som Claude Code läser varje session. Teknisk referens står i `docs/ref/`. För aktuellt projektläge, se STATUS.md.

## Översikt

AutoBygganmälan automatiserar bygganmälan/anmälan till svenska kommuner. Hämtar data från Lantmäteriet, genererar handlingspaket, agerar som ombud vid inlämning via fullmakt (BankID).

Pilot: StartKlart genererar handlingar, kundguide och zip. Fastighetsägaren lämnar in själv med eget BankID. StartKlart är inte ombud (OMBUDSMODELL=ingen). Efter piloten, när bolaget är bildat: StartKlart blir ombud via fullmakt (OMBUDSMODELL=startklart).

- **Backend:** Python 3.9+, FastAPI, uvicorn
- **Frontend:** Standalone HTML/JS, servad via FastAPI StaticFiles
- **Språk:** Svenska i UI/handlingar, engelska i kod

## Regler i produkten som inte får brytas

- Mejlets bilagor är exakt zip-filens medlemmar. Inget handlingspaket i eldstadsflödet.
- Mejlets och guidens fält, filer och länk till e-tjänsten kommer ur samma funktioner (`startklart/mejl/upload.py`). Saknade handlingar kommer ur `saknade_handlingar` och står lika på resultatsidan, i mejlet och i guiden. Tester ska falla om de går isär.
- Fasadkravet avgörs av `startklart/rules/fasad.py:fasadritning_niva(kommun_kod, rokkanal_typ, arendetyp)`. Resultatsidan, guiden, mejlet, `/api/actions/kommunkrav/{kod}` (`fasadritning_niva_per_rokkanal`) och `/api/eldstad/fasad_forhandsvisning` (via `_bygg_fasad_dict`) läser därifrån. JS ska aldrig ha en egen regel som dubblerar beslutet.
- Filnamn efter innehåll: `1_Situationsplan.pdf`, `2_Planritning.pdf`, `3_Prestandadeklaration_eldstad.pdf`, `4_Kontrollplan.pdf`.
- Kunden får alltid PDF. Uppladdade filer kontrolleras innan något skrivs till disk.
- Nyaste utgåvan av prestandadeklarationen väljs (EN 16510 före EN 13229 och EN 13240).
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress. Personnummer och värden ur förifyllda personfält lagras aldrig.
- `startklart/generators/kundguide_layout.py` ändras inte av Claude Code. Ändringar i layouten görs och testas i chatten och kopieras in med cp.
- Endast produkter med status `verifierad` används i handlingar. Skörd skriver aldrig till databasen. Konfidens höjs aldrig för att korta granskningskön.
- Filter och matchning i produktregistret använder `varumarke`, aldrig `tillverkare`. Matcha på (varumarke, modell, typ).
- `fieldDefId` och `pbl_id` gäller en kommun och återanvänds aldrig i en annan.
- Tester som bevisar en rättning bygger inte på påhittade dictar. Värdet kommer samma väg som i produkten.
- Ny katalog som produktionen läser: kontrollera `.dockerignore` (`test_dockerbild_422`).
- Regelgaranti (434): `data/regler/<id>.json` kräver `kalla.{dokument,citat,utgivare}`+`kontrollerad_av`+`status∈{facit,utkast}`. Utkast ritas inte utan post i `_sparrar/undantag.json`. Nytt regelmönster kräver post i `_sparrar/kanda_forekomster.json`. Ändring i regler-mappar kräver `Regeländring godkänd: <id>`.
- Regelexpert (433): spec om regler/kundtext/handlingar granskas av underagent regelexpert före kön; granskningsfil ska finnas.
- Nekas ett verktyg: gå aldrig runt det via bash eller python — STOPP och redovisa (Max 2026-11-07).

## Kodkonventioner

**Claude Code får ALDRIG köra `--apply` eller något annat skrivande kommando mot produktions-DB/R2 om inte Max uttryckligen skrivit exakt det kommandot i aktuell prompt.** Gäller även efter sessionsåterupptagning eller sammanfattning — ett mål i en sammanfattning är inte ett godkännande. Skrivande skript kräver `--apply --bekrafta N` (N = antal planerade skrivningar). **Även buggfix + ny deploy kräver Maxs godkännande. Hittas en bugg under deploy/röktest: rapportera och föreslå — kör inte.**

**Hänger git push: STOPP och rapportera. Läs aldrig inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL). Döda aldrig processer.**

- Ren ASCII i kod (inga å/ä/ö i strängar — använd unicode-escapes \u00e5 \u00e4 \u00f6)
- HTML-filen är UTF-8: visningstext (labels, rubriker, knappar, option-texter) ska ha korrekta å/ä/ö direkt
- Enkla citattecken (single quotes)
- Inga kommentarer i try/except-block
- Starta server: `bash scripts/k.sh bash scripts/server.sh start [VAR=val ...]` (k.sh spärrar direkt `uvicorn`-anrop)
- Stoppa server: `bash scripts/k.sh bash scripts/server.sh stop`. Status: `bash scripts/server.sh status`

## Dokumentregler

- CLAUDE.md innehåller arbetsregler och det som gäller varje session. Högst 30 000 bytes (`tests/test_docs_storlek.py`).
- Teknisk referens står i `docs/ref/`. Ny eller ändrad modul beskrivs i den fil som hör till området, inte i CLAUDE.md.
- Läs de filer i `docs/ref/` som specifikationen anger, och den som rör koden du ska ändra, innan du ändrar.
- STATUS.md innehåller de tre senaste sessionerna, Nästa och Kända rester. Högst 20 000 bytes. När en ny session läggs till flyttas den äldsta till `docs/status_arkiv.md`, överst.
- Docs-commiten heter 'docs: uppdatera CLAUDE.md och STATUS.md' och omfattar även ändringar under `docs/`.

## Referensfiler

| Fil | Innehåll |
|-----|----------|
| `docs/ref/eldstad_mejl.md` | Eldstadsflödet, mejlleveransen och handlingarna |
| `docs/ref/kommuner_byggr.md` | Kommunkrav, ByggR-e-tjänsterna, åtgärdstyper och regelverk |
| `docs/ref/produktregister_dop.md` | Produktregistret, prestandadeklarationer (DoP) |
| `docs/ref/lantmateriet.md` | Lantmäteriets API:er, GeoPackage och ortofoto |
| `docs/ref/frontend.md` | Designsystem och canvas-ritningar i webbgränssnittet |
| `docs/ref/tester.md` | Testfilerna och vad var och en täcker |
| `docs/ref/mappstruktur.md` | Mappar och filer i repot |
| `docs/ref/sok_adress_utredning.md` | Sök på adress i steg 1 |

## Avslutsrapport

Varje session avslutas med en avslutsrapport. Den ska följa promptens rapportrad punkt för punkt, i samma ordning och med samma beteckningar (t.ex. A1, B2, C7).
- Rå utdata: kommandon, grep, SELECT, pytest-slutrad och HTTP-status återges ordagrant. Sammanfatta aldrig i stället för rå utdata.
- **Kodblock per beteckning:** Varje betecknings-sektion måste innehålla minst ett kodblock (``` ```) med rå utdata. Undantag: sektioner som innehåller "EJ KÖRD" eller "STOPP" — där räcker orsaken. Stop-hooken kontrollerar detta automatiskt och blockerar vid fel (exit 2).
- Varje punkt har exakt en status: OK, STOPP (orsak), EJ KÖRD (orsak) eller AVVIKELSE (förväntat vs faktiskt). Ingen punkt får utelämnas.
- Förväntade värden i prompten jämförs uttryckligen: "Förväntat X, fick Y".
- Testsiffror: pytest-slutraden och Playwright-slutraden redovisas separat.
- HEAD lokalt / origin / VPS redovisas alltid sist.
- Egna bedömningar (t.ex. "deploy kan vänta") är förslag och placeras under "Förslag", aldrig som beslut.
- Om en rapport blir ofullständig på grund av kontextgräns: skriv det uttryckligen och lista de punkter som saknas.
- **Loggkrav / Utloggningskrav:** Aktiveras med `Loggkrav: ja` / `Utloggningskrav: ja` i prompten. Se skillen hooks-referens för kontroll.

## Hemligheter

Alla API-nycklar i `.env` (lokal fil, ej i git). Laddas via `python-dotenv` i `startklart/config.py`. Se `.env.example` för vilka variabler som krävs. Variabler för Neon och R2 är valfria — appen startar utan dem, men `get_pool()` kastar `DatabaseUnavailable` och storage-backends faller tillbaka på lokal disk.

## Produktion

- **Produktion kör commit `422daa2` sedan 2026-12-01 (session 726b)** med `KUNDFLODE=1`, `SPAR_SALT`, `TAK_UNDANTAG` och `LARM_MEJL_TILL` i `/opt/startklart-secrets/mejl.env`. Migrationen `006_doktyp_produktblad.sql` väntar okörd (körs ej i denna session).

## Skills

Fasta procedurer flyttade till `.claude/skills/<namn>/SKILL.md`. Laddas när det som beskrivs i NÄR-kolumnen är aktuellt.

| Skill | När den ska laddas |
|-------|--------------------|
| `deploy` | Hosting, VPS, docker-compose, admin-routes, Neon/R2, nödbroms kundflödet, deploy via kön |
| `ko-och-specmall` | Kön (bevakare, vakt, launchd, PAGAR/KLAR/AVBRUTEN), specmallens regler, DEPLOY_GODKAND, `_FORBJUDET` |
| `granskning-och-avslut` | Sessionens slut, proaktiva förbättringar, `scripts/granska.py`, `scripts/granska_kort.py`, `scripts/gallra_lokalt.py`, `scripts/spegla_docs.py` |
| `playwright` | Playwright MCP, origins, webbskrapning, Python playwright, BankID-redirect |
| `hooks-referens` | Stop-hook, PreToolUse-hook, säkerhetsspärr, `scripts/k.sh`, `scripts/server.sh`, pre-commit personnummer |
| `kartlaggning` | Kartläggning av vad som läser CLAUDE.md maskinellt, avsnittsinventering, flytt.tsv |
