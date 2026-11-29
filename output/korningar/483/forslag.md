`test_steg3_355.py::test_mobil_klick_pa_eldstad_zoomar_in_utan_att_flytta` och
`test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`
fallar nar `test_samtidighet_476` kors parallellt via xdist mot samma server
(samma monster som 482). Infrastrukturen hittar inte en konflikt, men testerna
bor markeras med `@pytest.mark.xdist_group` sa de kors seriellt mot samma server.
Chrome-preflight faller systematiskt (sedan session 446). Antingen laga preflighten
eller skriv en separat Playwright-smoke som inte beror pa example.com (anvand
startklart.ai direkt).
Fasadritning har `Vedspisar` inte i texten men ocksa inte explicit fasad-innehall
(e-tjansten i (a)/(b) visade inte en synlig fasadritning-forhandsvisning). Overvag
att lagga till en /api/eldstad/forhandsvisning som kundflodet kan testa utan
fullstandig generering.
