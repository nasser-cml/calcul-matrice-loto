"""Cliqué du jour PMU, calculé automatiquement à partir du programme officiel LONANI (PDF du jour).
Le même pour tout le monde. Écrit donnees/clique.json (sauf si Nasser a déjà mis son cliqué manuel ce jour-là).
Usage : python3 outils/clique_auto.py [AAAA-MM-JJ]"""
import re, os, sys, json, datetime
from collections import Counter
import pdfplumber

ICI = os.path.dirname(os.path.abspath(__file__))
DON = os.path.join(ICI, '..', 'donnees')
SORTIE = os.path.join(DON, 'clique.json')
JOURS = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
JOURNAUX = ('INFOCENTRE', 'ALSACE', 'L’ALSACE', "L'ALSACE", 'TURFOMANIA', 'LE', 'PARIS-TURF', 'OUEST', 'EQUIDIA', 'RMC', 'GENY', 'TIERCE', 'TIERCÉ', 'BILTO', 'WEEK-END', 'VEINARD', 'PROGRÈS', 'PROGRES')


def nums(txt):
    return [int(x) for x in re.findall(r'\d{1,2}', txt) if 1 <= int(x) <= 20]


def lignes(mots, tol=4):
    """Regroupe les mots par ligne (même hauteur)."""
    L = []
    for w in sorted(mots, key=lambda w: (w['top'], w['x0'])):
        if L and abs(L[-1][0] - w['top']) <= tol:
            L[-1][1].append(w)
        else:
            L.append([w['top'], [w]])
    return L


def lire(pdf_path):
    pdf = pdfplumber.open(pdf_path)
    p1 = pdf.pages[0]
    t1 = p1.extract_text() or ''
    w1 = p1.extract_words()
    # --- tableau des partants : N° (colonne de gauche) et cotes (x/1)
    entete = next((w for w in w1 if w['text'] == 'N°'), None)
    y0 = entete['bottom'] if entete else 140
    rangs = [w for w in w1 if w['x0'] < 50 and w['top'] > y0 and re.fullmatch(r'\d{1,2}', w['text'])]
    cotes = [w for w in w1 if re.fullmatch(r'\d{1,3}(?:[.,]\d+)?/1', w['text']) and w['top'] > y0 and w['x0'] < 600]
    cote = {}
    for c in cotes:
        r = min(rangs, key=lambda r: abs(r['top'] - c['top']))
        n = int(r['text'])
        if n not in cote:
            cote[n] = float(c['text'][:-2].replace(',', '.'))
    hd = next((w for w in w1 if w['text'] == 'Dist' and w['top'] < y0 + 5), None)
    xdist = hd['x0'] - 5 if hd else 150
    noms = {}
    for r in rangs:
        n = int(r['text'])
        mm = [w['text'] for w in sorted(w1, key=lambda w: w['x0']) if abs(w['top'] - r['top']) < 4 and 50 < w['x0'] < xdist]
        bon = []
        for x in mm:
            if re.match(r'\d', x):
                break
            if not re.fullmatch(r'D[AP4]|P[AP]', x):
                bon.append(x)
        nom = ' '.join(bon)
        noms[n] = nom.strip()
    # --- en-tête de la course
    g = lambda rx, d='': (re.search(rx, t1, re.I | re.S) or [None, d])[1] if re.search(rx, t1, re.I | re.S) else d
    reunion = re.search(r'R[ée]union\s*(\d+)\s*-\s*Course\s*n°\s*(\d+)\s*-\s*(\d+)\s*partants', t1, re.I)
    depart = re.search(r'D[ée]part\s*:\s*(\d{1,2})\s*h\s*(\d{2})', t1, re.I)
    dist = re.search(r'(\d)[\.\s]?(\d{3})\s*-?\s*m[eè]tres', t1, re.I)
    disc = re.search(r'\b(Attel[ée]|Mont[ée]|Plat|Haies|Steeple|Cross)\b', t1, re.I)
    np_ = re.search(r'Non\s*partants?\s*:\s*([^\n]+)', t1, re.I)
    hip = re.search(r'([A-ZÉÈ\'\- ]{4,})-\s*PRIX', t1)
    ferm = {}
    for jeu in ('PMU', 'LOTO'):
        m = re.search(jeu + r'\s*-\s*Fermeture des kiosques\s*:[^\n]*?à\s*(\d{1,2})\s*h\s*(\d{2})', t1, re.I)
        if m:
            ferm[jeu.lower()] = f'{int(m.group(1))}h{m.group(2)}'
    np_l = [] if not np_ or re.search(r'n[ée]ant', np_.group(1), re.I) else nums(np_.group(1))
    # --- page 2 : presse et classement Geny
    presse, geny = [], {}
    if len(pdf.pages) > 1:
        p2 = pdf.pages[1]
        w2 = p2.extract_words()
        pr = [w['top'] for w in w2 if w['text'] == 'PRONOSTIC']
        lim = min(pr) if pr else 1e9
        for top, ws in lignes(w2):
            ws = sorted(ws, key=lambda w: w['x0'])
            tx = ' '.join(w['text'] for w in ws)
            # pronostics de la presse : nom du journal en colonne du milieu, numéros à droite
            j = [w for w in ws if w['text'].upper() in JOURNAUX and 330 < w['x0'] < 420]
            if j and top < lim:
                n = [int(w['text']) for w in ws if w['x0'] > 440 and re.fullmatch(r'\d{1,2}', w['text'])]
                if len(n) >= 5:
                    presse.append(n)
            gauche = ' '.join(w['text'] for w in ws if w['x0'] < 345)
            for cle, rx in (('quinte', r'Quint[ée] en 8'), ('secondes', r'Secondes chances'), ('outsiders', r'^Outsiders'), ('gros', r'Gros outsiders')):
                if re.search(rx, gauche, re.I):
                    geny[cle] = nums(gauche.split(':', 1)[1] if ':' in gauche else '')
    return {
        'reunion': reunion.group(1) if reunion else '1', 'course_n': reunion.group(2) if reunion else '',
        'partants': int(reunion.group(3)) if reunion else len(rangs),
        'depart': f'{int(depart.group(1))}h{depart.group(2)}' if depart else '',
        'distance': f'{dist.group(1)} {dist.group(2)} m' if dist else '',
        'discipline': disc.group(1).capitalize().replace('Attele', 'Attelé').replace('Monte', 'Monté') if disc else '',
        'hippodrome': hip.group(1).strip(' -').title() if hip else '',
        'np': np_l, 'cote': cote, 'noms': noms, 'presse': presse, 'geny': geny, 'fermeture': ferm,
    }


