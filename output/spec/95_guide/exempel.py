import sys
from kundguide_layout import rita_kundguide

def data(kort=False):
    steg = [
        {'rubrik': 'Öppna e-tjänsten och logga in', 'text': 'Logga in med BankID.', 'lank': True},
        {'rubrik': 'Välj fastighet', 'text': 'Din fastighet visas automatiskt när du loggat in. Klicka Nästa.'},
        {'rubrik': 'Peka ut byggnad på kartan', 'text': 'Peka ut byggnaden/området på kartan. Klicka Nästa.'},
        {'rubrik': 'Välj åtgärd', 'text': 'Välj åtgärd i listan (t.ex. <b>Eldstad</b>). Klicka Nästa.'},
        {'rubrik': 'Sökanderoll', 'text': 'Välj <b>Privatperson</b> när frågan dyker upp (efter bilagesteget). Kontrollera e-post och telefon och klicka Nästa.'},
        {'rubrik': 'Fyll i uppgifter', 'text': 'Fyll i följande värden i formuläret:', 'tabell': {
            'huvud': ('Fråga i e-tjänsten', 'Skriv så här'),
            'rader': [
                ('Vad vill du göra?', 'Installation av eldstad eller rökkanal'),
                ('På vilken typ av byggnad ska ändringen utföras?', 'Enbostadshus'),
                ('Märke och modell på eldstaden eller rökkanalen', 'Contura i8'),
                ('Vikt på eldstaden', '100 kg'),
                ('Vem eller vilket företag som utför installationen', 'Testfirma (Test Montör)'),
                ('Om det finns några tilluftsintag på grannhus som kan störas av röken', 'Nej – ingen bostadsbyggnad inom 10 m enligt Lantmäteriets byggnadsdata (beräknat avstånd 13,8 m)'),
                ('Påverkas fasad av installationen eller ändringen?', 'Nej'),
            ]}},
        {'rubrik': 'Ladda upp handlingar', 'text': 'Ladda upp filerna i rätt bilagefält i e-tjänsten:', 'tabell': {
            'huvud': ('Fält i e-tjänsten', 'Fil från mejlet'),
            'rader': [
                ('Situationsplan', ['1_Situationsplan.pdf']),
                ('Planritning', ['2_Planritning.pdf']),
                ('Fasadritning', ['Saknas — kontakta din montör'], 'saknas'),
                ('Övriga filtyper', ['3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']),
            ]}},
        {'rubrik': 'Granska och skicka in', 'text': 'Kontrollera uppgifterna och klicka <b>Skicka in</b>. Du får en bekräftelse via e-post från kommunen.'},
    ]
    d = {
        'rubrik': 'Så lämnar du in din anmälan',
        'undertext': ['Anmälan om eldstad / rökkanal', 'Täby kommun', 'Lahäll 12:9'],
        'piller': ['Tar cirka 10–15 minuter', 'Du behöver BankID', '4 filer att ladda upp'],
        'filer': ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf'],
        'montor': {'namn': 'Test Montör', 'firma': 'Testfirma', 'telefon': '070-000 00 00', 'epost': 'info@startklart.ai'},
        'etjanst_url': 'https://service.taby.se/TAB-BYGG-PBL',
        'steg': steg,
        'tidslinje': ['Anmälan inlämnad', 'Startbesked', 'Installation', 'Slutbesked ansökan', 'Slutbesked'],
        'fotnot': 'Guiden är ett hjälpmedel från StartKlart. Kommunernas e-tjänster kan ändras — StartKlart garanterar inte att e-tjänsten ser ut exakt så här.',
    }
    if kort:
        d['steg'] = [steg[0], steg[3], steg[6], steg[7]]
        d['noter'] = ['Kommunen kan begära kompletteringar. Svara via e-tjänsten under Mina ärenden.', 'Sotarens intyg skickas in efter installationen, innan du får slutbesked.']
    return d

print(rita_kundguide('demo_taby.pdf', data()))
print(rita_kundguide('demo_kort.pdf', data(True)))
