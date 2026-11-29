Deploya session 178 + 179 tillsammans och mat generate-tiden i produktion
for att bekrafta forvarm-vinsten. Fler mojliga kommuner (0162, 0188) som
stresstest fore pilotstart.
Lagg till `fetch_ortofoto`-cache pa disk (TIFF + transform.json per bbox,
TTL 24 h) sa cachen overlever processomstart. Spar `_ortofoto` aven
forsta generate efter deploy. Risk: diskutrymme — en TIFF per fastighet
ar ca 500 kB.
Spara forvarms-latensen i `logs/forvarm.log` (timestamp + ms per del) sa
man ser nar forvarm hinner klart innan generate anropas. Risk: extra I/O.
