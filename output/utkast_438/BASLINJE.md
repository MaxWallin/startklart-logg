# BASLINJE session 438

HEAD lokalt:  368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
origin/main:  368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
CLAUDE.md:    221 rader, 29961 byte

## Avsnitt i dagens CLAUDE.md

| Rader  | Antal rader | Byte  | Avsnitt |
|--------|-------------|-------|---------|
| 1-4    | 4           | 172   | [PROLOG: titel + Syfte] |
| 5-14   | 10          | 635   | ## Översikt |
| 15-32  | 18          | 2362  | ## Regler i produkten som inte får brytas |
| 33-45  | 13          | 1216  | ## Kodkonventioner |
| 46-53  | 8           | 677   | ## Dokumentregler |
| 54-66  | 13          | 676   | ## Referensfiler |
| 67-79  | 13          | 1318  | ## Avslutsrapport |
| 80-91  | 12          | 789   | ## Sessionens slut |
| 92-99  | 8           | 723   | ## Proaktiva förbättringar |
| 100-127| 28          | 2666  | ## Playwright |
| 128-178| 51          | 11734 | ## Hooks |
| 179-184| 6           | 2792  | ## Kön |
| 185-188| 4           | 335   | ## Hemligheter |
| 189-222| 34          | 3853  | ## Hosting |
| TOTALT | 222         | 29961 | |

## Maskinell läsning av CLAUDE.md

Varje träff: fil:rad — vad som krävs (rubrik/exakt rad/storlek).

### Storlek
- `tests/test_docs_storlek.py:12` — `CLAUDE.md` ska vara ≤ 30000 byte.
- `tests/test_docs_storlek.py:18` — `STATUS.md` ska vara ≤ 20000 byte.

### Rubrik `## Referensfiler`
- `tests/test_docs_storlek.py:23` — `text.find('## Referensfiler')` måste returnera ≠ -1 (dvs rubriken måste finnas ordagrant).
- `tests/test_docs_storlek.py:26` — i allt efter rubriken ska alla `docs/ref/*.md`-länkar peka på existerande filer.
  → Alla raderna `| \`docs/ref/<fil>.md\` | ...` i tabellen måste finnas i CLAUDE.md eller i en SKILL.md som filen hänvisar till; men testet läser bara CLAUDE.md. Därför ska avsnittet `## Referensfiler` med tabellen stå kvar ordagrant i nya CLAUDE.md.

### Rubrik `## Avslutsrapport`
- `scripts/hooks/kontrollera_rapport.py:585` — felmeddelandet `'Komplettera enligt ## Avslutsrapport i CLAUDE.md.'`. Hooken skriver rubriknamnet i felmeddelandet men läser inte CLAUDE.md själv; däremot kontrollerar hooken avslutsrapportens innehåll enligt reglerna i avsnittet.
  → Rubriken `## Avslutsrapport` ska stå kvar ordagrant i nya CLAUDE.md för att felmeddelandet ska gå att följa upp.

### Spegling
- `scripts/spegla_docs.py:19` — kopierar `CLAUDE.md` till `output/docs/CLAUDE.md`.
- `scripts/spegla_docs.py:20` — kopierar `STATUS.md`.
- `tests/test_spegla_docs.py:18-19` — testet listar att både `CLAUDE.md` och `STATUS.md` ska speglas.
  → Filen `CLAUDE.md` i repo-rot måste finnas och vara läsbar.

### Gallring
- `scripts/gallra_142.py:6,23` — gallraren låter mappar vara kvar om de står nämnda i `CLAUDE.md` eller `STATUS.md` (eller `output/spec/`), eller har ändrats. Dvs filen måste finnas; textinnehåll läses som sträng och alla mappnamn som nämns i dagens CLAUDE.md fortsätter skydda sig själva.
  → Behåll referenser till mappar som produktionen eller testerna läser (t.ex. `startklart/mejl/upload.py`, `startklart/rules/fasad.py`, `startklart/generators/kundguide_layout.py`, `config/testfastigheter.csv`, `.dockerignore`, `data/regler/`, `_sparrar/`, `inbox/dop/`, `migrations/`, `logs/`, `output/ko/`, `output/korningar/`, `output/granskning/`, `config/kommun_register.csv`, `config/playwright_origins_bas.txt`, `config/playwright_mcp.json`).

### Säkerhetshook
- `tests/test_hook_sakerhet_413.py:371` — fixtur anger `file_path: 'CLAUDE.md'` (används för att pröva att vanlig filredigering släpps igenom av säkerhetshooken). Ingen rad i CLAUDE.md läses. Ingen påverkan på innehåll.

### Statustest
- `tests/test_docs_storlek.py:33-49` — läser STATUS.md, inte CLAUDE.md. Ingen påverkan.
- `scripts/hooks/kontrollera_rapport.py:425-433` — läser STATUS.md och söker `Session <NNN>`. Ingen påverkan på CLAUDE.md.

## Avsnittsrubriker som inte får flyttas eller byta namn

- `## Referensfiler` — läses av `tests/test_docs_storlek.py` (test_alla_referensfiler_finns).
- `## Avslutsrapport` — nämns ordagrant i felmeddelandet i `scripts/hooks/kontrollera_rapport.py:585`.

## Rader i CLAUDE.md som läses/refereras externt

- `Produktion kor commit ...` — rutinmässigt uppdaterad rad; nämns inte i kod/tester idag (bara i STATUS/arkiv/session-anteckningar). Behålls ordagrant för rutinens skull.
- Tabellen i `## Referensfiler` — rader `` `docs/ref/<fil>.md` `` läses av test; tabellen behålls i CLAUDE.md.
- `## Hooks` / `## Kön` — nämns i prompter/spec men inte i kod; flyttas till skills.

## Deploy-/natt-specar och docs/ref som hänvisar till avsnitt i CLAUDE.md

- `docs/ref/ko.md` — Nämner CLAUDE.md implicit via `_FORBJUDET`, DEPLOY_GODKAND, specmall, utloggning. `Specmall: docs/ref/ko.md.` står i dagens CLAUDE.md rad 219.
- `docs/ref/eldstad_mejl.md`, `kommuner_byggr.md`, `produktregister_dop.md`, `lantmateriet.md`, `frontend.md`, `tester.md`, `mappstruktur.md`, `sok_adress_utredning.md` — alla listade i `## Referensfiler`.
- Natt-specar i `output/spec/*.md` nämner regelmässigt `CLAUDE.md`-regler och avsnittsnamn (`## Avslutsrapport`, `## Kön`) i prosa; ingen maskinell slagning.

BASLINJE
