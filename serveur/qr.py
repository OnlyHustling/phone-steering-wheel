"""Minimal QR code, no dependency: byte mode, error correction L, versions 1 to 5.

Enough for an address like https://192.168.1.3:8443/ (up to 106 bytes).
Method: ISO/IEC 18004 standard (same placement order as the reference
implementation by Project Nayuki).
"""

from __future__ import annotations

# version -> (data bytes, error correction bytes), correction L, a single block
_CAPACITE = {1: (19, 7), 2: (34, 10), 3: (55, 15), 4: (80, 20), 5: (108, 26)}
_ALIGNEMENT = {2: 18, 3: 22, 4: 26, 5: 30}

# Galois field GF(256), polynomial 0x11D
_EXP = [0] * 512
_LOG = [0] * 256
_v = 1
for _i in range(255):
    _EXP[_i] = _v
    _LOG[_v] = _i
    _v <<= 1
    if _v & 0x100:
        _v ^= 0x11D
for _i in range(255, 512):
    _EXP[_i] = _EXP[_i - 255]


def _mul(a: int, b: int) -> int:
    return 0 if a == 0 or b == 0 else _EXP[_LOG[a] + _LOG[b]]


def reed_solomon(donnees: list[int], n: int) -> list[int]:
    """Error correction bytes (Reed-Solomon) for the data."""
    gen = [1]
    for i in range(n):  # product of the (x - a^i)
        nouveau = [0] * (len(gen) + 1)
        for j, c in enumerate(gen):
            nouveau[j] ^= c
            nouveau[j + 1] ^= _mul(c, _EXP[i])
        gen = nouveau
    reste = list(donnees) + [0] * n
    for i in range(len(donnees)):
        c = reste[i]
        if c:
            for j in range(1, len(gen)):
                reste[i + j] ^= _mul(gen[j], c)
    return reste[len(donnees):]


def _bits_format(masque: int) -> int:
    d = (1 << 3) | masque  # correction level L = 01
    r = d
    for _ in range(10):
        r = (r << 1) ^ ((r >> 9) * 0x537)
    return ((d << 10) | r) ^ 0x5412


def _cond_masque(m: int, x: int, y: int) -> bool:
    return [
        (x + y) % 2 == 0, y % 2 == 0, x % 3 == 0, (x + y) % 3 == 0,
        (x // 3 + y // 2) % 2 == 0, x * y % 2 + x * y % 3 == 0,
        (x * y % 2 + x * y % 3) % 2 == 0, ((x + y) % 2 + x * y % 3) % 2 == 0,
    ][m]


def matrice(texte: str) -> list[list[bool]]:
    """QR code matrix (True = black module)."""
    octets = texte.encode("utf-8")
    version = next((v for v, (cap, _) in _CAPACITE.items() if len(octets) + 2 <= cap), None)
    if version is None:
        raise ValueError("texte trop long pour ce QR code minimal")
    n_donnees, n_corr = _CAPACITE[version]

    # Bit stream: byte mode (0100), 8-bit length, data, terminator, padding
    bits: list[int] = []
    def ajouter(val: int, n: int) -> None:
        bits.extend((val >> i) & 1 for i in range(n - 1, -1, -1))
    ajouter(0b0100, 4)
    ajouter(len(octets), 8)
    for o in octets:
        ajouter(o, 8)
    ajouter(0, min(4, n_donnees * 8 - len(bits)))
    ajouter(0, (-len(bits)) % 8)
    donnees = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = 0xEC
    while len(donnees) < n_donnees:
        donnees.append(pad)
        pad ^= 0xEC ^ 0x11
    flux = donnees + reed_solomon(donnees, n_corr)

    taille = version * 4 + 17
    mod = [[False] * taille for _ in range(taille)]
    fonc = [[False] * taille for _ in range(taille)]

    def poser(x: int, y: int, noir: bool) -> None:
        mod[y][x] = noir
        fonc[y][x] = True

    # Finder patterns (with separators) and timing lines
    for cx, cy in ((3, 3), (taille - 4, 3), (3, taille - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                x, y = cx + dx, cy + dy
                if 0 <= x < taille and 0 <= y < taille:
                    d = max(abs(dx), abs(dy))
                    poser(x, y, d not in (2, 4))
    for i in range(taille):
        if not fonc[6][i]:
            poser(i, 6, i % 2 == 0)
        if not fonc[i][6]:
            poser(6, i, i % 2 == 0)
    if version in _ALIGNEMENT:
        p = _ALIGNEMENT[version]
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                poser(p + dx, p + dy, max(abs(dx), abs(dy)) != 1)

    def poser_format(masque: int) -> None:
        b = _bits_format(masque)
        bit = lambda i: (b >> i) & 1 == 1  # noqa: E731
        for i in range(6):
            poser(8, i, bit(i))
        poser(8, 7, bit(6))
        poser(8, 8, bit(7))
        poser(7, 8, bit(8))
        for i in range(9, 15):
            poser(14 - i, 8, bit(i))
        for i in range(8):
            poser(taille - 1 - i, 8, bit(i))
        for i in range(8, 15):
            poser(8, taille - 15 + i, bit(i))
        poser(8, taille - 8, True)  # fixed black module

    poser_format(0)  # reserve the area

    # Zigzag placement of the data, in columns of two
    i = 0
    droite = taille - 1
    while droite >= 1:
        if droite == 6:
            droite = 5
        for vert in range(taille):
            for j in range(2):
                x = droite - j
                montant = ((droite + 1) & 2) == 0
                y = taille - 1 - vert if montant else vert
                if not fonc[y][x] and i < len(flux) * 8:
                    mod[y][x] = (flux[i >> 3] >> (7 - (i & 7))) & 1 == 1
                    i += 1
        droite -= 2

    # Mask choice: the one with the lowest penalty (rules 1, 2 and 4 of the standard)
    def penalite(m: list[list[bool]]) -> int:
        p = 0
        for lignes in (m, [list(c) for c in zip(*m)]):
            for ligne in lignes:
                serie = 1
                for k in range(1, taille):
                    if ligne[k] == ligne[k - 1]:
                        serie += 1
                    else:
                        if serie >= 5:
                            p += serie - 2
                        serie = 1
                if serie >= 5:
                    p += serie - 2
        for y in range(taille - 1):
            for x in range(taille - 1):
                if m[y][x] == m[y][x + 1] == m[y + 1][x] == m[y + 1][x + 1]:
                    p += 3
        noirs = sum(map(sum, m))
        p += abs(noirs * 20 - taille * taille * 10) // (taille * taille) * 10
        return p

    meilleur = None
    for masque in range(8):
        essai = [ligne[:] for ligne in mod]
        for y in range(taille):
            for x in range(taille):
                if not fonc[y][x] and _cond_masque(masque, x, y):
                    essai[y][x] = not essai[y][x]
        sauve = mod
        mod = essai
        poser_format(masque)
        mod = sauve
        score = penalite(essai)
        if meilleur is None or score < meilleur[0]:
            meilleur = (score, essai)
    return meilleur[1]


def svg(texte: str, module: int = 8, marge: int = 4) -> str:
    """QR code as SVG (black on white, 4-module margin as the standard requires)."""
    m = matrice(texte)
    n = len(m) + 2 * marge
    chemins = "".join(f"M{x + marge},{y + marge}h1v1h-1z"
                      for y, ligne in enumerate(m) for x, noir in enumerate(ligne) if noir)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n * module}" '
            f'height="{n * module}" shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/>'
            f'<path d="{chemins}" fill="#000"/></svg>')
