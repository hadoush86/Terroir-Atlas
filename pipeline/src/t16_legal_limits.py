"""Legal limits of eight areas abroad (30 Dec 2026, owner approved: "Yes, correct them").

These pages said that no yield, alcohol or ageing rules are published while another part of the same page gave such
limits. `legal_limits` in the region file now holds the limits the page already gave, each with its official source, and
app/panel.js shows them under "Legal rules and ageing" (Expert only). `note` names what the same document also sets and
the page does not give yet, so the short list never reads as complete. Every line was read again at its source on
30 December 2026: the EU register documents, and for Vale dos Vinhedos the rule book in
pipeline/raw/br_inpi/cadernos/br-vale-dos-vinhedos.txt, Arts. 3 and 5.
Safe to run again: every value is set, not appended.
"""
import json

from batch9_usa import ROOT

ACC = '2026-12-30'
EC = 'European Commission, DG AGRI (eAmbrosia)'


def eu(no, title, publisher=EC):
    return [{'url': f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{no}',
             'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}]


def rows(src, *pairs):
    return [{'term': t, 'text': x, 'src': src} for t, x in pairs]


L = {}
for rid, name, no in (('at-bergland', 'Bergland', 21694), ('at-steirerland', 'Steirerland', 21669), ('at-weinland', 'Weinland', 27951)):
    L[rid] = {'rows': rows(eu(no, f'Single document for {name}, EU register of geographical indications (eAmbrosia)'),
                           ('Ripeness', 'The grape juice must reach at least 14° on the Klosterneuburg must scale, which equals 8.7% alcohol.'),
                           ('Alcohol', 'At least 8.5% in the wine.'),
                           ('Acidity', 'At least 4 g/L.')),
              'note': 'The same document also sets a maximum yield, which this page does not give yet.'}
for rid, name, no in (('gb-english-regional', 'English Regional', 11300), ('gb-welsh-regional', 'Welsh Regional', 10600)):
    L[rid] = {'rows': rows(eu(no, f'Single document for {name}, EU register of geographical indications (eAmbrosia)'),
                           ('Alcohol, still wine', 'At least 8.5% actual alcohol; total alcohol must not exceed 15%.'),
                           ('Acidity, still wine', 'At least 4 g/L, expressed as tartaric acid.'),
                           ('Pressure, sparkling wine', 'At least 3.5 bar.')),
              'note': 'The official description on this page also gives the limits for volatile acidity, sulphur dioxide, copper and iron. '
                      'The same document sets a maximum yield and a minimum alcohol for sparkling wine, which this page does not give yet.'}
L['mt-maltese-islands'] = {
    'rows': rows(eu(11088, 'Single document for Maltese Islands, EU register of geographical indications (eAmbrosia)'),
                 ('Alcohol, white and rosé', 'At least 10.0% natural and 10.5% total alcohol, except wines from Girgentina and Ġellewża grapes.'),
                 ('Alcohol, red', 'At least 10.5% natural and 11.0% total alcohol, except wine from Ġellewża alone.'),
                 ('Alcohol, Girgentina and Ġellewża', 'At least 9.5% natural alcohol, except liqueur wine. Wine from Ġellewża alone needs at least 10.5% total alcohol.'),
                 ('Volatile acidity', 'At most 1.2 g/L for reds and 1.0 g/L for whites and rosés.')),
    'note': 'The same document also sets maximum yields, which this page does not give yet.'}
CADERNO = [{'url': 'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/ValedosVinhedosDO.pdf',
            'title': 'Caderno de Especificações Técnicas, D.O. Vale dos Vinhedos, Arts. 3 and 5',
            'publisher': 'INPI, Instituto Nacional da Propriedade Industrial (Brazil)', 'accessed': ACC, 'tier': 'official'}]
L['br-vale-dos-vinhedos'] = {
    'rows': rows(CADERNO,
                 ('Maximum yield', '10 t/ha for still wine and 12 t/ha for sparkling wine.'),
                 ('Ageing, red', 'At least 12 months before sale, counted from 1 March of the harvest year.'),
                 ('Ageing, sparkling', 'At least 9 months on the yeast.'),
                 ('Wood', 'Oak barrels only, where wood is used.')),
    'note': 'The same rule book also sets a minimum alcohol, which this page does not give yet.'}
L['cn-yantai-pu-tao-jiu'] = {
    'rows': rows(eu(65627, 'Technical specifications for registration of geographical indication: Yantai Pu Tao Jiu (Yantai Wine)',
                    'Yantai Municipal Government / AQSIQ, via European Commission eAmbrosia'),
                 ('Origin of the grapes', 'At least 85% grown in Yantai; the wine is made within Yantai.'),
                 ('Ageing, wine called “aged”', 'More than 24 months in oak barrels for reds and more than 18 months for whites.')),
    'note': 'The same document also sets a minimum alcohol, which this page does not give yet.'}

if __name__ == '__main__':
    for rid, v in L.items():
        p = ROOT / f'data/regions/{rid}.json'
        old = p.read_text('utf8')
        d = json.loads(old)
        d['legal_limits'] = v
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if old.endswith('\n') else ''), 'utf8')
    print(f't16: legal limits on {len(L)} pages')
