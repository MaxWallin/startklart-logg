Ihopslagningen av natt/2026-10-19b behover goras om innan nasta startsida-andring. En uppfoljande spec kan antingen (a) gora merge och Session N-rubrikuppdatering i STATUS.md atomiskt i samma kommit, sa test_senast_uppdaterad_session_har_egen_rubrik aldrig ser halvt tillstand, eller (b) lata merge-sessionens svit undanta det testet.
Spec HK for session 197 forutsatte att session 196 lyckades utan att pricka av det (preconditionen hangde pa en tidigare STOPP-session). En skript-check som laser output/korningar/<N-1>/rapport.md och vagrar lagga ut nasta prompt i kon om foregaende rapport inleds med STOPP kunde ha fangat detta innan 197 startade.
baslinje.py tar `--head <sha>` som flagga; i session 196s logg syns ett `python3 scripts/baslinje.py 98e3a1a` (utan `--head`) som faller med argparse-standardutskrift. En kort instruktionsrad i felmeddelandet skulle minska risken for just den typ av fel.
HEAD lokalt: 98e3a1aefc158beb870ecf0510b9def67f06b985
origin/main: 98e3a1aefc158beb870ecf0510b9def67f06b985
VPS: ej kontrollerad
