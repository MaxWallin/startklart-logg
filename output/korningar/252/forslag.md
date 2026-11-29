Lagga `logs/STOPP` i `.gitignore` finns redan; overvag att lata `scripts/baslinje.py` utan `--head` endast skriva STOPP i ett `--strikt`-lage sa att en manuell "visa HEAD"-korning (som den som fallit i session 243, 244, 246) inte skriver STOPP och sedan sparrar hooken.
`scripts/granska.py` kan sortera fallna kommandon pa cmd forst och sedan tid, sa att samma kommando som fallit flera ganger samlas i granskningen.
En snabb avstamning av `requests`/`httpx`-anrop i `scripts/`-tradet mot regeln `Stang aldrig av TLS-verifiering` kan automatiseras med en `tests/test_tls.py` som grep:ar efter `verify=False` och `CERT_NONE` i spar av skriptfiler.
HEAD lokalt: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
origin/main: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
VPS: ej kontrollerad
