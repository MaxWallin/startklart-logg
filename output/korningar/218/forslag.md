Hamta anvisningarna direkt fran `jotul.com`/`intl.jotul.com` for de
40 serier som blockeras av Cloudflare Turnstile pa nobb.no — Jotuls
egna sidor har ingen captcha pa produktsidor.
`inbox/dop/jotul/` har redan ~40 cachade PDF:er med Jotul-namn
(bl.a. `jtul-f-100-eco2-ll.pdf`, `jtul-f-105-b.pdf`,
`jtul-f-134.pdf`, `jtul-f-200-v2.pdf`, `jtul-f-500-eco.pdf`,
`jtul-f-520-high-top.pdf`, `jtul-f-620-b.pdf`, `jtul-i-320.pdf`).
En separat utredning kan verifiera om de ar Jotul-FDV och tillfora
dem manuellt i `inbox/dop/jotul/nobb_dokument.csv`.
Infora en `playwright-stealth`-liknande fingerprint-mitigation ar
INTE motiverat (specen forbjuder captcha-kringgaende); fokusera i
stallet pa (a) manuell nobb-sok av Max + inklistring av GUID:er,
eller (b) tillverkarens publika PDF-URL direkt.
--
HEAD lokalt: `2d27475fe5b8426e1981614ea131d853f4c6270b`
origin/main : `2d27475fe5b8426e1981614ea131d853f4c6270b`
VPS         : ej kontrollerad