def calculer(d, np_extra=()):
    np_ = sorted(set(d['np']) | set(np_extra))
    tous = sorted(d['cote'])
    part = [n for n in tous if n not in np_]
    par_cote = sorted(part, key=lambda n: (d['cote'][n], n))
    premiers = Counter(r[0] for r in d['presse'] if r and r[0] in part)
    if premiers:
        mx = max(premiers.values())
        favori = min([n for n, c in premiers.items() if c == mx], key=lambda n: d['cote'][n])
    else:
        favori = par_cote[0]
    sel = par_cote[:8]
    if favori not in sel:
        sel = [favori] + sel[:7]
    sel = [favori] + [n for n in sel if n != favori]
    reste = [n for n in par_cote if n not in sel]
    g = d['geny']
    cand = [n for n in g.get('quinte', []) + g.get('secondes', []) if n in reste]
    surprises = []
    for n in cand + reste:
        if n not in surprises:
            surprises.append(n)
        if len(surprises) == 2:
            break
    reste = [n for n in reste if n not in surprises]
    outsiders = reste[:4]
    tocards = reste[4:][-3:]
    c0 = d['cote'][par_cote[0]] if par_cote else 5
    note = int(max(3, min(9, round(9 - c0))))
    return {'np': np_, 'selection': sel, 'outsiders': outsiders, 'tocards': tocards,
            'surprises': surprises, 'favori': [favori], 'note': note}


def main():
    auj = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date()
    iso = sys.argv[1] if len(sys.argv) > 1 else auj.isoformat()
    pdf = os.path.join(DON, 'programme', iso + '.pdf')
    if not os.path.exists(pdf):
        print('Pas de programme PDF pour', iso)
        return 0
    try:
        ancien = json.load(open(SORTIE, encoding='utf-8'))
    except Exception:
        ancien = {}
    if ancien.get('iso') == iso and ancien.get('manuel'):
        print('Cliqué manuel de Nasser déjà publié pour', iso, ': on ne touche pas.')
        return 0
    d = lire(pdf)
    np_extra = []
    try:
        pm = json.load(open(os.path.join(DON, 'pmu.json'), encoding='utf-8')).get('prochaine') or {}
        if pm.get('iso') == iso:
            np_extra = nums(str(pm.get('nonPartant') or ''))
    except Exception:
        pass
    c = calculer(d, np_extra)
    j = datetime.date.fromisoformat(iso)
    sortie = {
        'iso': iso, 'auto': True,
        'date': f'{JOURS[j.weekday()]} {j.day} {MOIS[j.month - 1]} {j.year}',
        'course': d['hippodrome'] or 'PMU',
        'info': [x for x in [d['discipline'], f"R{d['reunion']} C{d['course_n']}" if d['course_n'] else '', d['distance'],
                             'Départ ' + d['depart'] if d['depart'] else '', f"{d['partants']} partants"] if x],
        'fermeture': {'pmu': d['fermeture'].get('pmu', ''), 'loto': d['fermeture'].get('loto', '')},
        'noms': {str(k): v for k, v in d['noms'].items() if v},
        **c,
    }
    json.dump(sortie, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(sortie, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
