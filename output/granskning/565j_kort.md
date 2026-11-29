# Kort granskning session 565j

## COMMITS
573dfe9 NVI-rad i fasadsteget / test 475 (567f)
52bcc43 Ratta 10 fel fran deploy 565h (567e)
f097197 Fasad: eldstad och rokkanal ritas alltid (567c)
9b1df51 Skorstenshojd: sista resterna av gamla regeln bort (567b+567d)
95f151c Skorstenshojd: bara NVI 3000, gamla regeln borttagen (567)
9e07e9d Planritning: pil_resultat ater korrekt, 531 yttervagg utanfor (565i)
4483b83 Ritningar: ratta regressioner fran 565-serien (565g)
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
1945b09 Fasad: vinkel vid takfot, rokkanal schematisk (565c)
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ANC — förkontroll
AVVIKELSE enligt sviten, men undantaget är explicit tillåtet. passed 3984 > 3930.
## AND — deploy
AVVIKELSE: ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken på rad 7). Fortsätter per spec (AVVIKELSE, ej STOPP).
## ANE — kontroll efter deploy (requests, inga mejl, ingen webbläsare)
Status: **OK** (med AVVIKELSE (h), (k), (l)). Nyckelord: e2e_prod_565j.
## ANF — dokumenten
## ANG — avslut

## FORSLAG
- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` på servern (`output/kund_lankar/` etc). Återkommande AVVIKELSE sedan 536c/561c. Säker fix: lägg till explicit namngiven volym i compose så `output/`-mappen överlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) återkommer som AVVIKELSE varje deploy. Antingen lägg till dem eller stryk kontrollerna i e2e-mallen.
- Specen refererar till 561c AJE (a)-(n) men (l) är obsolet efter 567 (fältet borttaget). Uppdatera 561c-mallen eller skriv en 565-mall som bas.
