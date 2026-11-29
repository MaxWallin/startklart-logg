# Kort granskning session 292

## COMMITS
e23dbfd feat(session292): rivning varnar nar materialinventering saknas; startsidans tva pilotrutor blir en

## FALLNA KOMMANDON
- 2026-10-27T08:43:43Z exit=2 grep -rn resolve\\\|resolver\\\|materialinventering startklart/mejl/ startklart/rules/ startklart/resolver/
- 2026-10-27T08:44:00Z exit=2 grep -rn handlingspaket\\\|_resolver\\\|resolve_legal_type\\\|resolve\\\( startklart/routes/rivning.py startklart/merge.
- 2026-10-27T08:55:08Z exit=1 python3 output/korningar/292/skarmbilder.py
- 2026-10-27T08:55:54Z exit=1 python3 scripts/chrome_preflight.py
- 2026-10-27T08:58:01Z exit=1 python3 output/korningar/292/skarmbilder.py
- 2026-10-27T09:48:27Z exit=1 python3 -m pytest tests/test_rivning_varning_pilotruta_292.py -q
- 2026-10-27T11:09:56Z exit=1 lsof -i:8000
- 2026-10-27T11:11:16Z exit=1 lsof -i:8000

## SVITEN
- 2026-10-27T09:44:48Z  5 skipped (hel svit)
- 2026-10-27T09:46:50Z  5 skipped (hel svit)
- 2026-10-27T09:48:27Z  5 skipped (hel svit)
- 2026-10-27T09:50:13Z  5 skipped (hel svit)
- 2026-10-27T09:54:16Z  5 skipped (hel svit)
- 2026-10-27T10:28:31Z  5 skipped (hel svit)
- 2026-10-27T10:30:34Z  5 skipped (hel svit)
- 2026-10-27T10:31:10Z  5 skipped (hel svit)
- 2026-10-27T10:31:27Z  5 skipped (hel svit)
- 2026-10-27T10:33:10Z  5 skipped (hel svit)
- 2026-10-27T10:37:42Z  5 skipped (hel svit)
- 2026-10-27T10:39:55Z  5 skipped (hel svit)
- 2026-10-27T10:42:06Z  5 skipped (hel svit)
- 2026-10-27T10:44:15Z  5 skipped (hel svit)
- 2026-10-27T10:46:18Z  5 skipped (hel svit)
- 2026-10-27T10:46:22Z  5 skipped (hel svit)
- 2026-10-27T10:48:29Z  5 skipped (hel svit)
- 2026-10-27T10:52:44Z  5 skipped (hel svit)
- 2026-10-27T11:07:44Z  2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
- 2026-10-27T11:09:49Z  2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
- 2026-10-27T11:11:21Z  2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
- 2026-10-27T11:14:05Z  2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
- 2026-10-27T11:16:14Z  2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rivning_varning_pilotruta_292.py (ny)
- Edit tests/test_rivning_varning_pilotruta_292.py (ny)
  + ny: assert _logga_in(page, 'warn292s') == 200

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WG — Baslinje
Status: OK. Nyckelord: BASLINJE.
## WH — Rivning: lista och varna
Status: OK. Nyckelord: materialinventering.
## WI — En pilotruta
Status: OK. Nyckelord: pilotruta.
## WJ — Tester och avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. doGenerate i rivning.js ignorerar HTTP-status fran /api/generate/materialinventering (visar `Klar` aven vid 422) — bor kolla `r.ok` innan `.className = 'doc-item ready'` sa att felet syns bredvid filnamnet, inte bara via varningsrutan nedanfor.
2. E2e-test som gar hela rivningsflodet mot nystartad server utan materialsteget och verifierar `saknade_handlingar` i API-svar + varning i DOM — nuvarande test anropar `_rvVisaSaknade` direkt.
3. `pilot-kodruta` och `pilot-info` har nu identisk inline-styling — bor extraheras till en gemensam CSS-klass istallet for upprepad inline-styling.
HEAD lokalt: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
origin/main: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
VPS: ej kontrollerad.
