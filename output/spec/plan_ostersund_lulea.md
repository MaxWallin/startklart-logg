# Plan: Östersund (2380) och Luleå (2580) i eldstadsflödet — Max 2026-11-19 18:45

1. 568 (kö, efter deploy 565h, ~20 min): kartlägg kodsidan — listor, kommunkrav, guidetexter, byggnads-/kartdata, tester som antar fem kommuner. Bara läsning.
2. I kväll med Max vid datorn (inloggat läge, BankID): Claude styr webbläsaren, Max legitimerar sig. Per kommun: e-tjänstens URL och steg (ärendetyp, fastighet, åtgärd 'eldstad', frågor, bilagerubriker, sökande, fakturamottagare, medsökande). Inget skickas, inga personuppgifter sparas. Resultat: output/spec/kartlaggning_2380_2026-11-19.md och kartlaggning_2580_2026-11-19.md (samma format som 0162).
3. Publika krav per kommun (Claude, webben): checklista/handlingar för eldstad, kontrollplan-krav, avgift/taxa, krav på intyg från skorstensfejare/brandskydd.
4. 569 (kö): implementation — PILOTKOMMUNER + kommunkrav + guidetexter + 422-text + data för 2380/2580 + tester (exakt sju kommuner). Testfastighet per kommun.
5. Max: ev. beställning/hämtning av Lantmäteridata (enligt 568), beslut om guidetexter.
6. Deploy med Max Godkänns.
