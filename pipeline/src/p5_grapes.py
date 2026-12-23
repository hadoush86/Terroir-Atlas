"""P5: the 29 pages whose At a glance grapes did not agree with their own official text, each read by hand (23 Dec 2026).

ORDER   the grapes the page's own rules (MASAF disciplinare art. 2, or the PGI rules in data/somm) set by share come first;
        no grape is added to or taken off the list.
LEAD    the grapes named by the rules, where the EU list of main grapes leaves one of them out or adds dozens more.
NO_LEAD the rules give no share to any grape across the wines, so the page says so instead of showing the first three of a list.
KEEP    checked, page already right.
Rerunnable; prints before -> after. Usage: python3 pipeline/src/p5_grapes.py [--write]"""
import json, sys, os
R = os.path.join(os.path.dirname(__file__), '..', '..')
ORDER = {
 'it-langhe': (['nebbiolo', 'barbera-nera', 'dolcetto'], 'rosato and rosso passito: Barbera, Dolcetto or Nebbiolo; each also a wine of its own at 85%'),
 'it-piemonte': (['barbera-nera', 'cortese', 'nebbiolo'], 'rosso: Barbera, Nebbiolo, Dolcetto, Freisa, Croatina 60%; bianco: Cortese first, 60% with three others'),
 'it-val-di-cornia': (['vermentino', 'sangiovese', 'ansonica'], 'bianco Vermentino 50%; rosato Sangiovese 40%; Ansonica dry and passito 85%'),
 'it-val-d-arno-di-sopra': (['merlot-noir', 'chardonnay-blanc', 'sangiovese'], 'rosso Merlot 40-80%; bianco Chardonnay 40-80%; rosato spumante Sangiovese 85%'),
 'it-colli-berici': (['merlot-noir', 'garganega', 'garnacha-tinta'], 'rosso Merlot 50-65% and Tai rosso 20%; bianco Garganega 30-60%; Barbarano all Tai rosso'),
 'it-colli-euganei': (['merlot-noir', 'cabernet-sauvignon', 'garganega'], 'rosso Merlot and/or the Cabernets and Carmenere; bianco Garganega 30%'),
 'it-bagnoli-di-sopra': (['raboso-piave', 'merlot-noir', 'chardonnay-blanc'], 'Friularo and spumante Raboso Piave 90%; rosso Merlot 15-60%; bianco Chardonnay 30%'),
 'it-valdadige': (['schiava-grossa', 'lambrusco-a-foglia-frastagliata', 'pinot-blanc'], 'rosso Enantio and/or Schiava 50%; bianco Pinot bianco first of its list'),
 'it-colli-di-conegliano': (['manzoni-bianco', 'marzemino', 'merlot-noir'], 'bianco Manzoni bianco 30%; Refrontolo Marzemino 95%; rosso Merlot 10-40%'),
 'it-portofino': (['vermentino', 'genovese', 'ciliegiolo'], 'bianco Vermentino and Bianchetta Genovese 60%; rosso Ciliegiolo and Dolcetto 60%'),
 'it-colli-di-faenza': (['cabernet-sauvignon', 'chardonnay-blanc', 'sangiovese'], 'rosso Cabernet Sauvignon 40-60%; bianco Chardonnay 40-60%; Sangiovese 100%'),
 'it-lamezia': (['greco', 'gaglioppo', 'greco-nero'], 'bianco Greco 50%; rosso Gaglioppo and Magliocco 35-45%, Greco nero and Marsigliana 25-45%'),
 'it-ostuni': (['impigno', 'zlatarica-vrgorska', 'cinsaut'], 'bianco Impigno 50-85%, Francavidda 15-50%; Ottavianello 85%'),
 'it-cerveteri': (['trebbiano-toscano', 'sangiovese', 'montepulciano'], 'bianco Trebbiano toscano 50%; rosso Sangiovese and Montepulciano 60%'),
 'it-val-d-arbia': (['trebbiano-toscano', 'malvasia-bianca-lunga', 'sangiovese'], 'bianco Trebbiano toscano and Malvasia bianca lunga; rosato Sangiovese 50%'),
 'it-montenetto-di-brescia': (['marzemino', 'merlot-noir', 'chardonnay-blanc'], 'red list opens with Marzemino; novello Marzemino, Merlot, Sangiovese 70%; white list opens with Chardonnay'),
}
LEAD = {
 'it-contea-di-sclafani': (['Catarratto', 'Nero d’Avola', 'Perricone'], 'bianco Catarratto 95%; rosso Nero d’Avola and Perricone 0-100%'),
 'it-camarro': (['Ansonica', 'Sangiovese'], 'the only two grapes its wines may name, 85% each'),
}
NO_LEAD = ['it-veneto', 'it-friuli-colli-orientali', 'it-sant-antimo', 'it-vallagarina', 'it-vigneti-delle-dolomiti', 'it-daunia', 'it-locride', 'it-collina-del-milanese', 'it-frusinate']
KEEP = {'it-greco-di-bianco': 'Greco bianco 95% is VIVC Malvasia Dubrovacka, as the page says', 'es-navarra': 'the 100% Moscatel is one fortified wine; the main list is the official one'}
NAMES = {'it-portofino': {'genovese': 'Bianchetta Genovese', 'vermentino': 'Vermentino'}, 'it-val-di-cornia': {'sangiovese': 'Sangiovese'}, 'it-val-d-arno-di-sopra': {'sangiovese': 'Sangiovese'},
         'it-val-d-arbia': {'sangiovese': 'Sangiovese'}, 'it-colli-berici': {'garnacha-tinta': 'Tai Rosso'}, 'it-valdadige': {'lambrusco-a-foglia-frastagliata': 'Enantio'}}  # as art. 2 writes them
assert len(ORDER) + len(LEAD) + len(NO_LEAD) + len(KEEP) == 29
write = '--write' in sys.argv
def load(p): return json.load(open(os.path.join(R, p), encoding='utf8'))
for i in [*ORDER, *LEAD, *NO_LEAD]:
    p = f'data/regions/{i}.json'; raw = open(os.path.join(R, p), encoding='utf8').read(); r = json.loads(raw); g = r['grapes']; old = g['principal'][:3]; n = sorted(g['principal'])
    if i in ORDER:
        o = ORDER[i][0]; assert all(x in g['principal'] for x in o), (i, o)
        g['principal'] = o + [x for x in g['principal'] if x not in o]; g['order_basis'] = ORDER[i][1]; new = o
    elif i in LEAD: g['lead'] = LEAD[i][0]; g['order_basis'] = LEAD[i][1]; new = g['lead']
    else: g['no_lead'] = True; new = 'no single lead grape'
    g['spec_names'].update(NAMES.get(i, {}))
    assert sorted(g['principal']) == n
    print(i, old, '->', new)
    if write:
        ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
        s = json.dumps(r, ensure_ascii=False, indent=ind) if ind else json.dumps(r, ensure_ascii=False, separators=(',', ':'))
        open(os.path.join(R, p), 'w', encoding='utf8').write(s + ('\n' if raw.endswith('\n') else ''))
