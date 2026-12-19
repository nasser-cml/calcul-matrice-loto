"""Récupère les résultats Loto Bonheur (Côte d'Ivoire) et met à jour donnees/ci.json.
Lancé automatiquement par GitHub Actions (gratuit). Format de chaque élément :
"AAAA-MM-JJ~Nom du tirage~gg gg gg gg gg~mm mm mm mm mm" (Gagnants puis Machine).
"""
import json, re, sys, urllib.request, urllib.parse, datetime, os

MOIS = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'donnees', 'ci.json')

def lire_mois(mois, annee):
    q = urllib.parse.quote(f'{MOIS[mois-1]} {annee}')
    url = f'https://lotobonheur.ci/api/results?monthYear={q}&drawType=Tous%20les%20tirages'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; CML/1.0)', 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode('utf-8'))

def nums(v):
    if isinstance(v, list):
        l = [int(x) for x in v if str(x).strip().isdigit()]
    else:
        if v is None or '.' in str(v):
            return None
        l = [int(x) for x in re.findall(r'\d+', str(v))]
    if len(l) != 5 or any(n < 1 or n > 90 for n in l):
        return None
    return ' '.join(f'{n:02d}' for n in l)

def extraire(data):
    out = []
    for sem in data.get('drawsResultsWeekly') or []:
        try:
            d0 = datetime.datetime.strptime(sem.get('startDate', ''), '%d/%m/%Y').date()
            d1 = datetime.datetime.strptime(sem.get('endDate', ''), '%d/%m/%Y').date()
        except ValueError:
            continue
        for jour in sem.get('drawResultsDaily') or []:
            m = re.search(r'(\d{1,2})/(\d{1,2})', jour.get('date', ''))
            if not m:
                continue
            j, mo = int(m.group(1)), int(m.group(2))
            date = None
            for an in (d0.year, d1.year):
                try:
                    c = datetime.date(an, mo, j)
                except ValueError:
                    continue
                if d0 <= c <= d1:
                    date = c
            if not date:
                continue
            dr = jour.get('drawResults') or {}
            for t in (dr.get('nightDraws') or []) + (dr.get('standardDraws') or []):
                nom = str(t.get('drawName') or '').strip()
                if not nom or nom == '-':
                    continue
                g = nums(t.get('winningNumbers'))
                if not g:
                    continue
                mch = nums(t.get('machineNumbers'))
                nom = re.sub(r'[~;"]', '', nom)
                out.append(f'{date.isoformat()}~{nom}~{g}' + (f'~{mch}' if mch else ''))
    return out

def main():
    auj = datetime.datetime.utcnow().date()
    hier = auj - datetime.timedelta(days=1)
    lus = []
    for mo, an in {(auj.month, auj.year), (hier.month, hier.year)}:
        try:
            lus += extraire(lire_mois(mo, an))
        except Exception as e:
            print('Lecture impossible', mo, an, e)
    if not lus:
        print('Rien lu.'); return 0
    try:
        anc = json.load(open(FICHIER, encoding='utf-8'))
    except Exception:
        anc = []
    par = {}
    for e in anc + lus:
        k = '~'.join(e.split('~')[:2])
        if k not in par or len(e.split('~')) > len(par[k].split('~')):
            par[k] = e
    limite = (auj - datetime.timedelta(days=60)).isoformat()
    res = sorted(v for v in par.values() if v[:10] >= limite)
    if res != anc:
        os.makedirs(os.path.dirname(FICHIER), exist_ok=True)
        json.dump(res, open(FICHIER, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print('Mis à jour :', len(res), 'tirages,', len(set(res) - set(anc)), 'nouveaux')
    else:
        print('Déjà à jour :', len(res), 'tirages')
    return 0

if __name__ == '__main__':
    sys.exit(main())
