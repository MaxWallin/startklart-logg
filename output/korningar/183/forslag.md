Lägg till en pre-commit-regel som kräver att rubrikradens 'Session N' matchar 'Senast uppdaterad: ... (session N)' i STATUS.md, så 182-liknande fel aldrig når commit.
Vid session som bygger vidare på en ocommittad föregående: använd formatet 'Session 182 (slutför 180)' redan i spec-mallen, så rubriken aldrig får dubbelsiffror som bryter `test_senast_uppdaterad_session_har_egen_rubrik`.
