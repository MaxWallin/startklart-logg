Granska.py-sektionen `SKIPPADE` kunde listas med testnamn (inte bara antal) ur pytest-utdata, så det räcker att läsa granskningen för att se vilken test som skippas.
`scripts/baslinje.py` kunde defaultat `--head` till `git rev-parse HEAD` när flaggan saknas, så att en kontroll av ren arbetskatalog kan köras utan att behöva skriva HEAD-sha varje gång.
