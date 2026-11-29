Alla tre mapparna (647_648, 651, 666) ar nu bevisade INNE i main och arkiverade. Beslutsloggen i docs/arkiv/beslutslogg_2026-10.md kan uppdateras med referens till denna rapport.
Det kvarvarande skillnaden i parkerat_651/konstruktionshandling.py (saknar BANNER_TEXT_OKAND_VIKT) och i tests ar artefakter av iterativ utveckling - alla relevanta rader ar inne i main.
`var _trosk = 400;` ar enda icke-cache-busting-rad som saknas, och det ar en medveten borttagning i d74fe11 (Ko 663) till forman for server-regeln.
Hjalpscriptet output/korningar/677/jamfor.py kan aterovanvandas i framtida arkiveringssessioner.
