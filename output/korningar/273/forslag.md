Playwright-smoke-test som gar hela eldstad-flodet (start -> steg 3) och verifierar att rokror-rutan visas/doljs enligt reglerna; skulle ha fangat test_seg_rokror_klick_130_sedan_150-regressionen tidigare.
scripts/pilotklart.py har flera brittle beroenden pa mockade LM-returvarden; dokumentera i docs/ref/ vilken mock-setup som matrikens etjanst_falt_med_id hangar pa, eller flytta till en konfig-fil per kommun.
Gemensam helper fdAppendMontor(fd, kundflode) sa att eldGenerate och _byggFormData delar logiken for vilka montor-falt som skickas; nu dubbleras if (_KUNDFLODE !== true) pa tva stallen.
