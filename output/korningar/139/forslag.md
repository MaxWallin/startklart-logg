Lägg `conftest.py` i `tests/` som automatiskt rullar tillbaka `STARTKLART_REPO`/`STARTKLART_PORT` mellan tester, så ingen enskild testförfattare behöver komma ihåg monkeypatch — samma typ av läckage kan annars drabba framtida tester.
Lägg till rotation av `output/ko/vakt.log` (t.ex. 10 MB → arkiv) i vakten eller via launchd, så loggen inte växer obegränsat under flera månader.
