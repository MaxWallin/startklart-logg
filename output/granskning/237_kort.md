# Kort granskning session 237

## COMMITS
109c826 feat(session237): nytt steg Material i byggnaden fyller Materialinventeringen i rivningsflodet

## FALLNA KOMMANDON
- 2026-10-21T12:47:02Z exit=1 python3 -m pytest tests/test_rivning_materialsteg_237.py tests/test_materialinventering_235.py tests/test_beteckning_for
- 2026-10-21T12:49:03Z exit=1 python3 -m pytest tests/test_rivning_fasad_foto.py tests/test_rivning_karta_236.py tests/test_rivning_zip_229.py tests/t
- 2026-10-21T13:31:31Z exit=1 ps -p 34617 -o pid\,etime
- 2026-10-21T13:36:41Z exit=1 python3 -m pytest tests/test_rivning_fotosteg_230.py tests/test_rivning_materialsteg_237.py tests/test_rivning_heltal_sn
- 2026-10-21T14:11:46Z exit=1 ps -p 37782 -o pid\,etime
- 2026-10-21T14:14:26Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-21T13:31:31Z  1 skipped (hel svit)
- 2026-10-21T14:11:45Z  2483 passed, 1 skipped, 54 warnings in 2026.64s (0:33:46)

## TESTANDRINGAR
- Write tests/test_rivning_materialsteg_237.py (ny)
- Edit tests/test_rivning_materialsteg_237.py (ny)
  - gammal: assert "id='wp5'" in riv
  - gammal: assert "id='wp6'" in riv
  + ny: assert "id='wpm'" in riv
- Edit tests/test_rivning_materialsteg_237.py (ny)
  - gammal: assert fel1['paWp5'], 'skulle stanna pa wp5'
  + ny: assert fel1['paWpm'], 'skulle stanna pa wpm'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NM — baslinje
## NN — steget och PDF:en
## NO — kontroll i webbläsaren
## NP — avslut

## FORSLAG
1. **Rivningsplanens farligt-avfall-del läser kundens inventering** (M, Claude): byt `startklart/generators/rivningsplan.py:_material_rows` så att kategorier kunden angett Ja på kompletterar/ersätter schablonerna, och Vet ej lägger till en "verifieras på plats"-rad. Nytta: planen speglar faktiska uppgifter, inte bara schabloner. Risk: schabloner för okända kategorier är fortfarande informativa.
2. **Validering av Återbruk-fältet mot farliga ämnen** (S, Max avgör): varna i UI om kunden skriver "återbrukas" på material som markerats Ja (asbest/PCB/bly). Nytta: skyddar kunden från olaglig återförsäljning. Risk: falsklarm vid tyst Ja + återbruk av annat material.
3. **Zip-ordning + numreringen återspeglar legal_type** (S, Claude): Materialinventering är nu alltid sist. För lov (kulturhist/inom) är det `4_Materialinventering.pdf`, för anmälan `3_Materialinventering.pdf`. En sammanfattning per flöde i `zip_handlingar.py`-rubriken underlättar granskning. Nytta: bättre dokumentationsstruktur. Risk: ändrar filnamn kunden sett tidigare.
