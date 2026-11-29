Hook-regeln `_tar_bort_assert` i `scripts/hooks/sparra_kommando.py` sparrade i session 532 assert-andringar i precis de tre tester som spec beskrev som "hardkodar gamla betydelsen", eftersom promten inte namngav dem i `Tillatna testandringar:`. Session 534 behovdes bara for att en strangare regelefterlevnad avkrockade produktionskod fran testerna. Overvagande: andra spec-mallen sa `Tillatna testandringar:` alltid listar varje berord testfil ordagrant (robust mot hookens `[,\s]+`-split som bara accepterar `tests/<fil>.py`-form).
532-rapporten namnde att per-sida-textraden och pilen bade skriver `< 1 m` nar avstand saknas (dubbel information). Session 534 anpassar bara testet, inte produktionskoden. Overvagande: andra beteendet sa textraden bara skrivs for sidor med konkret avstand, eller valj kompassriktning i pil-etiketten vid saknat avstand. Kraver spec-godkannande.
--
HEAD lokalt: `23577eaff2baf749123a004cc015ab6dc6f2de22`
origin/main: `23577eaff2baf749123a004cc015ab6dc6f2de22`
(VPS ej kontrollerad)
