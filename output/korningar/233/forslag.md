**Dra ur `networkidle` ur alla Playwright-tester** (ersätt till `domcontentloaded` + explicit `wait_for_selector`/`wait_for_function`): gör tester läsbara utan conftest-patch; risk: engångsarbete.
**Flytta `<script src='.../leaflet.js'>` till bottom + `defer`** i `static/index.html` så första sidvy inte blockeras av CDN: snabbare första laddning för kunden; risk: ingen (`L.*` används bara efter interaktion på karta-steget).
**Lägg `/favicon.ico` i `static/`**: tar bort 404 i serverlogg och tjat i Playwright-konsol; enkel kosmetik.
