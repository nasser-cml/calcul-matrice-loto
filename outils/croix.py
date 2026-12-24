# Croix Matrice Loto : mise en page
#  - bande du milieu centrée sur la croix (le X, la Terminaison et la boule sont au centre de la bande)
#  - petit drapeau du Niger en cercle au centre du X (Côte d'Ivoire dans la version CI)
#  - la date et le titre du bas restent toujours dans l'image

REMPL = [
    # bande du milieu : de 358 à 658, centrée sur le X (centre y = 508)
    ('<rect width="600" height="300" fill="#e8742a"/><rect y="300" width="600" height="300" fill="#fafafa"/><rect y="600" width="600" height="300" fill="#1c9a4a"/>',
     '<rect width="600" height="358" fill="#e8742a"/><rect y="358" width="600" height="300" fill="#fafafa"/><rect y="658" width="600" height="242" fill="#1c9a4a"/>'),
    # rond orange du centre remplacé par le drapeau (dessiné après le X)
    ('<circle cx="300" cy="508" r="18" fill="#e8742a"/>', ''),
    ('<path d="M200 362 L400 654 M400 362 L200 654" stroke="#d42a1e" stroke-width="11" stroke-linecap="round"/>\';',
     '<path d="M200 362 L400 654 M400 362 L200 654" stroke="#d42a1e" stroke-width="11" stroke-linecap="round"/>\'+'
     '\'<g class="cx-dr"><clipPath id="cxng"><circle cx="300" cy="508" r="31"/></clipPath>'
     '<g clip-path="url(#cxng)"><g class="cx-bd"><rect x="268" y="476" width="64" height="22" fill="#e05206"/><rect x="268" y="497" width="64" height="22" fill="#ffffff"/><rect x="268" y="518" width="64" height="22" fill="#0db02b"/></g>'
     '<circle class="cx-sol" cx="300" cy="508" r="6.5" fill="#e05206"/></g>'
     '<circle cx="300" cy="508" r="31" fill="none" stroke="#f4c542" stroke-width="4.5"/></g>\';'),
]


def appliquer(s):
    for a, b in REMPL:
        assert s.count(a) == 1, 'croix : ancrage introuvable ' + a[:60]
        s = s.replace(a, b)
    # boule de la terminaison centrée sur la bande (centre 508)
    a = 'transform="translate(-20 120) scale(1.04 1.04)"'
    assert s.count(a) == 2, 'croix : boule introuvable'
    s = s.replace(a, 'transform="translate(-20 132) scale(1.04 1.04)"')
    return s
