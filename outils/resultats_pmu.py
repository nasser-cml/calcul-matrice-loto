"""PMU Quinté+ automatique (GitHub Actions, gratuit) -> donnees/pmu.json
Source : programme officiel PMU (online.turfinfo.api.pmu.fr) + pronostics de la presse (Frequence Turf, si lisible).
Même format que public/pmu dans Firebase : {prochaine:{...}, resultats:[...]}.
"""
import json, re, sys, os, urllib.request, datetime, html

BASE = 'https://online.turfinfo.api.pmu.fr/rest/client/1/programme/'
FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'donnees', 'pmu.json')
UA = {'User-Agent': 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36', 'Accept': 'application/json,text/html'}
JOURS = ['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche']
MOIS = ['janvier','fevrier','mars','avril','mai','juin','juillet','aout','septembre','octobre','novembre','decembre']
DISC = {'ATTELE': 'Attelé', 'MONTE': 'Monté', 'PLAT': 'Plat', 'HAIE': 'Haies', 'STEEPLECHASE': 'Steeple-chase', 'CROSS': 'Cross'}

def get(url, js=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        b = r.read().decode('utf-8', 'replace')
    return json.loads(b) if js else b

def dpmu(d): return d.strftime('%d%m%Y')

def trouver_quinte(d):
    p = get(BASE + dpmu(d) + '?specialisation=OFFLINE')
    for reu in (p.get('programme') or {}).get('reunions') or []:
        for c in reu.get('courses') or []:
            types = [str(x.get('typePari', '')) for x in c.get('paris') or []]
            if any('QUINTE' in t for t in types) or 'QUINTE' in str(c.get('categorieParticularite', '')).upper():
                return reu, c
    return None, None

def heure(ms):
    if not ms: return ''
    return (datetime.datetime.utcfromtimestamp(ms / 1000) + datetime.timedelta(hours=1)).strftime('%Hh%M')

def chevaux(d, r, c):
    u = f"{BASE}{dpmu(d)}/R{r}/C{c}/participants?specialisation=OFFLINE"
    out, np_ = [], []
    for x in get(u).get('participants') or []:
        n = x.get('numPmu')
        if n is None: continue
        nom = str(x.get('nom') or '').upper()
        if str(x.get('statut', '')).upper().startswith('NON'):
            np_.append(str(n)); continue
        cote = (x.get('dernierRapportDirect') or {}).get('rapport') or (x.get('dernierRapportReference') or {}).get('rapport')
        out.append({'n': int(n), 'nom': nom, 'perf': str(x.get('musique') or ''), 'dr': str(x.get('driver') or x.get('jockey') or ''), 'cote': cote})
    return out, np_

def presse(d):
    """Lit la page « pronostics de la presse » de Frequence Turf : un titre par journal puis une liste de 8 numéros."""
    n = d.day
    url = f"https://frequence-turf.fr/pronostics-de-la-presse-pour-le-quinte-du-{JOURS[d.weekday()]}-{'1er' if n == 1 else n}-{MOIS[d.month-1]}-{d.year}/"
    try:
        h = get(url, js=False)
    except Exception as e:
        print('Presse illisible :', e); return []
    res, vus = [], set()
    for titre, liste in re.findall(r'<h[2-4][^>]*>(.*?)</h[2-4]>\s*(?:<[^o][^>]*>\s*)*<ol[^>]*>(.*?)</ol>', h, re.S | re.I):
        s = html.unescape(re.sub(r'<[^>]+>', '', titre)).strip()
        l = [int(x) for x in re.findall(r'<li[^>]*>\s*(?:<[^>]+>\s*)*(\d{1,2})', liste)]
        if 2 < len(s) < 40 and len(l) >= 8 and len(set(l[:8])) == 8 and s.lower() not in vus and all(1 <= x <= 20 for x in l[:8]):
            vus.add(s.lower()); res.append({'s': s, 'l': l[:8]})
    print('Presse :', len(res), 'journaux', [r['s'] for r in res])
    return res[:12]

def musique_score(m):
    pl = [int(x) for x in re.findall(r'(\d)[a-zA-Z]', m)[:5]]
    pl = [x if x > 0 else 10 for x in pl]
    return sum(pl) / len(pl) if pl else 9

def prochaine(d):
    reu, c = trouver_quinte(d)
    if not c: return None
    r, k = reu.get('numOfficiel'), c.get('numOrdre')
    ch, np_ = chevaux(d, r, k)
    if len(ch) < 5: return None
    hippo = ((reu.get('hippodrome') or {}).get('libelleCourt') or '').upper()
    dep = heure(c.get('heureDepart'))
    info = [f"Réunion {r} · Course {k}", f"{len(ch)} partants",
            f"{DISC.get(str(c.get('discipline', '')).upper(), str(c.get('discipline', '')).title())} · {c.get('distance', '')} m".strip(' ·'),
            f"Allocation {c.get('montantPrix', ''):,} €".replace(',', ' ') if c.get('montantPrix') else '',
            f"Départ {dep} (heure du Niger)" if dep else '']
    inter = presse(d)
    cotes = sorted([x for x in ch if x.get('cote')], key=lambda x: x['cote'])
    if len(cotes) >= 8:
        inter.append({'s': 'Cotes PMU (favoris)', 'l': [x['n'] for x in cotes[:8]]})
    toc = None
    cand = [x for x in cotes if 12 <= x['cote'] <= 30]
    if cand:
        b = min(cand, key=lambda x: musique_score(x['perf']))
        toc = {'n': b['n'], 'nom': b['nom'], 'txt': f"Tocard choisi automatiquement : cote {b['cote']}/1 et bonne musique ({b['perf'][:14]})."}
    fer = ''
    if c.get('heureDepart'):
        f = datetime.datetime.utcfromtimestamp(c['heureDepart'] / 1000) + datetime.timedelta(hours=1, minutes=-5)
        fer = f"Fermeture des kiosques PMU Niger : {JOURS[d.weekday()]} {d.strftime('%d/%m')} vers {f.strftime('%Hh%M')}"
    return {'iso': d.isoformat(), 'course': f"{hippo} – {str(c.get('libelle') or '').upper()}".strip(' –'),
            'info': [x for x in info if x], 'fermeture': fer, 'nonPartant': ', '.join(np_) or 'Aucun',
            'chevaux': [{'n': x['n'], 'nom': x['nom'], 'perf': x['perf'], 'dr': x['dr']} for x in ch],
            'inter': inter, 'tocard': toc, 'source': 'PMU' + (' + presse' if len(inter) > 1 else '')}

def arrivee(d):
    reu, c = trouver_quinte(d)
    if not c: return None
    arr = [g[0] if isinstance(g, list) else g for g in (c.get('ordreArrivee') or [])][:5]
    if len(arr) < 5: return None
    r, k = reu.get('numOfficiel'), c.get('numOrdre')
    ch, np_ = chevaux(d, r, k)
    noms = {x['n']: x['nom'] for x in ch}
    rap = []
    try:
        for p in get(f"{BASE}{dpmu(d)}/R{r}/C{k}/rapports-definitifs?specialisation=OFFLINE") or []:
            tp = str(p.get('typePari', ''))
            if tp not in ('QUINTE_PLUS', 'QUARTE_PLUS', 'TIERCE', 'SIMPLE_GAGNANT'): continue
            for x in (p.get('rapports') or [])[:3]:
                lib = str(x.get('libelle') or tp.replace('_PLUS', '+').replace('_', ' ').title()).strip()
                div = x.get('dividendePourUnEuro') or x.get('dividende')
                if div: rap.append({'l': lib + ' (pour 1 €)', 'm': f"{div/100:.2f} €".replace('.', ',')})
    except Exception as e:
        print('Rapports illisibles :', e)
    hippo = ((reu.get('hippodrome') or {}).get('libelleCourt') or '').upper()
    return {'iso': d.isoformat(), 'course': f"{hippo} – {str(c.get('libelle') or '').upper()}".strip(' –'),
            'info': f"R{r}-C{k} · {len(ch)} partants", 'arr': [{'n': int(n), 'nom': noms.get(int(n), '')} for n in arr],
            'np': ', '.join(np_) or 'Aucun', 'rap': rap[:8], 'noms': [{'n': x['n'], 'nom': x['nom']} for x in ch]}

JOURS = os.path.join(os.path.dirname(FICHIER), 'pmu_jours')

def lire_jour(iso):
    try: return json.load(open(os.path.join(JOURS, iso + '.json'), encoding='utf-8'))
    except Exception: return None

def ecrire_jour(pro):
    # pronostic du jour tel que l'application l'affiche (presse + partants + non-partants), gardé pour le rapport des gagnants
    os.makedirs(JOURS, exist_ok=True)
    json.dump({'iso': pro['iso'], 'inter': pro['inter'], 'chev': [int(c['n']) for c in pro['chevaux']], 'npPro': pro.get('nonPartant') or 'Aucun'},
              open(os.path.join(JOURS, pro['iso'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def main():
    now = datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    auj = now.date()
    try: data = json.load(open(FICHIER, encoding='utf-8'))
    except Exception: data = {'prochaine': None, 'resultats': []}
    av = json.dumps(data, sort_keys=True)
    res = {r['iso']: r for r in data.get('resultats') or []}
    for d in (auj - datetime.timedelta(days=1), auj):
        if d.isoformat() in res and res[d.isoformat()].get('rap'): continue
        try:
            a = arrivee(d)
            if a:
                anc = data.get('prochaine') or {}
                if anc.get('iso') == a['iso'] and anc.get('inter'): a['inter'] = anc['inter']
                sn = lire_jour(a['iso'])
                if sn:
                    a['inter'] = sn['inter']; a['chev'] = sn['chev']; a['npPro'] = sn['npPro']
                res[a['iso']] = a; print('Arrivée', a['iso'], [x['n'] for x in a['arr']])
        except Exception as e:
            print('Arrivée illisible', d, e)
    pro = None
    for d in (auj, auj + datetime.timedelta(days=1)):
        if d.isoformat() in res: continue
        try:
            pro = prochaine(d)
        except Exception as e:
            print('Programme illisible', d, e)
        if pro: break
    if pro and pro.get('inter') and pro.get('chevaux'):
        ecrire_jour(pro)
    if pro:
        data['prochaine'] = pro; print('Prochaine', pro['iso'], pro['course'], len(pro['chevaux']), 'partants,', len(pro['inter']), 'pronostics')
    for r in res.values():  # compléter avec le pronostic du jour gardé
        sn = lire_jour(r['iso'])
        if sn and not r.get('chev'):
            r['inter'] = sn['inter']; r['chev'] = sn['chev']; r['npPro'] = sn['npPro']
    data['resultats'] = sorted(res.values(), key=lambda r: r['iso'], reverse=True)[:10]
    if json.dumps(data, sort_keys=True) != av:
        os.makedirs(os.path.dirname(FICHIER), exist_ok=True)
        json.dump(data, open(FICHIER, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('pmu.json mis à jour')
    else:
        print('pmu.json déjà à jour')

if __name__ == '__main__':
    sys.exit(main())
