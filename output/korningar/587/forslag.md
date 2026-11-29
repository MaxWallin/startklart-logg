svit.sh kor `ps -E` som ar BSD/macOS-flaggan. Pa Linux (VPS) finns `-E` inte;
dar returnerar `ps -E -p ... -o command=` tomt stderr och grep matchar inte,
sa vagran missar men ingenting hangs. Vill man att vagran ska fungera lika pa
Linux kan man las `/proc/<pid>/environ`. Lamnas orort for natten.
Backlog prio 2 (583-regression): 17 fel i fas A nar lokal KUNDFLODE=1-server
redan lyste. Denna vagran forhindrar den regressionen.
