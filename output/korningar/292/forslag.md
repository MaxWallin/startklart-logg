doGenerate i rivning.js ignorerar HTTP-status fran /api/generate/materialinventering (visar `Klar` aven vid 422) — bor kolla `r.ok` innan `.className = 'doc-item ready'` sa att felet syns bredvid filnamnet, inte bara via varningsrutan nedanfor.
E2e-test som gar hela rivningsflodet mot nystartad server utan materialsteget och verifierar `saknade_handlingar` i API-svar + varning i DOM — nuvarande test anropar `_rvVisaSaknade` direkt.
`pilot-kodruta` och `pilot-info` har nu identisk inline-styling — bor extraheras till en gemensam CSS-klass istallet for upprepad inline-styling.
HEAD lokalt: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
origin/main: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
VPS: ej kontrollerad.
