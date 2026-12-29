"""Télécharge chaque jour le programme PMU officiel de la LONANI (PDF), en fait des images,
et met à jour donnees/programme.json. Lancé par GitHub Actions (gratuit)."""
import re, os, sys, json, glob, subprocess, urllib.request, datetime, html

URL = 'https://info.lonani.ne/programmes?tab=pmu'
ICI = os.path.dirname(os.path.abspath(__file__))
DOS = os.path.join(ICI, '..', 'donnees', 'programme')
FICHIER = os.path.join(ICI, '..', 'donnees', 'programme.json')
UA = {'User-Agent': 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36'}
MOIS = {'janv': 1, 'jan': 1, 'févr': 2, 'fevr': 2, 'fév': 2, 'mars': 3, 'avr': 4, 'mai': 5, 'juin': 6, 'juil': 7, 'août': 8, 'aout': 8,
        'sept': 9, 'oct': 10, 'nov': 11, 'déc': 12, 'dec': 12}
JOURS = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
MOISL = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
        return r.read(), r.headers.get('Content-Type', '')

def liens():
    h = html.unescape(get(URL)[0].decode('utf-8', 'replace'))
    dates = [(m.start(), datetime.date(int(m.group(3)), MOIS[m.group(2).lower().rstrip('.')], int(m.group(1))))
             for m in re.finditer(r'(\d{1,2})\s+(janv|jan|févr|fevr|fév|mars|avr|mai|juin|juil|août|aout|sept|oct|nov|déc|dec)\.?\s+(20\d\d)', h, re.I)
             if m.group(2).lower().rstrip('.') in MOIS]
    out = {}
    for m in re.finditer(r'download_pmu=(\d+)', h):
        avant = [d for p, d in dates if p < m.start() and m.start() - p < 3000]
        if avant and avant[-1] not in out:
            out[avant[-1]] = 'https://info.lonani.ne/programmes?download_pmu=' + m.group(1)
    print('Programmes trouvés :', {k.isoformat(): v.split('=')[-1] for k, v in sorted(out.items())})
    return out

def main():
    auj = (datetime.datetime.utcnow() + datetime.timedelta(hours=1)).date()
    os.makedirs(DOS, exist_ok=True)
    try: data = json.load(open(FICHIER, encoding='utf-8'))
    except Exception: data = []
    connus = {x['iso'] for x in data if str(x.get('pdf', '')).endswith('.pdf')}  # une entrée ajoutée à la main (photo) sera remplacée par le PDF officiel
    for d, u in sorted(liens().items()):
        if d < auj or d > auj + datetime.timedelta(days=1) or d.isoformat() in connus: continue
        b, ct = get(u)
        if not b.startswith(b'%PDF'):
            print('Pas un PDF pour', d, ct); continue
        base = os.path.join(DOS, d.isoformat())
        open(base + '.pdf', 'wb').write(b)
        subprocess.run(['pdftoppm', '-r', '110', '-jpeg', '-jpegopt', 'quality=78', base + '.pdf', base], check=True)
        pages = sorted(glob.glob(base + '-*.jpg'))
        data = [x for x in data if x['iso'] != d.isoformat()]
        data.append({'iso': d.isoformat(), 't': f"{JOURS[d.weekday()]} {d.day} {MOISL[d.month-1]} {d.year}",
                     'pdf': f"donnees/programme/{d.isoformat()}.pdf",
                     'pages': [f"donnees/programme/{os.path.basename(p)}" for p in pages]})
        print('Ajouté', d, len(pages), 'pages')
    # garder les 7 derniers jours
    limite = (auj - datetime.timedelta(days=7)).isoformat()
    for f in glob.glob(os.path.join(DOS, '*')):
        if os.path.basename(f)[:10] < limite: os.remove(f)
    data = sorted([x for x in data if x['iso'] >= limite], key=lambda x: x['iso'], reverse=True)
    json.dump(data, open(FICHIER, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    sys.exit(main())
