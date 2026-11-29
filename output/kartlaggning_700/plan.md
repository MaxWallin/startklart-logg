# Plan - nattlig backup av output/ (text) till startklart-logg

Underlag for Max. Ingenting i planen kors. Alla skript nedan ar forslag.

## a) Var klonen ska ligga

Klonen laggs utanfor StartKlart-repot, i `/Users/max/startklart-logg`.
Motiv:

- Skiljer arbetsrepo (StartKlart) och loggrepo (startklart-logg) fysiskt
  och gor det omojligt att av misstag commita loggdata in i arbetsrepot.
- Finns inte idag (ls i BHI gav "No such file or directory" for alla tre
  tankbara placeringar). Inga referenser i docs/scripts/output/docs.
- Egen top-level katalog i /Users/max/ passar backup via Time Machine
  och gor framtida flytt enkel.

## b) rsync-filter

Rsync kallkata: `/Users/max/StartKlart/output/`.
Destination: `/Users/max/startklart-logg/output/` (speglad struktur).

Inkludera (via --include patterns + fallback --exclude '*'):

- `*.md`, `*.csv`, `*.txt`, `*.json`, `*.py`, `*.sh`, `*.patch`

Exkludera alltid:

- `*.log` (loggar, fangar daven de gamla *.log.* varianterna)
- `karantan/` (karantanerad data)
- `lokal_hemligt/` (fangs aven av .gitignore i mal-repot som sakerhetsnat)
- filer > 2 MB (via `--max-size=2M`)
- `*.jsonl` om total mangd > 50 MB (se BHI: 368 MB totalt - exkluderas som default)
- binarsuffix: `*.png`, `*.jpg`, `*.jpeg`, `*.pdf`, `*.zip`, `*.gpkg`,
  `*.tif`, `*.tiff`, `*.webp`, `*.heic`, `*.mp4`, `*.mov`

Skiss:

```
rsync -av --delete \
  --max-size=2M \
  --include='*/' \
  --include='*.md' --include='*.csv' --include='*.txt' \
  --include='*.json' --include='*.py' --include='*.sh' --include='*.patch' \
  --exclude='karantan/' --exclude='lokal_hemligt/' \
  --exclude='*.log' --exclude='*.jsonl' \
  --exclude='*' \
  /Users/max/StartKlart/output/ /Users/max/startklart-logg/output/
```

## c) Skript scripts/backup_logg.sh (forslag, skrivs inte i session 700)

```
#!/usr/bin/env bash
# backup_logg.sh - nattlig text-backup av output/ till startklart-logg.
# Kors av Max eller via kon. Inga automatiska commits i denna variant;
# ett andra steg i Max regi bestammer om commit/push ska ske.
set -euo pipefail
KALLA='/Users/max/StartKlart/output'
MAL='/Users/max/startklart-logg/output'
LOGG='/Users/max/StartKlart/output/backup_logg/senaste.log'
mkdir -p "$(dirname "$LOGG")" "$MAL"

# 1. rsync med filter (se b)
rsync -av --delete --max-size=2M \
  --include='*/' \
  --include='*.md' --include='*.csv' --include='*.txt' \
  --include='*.json' --include='*.py' --include='*.sh' --include='*.patch' \
  --exclude='karantan/' --exclude='lokal_hemligt/' \
  --exclude='*.log' --exclude='*.jsonl' \
  --exclude='*' \
  "$KALLA/" "$MAL/" > "$LOGG" 2>&1

# 2. hemlighetskontroll (se e) - stoppar vid traff innan commit
python3 /Users/max/StartKlart/scripts/backup_logg_sakerhet.py "$MAL" \
  >> "$LOGG" 2>&1

# 3. storleksrapport (se f)
du -sh "$MAL" >> "$LOGG"
```

Namngivning foljer k.sh/server.sh. Skriptet gors kort for att enkelt
kunna skummas av Max.

## d) Nattlig korning

Alternativ 1 (ko-jobb): ett kojobb 02:30 skapas som laser
`output/ko/<NNN>/prompt.md` med ett fast paminnelse-ko-steg som startar
`scripts/backup_logg.sh` och sedan `DEPLOY_GODKAND`-fri avslut.

Alternativ 2 (launchd): `com.startklart.backup_logg.plist` i
`~/Library/LaunchAgents/` som kor skriptet 02:30 varje natt. Kraver
`launchctl load` som endast Max kor (CLAUDE.md spar launchctl for Claude).

Rekommenderat: launchd (alternativ 2). Enkelt, oberoende av att kon
korde, triggas aven om Max inte startade kon kvallen innan.

## e) Hemlighetskontroll fore commit

Innan commit/push: `scripts/backup_logg_sakerhet.py` (forslag) som
scannar textfilerna i spegelkatalogen med monster:

- `ghp_[A-Za-z0-9]{10}`, `github_pat_...`
- `BEGIN [A-Z ]*PRIVATE` (RSA/EC/OPENSSH privatnycklar)
- `postgres(ql)?://[^ ]*:[^ ]*@...`
- `sk-ant-` (Anthropic), `AKIA`, `AIza` (Google), `xox[baprs]-` (Slack)

Vid traff: skriptet avslutar med exitkod 2, backup-skriptet avbryter
innan commit/push. BHI pekar ut 4 filer dar monster traffas som
dokumentation (spec-filer, skill-filer). De maste tillatas via en
sparrlista i skriptet (lista med filvagar som ar kand dokumentation).

## f) Storlek per natt

BHI-matning (2026-11-29):

- Textmangd (md/csv/txt/json/py/sh/patch, < 2 MB): 7853 filer,
  37 488 237 bytes, ca 35,75 MB.
- Jsonl (claude-loggar, < 2 MB per fil): 415 filer, 386 293 854 bytes,
  ca 368,40 MB. Exkluderas som default, se b).
- Nattlig delta vid stadig tillvaxt: forsta natten = baslinje 36 MB,
  inkrementellt ca 1-5 MB/natt om kon kor normalt.

Mal-repot bor stanna under 500 MB totalt over tid. Om jsonl behovs:
bygg en separat orphan-gren `claude-jsonl` och ha Git LFS.
