Rotorsak till 25 "query.request Field required" bor utredas i 631 AXQ (startklart/routes). Sannolik orsak: `request: Request`-parameter utan `from fastapi import Request` eller med dubbel-import. Pafallande att bade kundflode- och mejl-endpoints paverkas → centralt stalle (middleware eller dependency).
`test_cacheversion_519` blockerar deploy sa lange static/index.html:s `?v=20261123` inte bumpas efter senaste JS/CSS-commit (20261125). Bump i egen patch fore nasta deploy.
Fallna tester bor rattas i en separat session fore ny deploy av skyddet.
