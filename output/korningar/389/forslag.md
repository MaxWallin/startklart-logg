Undersok vilka nya tester som gav fler skipped sedan deploy 381 (deploy 381: 9 skipped; nu 11). Hojs grans i spec eller rattas skipped-regeln? Nytta: slippa falsklarmande STOPP. Risk: gomma faktiska skipp.
Faktaruta-rokror-387-tester, rivnings-flygbild-tester och pdf_layout_370-tester star for de flesta skippen. Kolla om de kan villkoras pa KARTBAKGRUND=flygbild snarare an skippade direkt. Nytta: tydligare testbild. Risk: tester som vaxlar varde.
Overvag en pre-deploy-smoke som blockerar deploy redan vid svit utan att vanta 19 minuter — t.ex. kor den granska baslinje + diff-stat forst, och kor sviten parallellt. Nytta: snabbare STOPP. Risk: parallellitet kan maskera serverkonflikter.
--
HEAD lokalt: 35dbb31
origin/main: 35dbb31
VPS: 5d78f10 (deploy EJ KORD — IX git pull mot server kordes inte)
