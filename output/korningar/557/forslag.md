Natten visade inga fall i isolation: instabiliteten ar troligen svitberoende (globalt tillstand, parallellitet, CPU-tryck). Prioriterade atgardsforslag staar i output/kartlaggning_557/resultat.md (seriell markering, hojd Playwright-timeout for just dessa 4 filer, CPU-isolering i CI). Inga av forslagen kraver testandring utan Maxs godkannande.
Overvag att installera pytest-randomly i dev/CI saa nattens matning kan koras med fast seed och reproduceras.
Produktionskodens ovriga example.se-forekomster: `grep example.se startklart/` gav inga traffar. Tests/-filerna rors inte, enligt specen.
