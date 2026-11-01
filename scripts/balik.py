"""Bundle arithmetic: the lot price of a batch and the split of a sold bundle.

Integer arithmetic only, so a price never picks up a float rounding error.
"""

import parse_inzerat


def lot_price(prices):
    """80 % of the summed asking prices, rounded down to the nearest 50 Kč."""
    _check(prices)
    return sum(prices) * 4 // 5 // 50 * 50


def split(total, prices):
    """Split ``total`` across items in proportion to ``prices``.

    Each share is rounded to whole Kč (half up); if the rounded shares miss
    ``total``, the difference goes on the largest share (the first one on a
    tie). The shares always sum to ``total``.
    """
    _check(prices)
    if int(total) <= 0:
        raise ValueError(f"cena balíku musí být kladné číslo, ne {total}")
    total = int(total)
    s = sum(prices)
    shares = [(2 * total * p + s) // (2 * s) for p in prices]
    i = shares.index(max(shares))
    shares[i] += total - sum(shares)
    if shares[i] <= 0:
        raise ValueError(f"cena balíku {total} je na rozdělení moc nízká")
    return shares


def folder_cena(folder):
    """The ``Cena:`` of ``<folder>/inzerat.md`` as an int; ValueError if absent."""
    cena = parse_inzerat.parse_folder(folder).get("cena")
    if not cena:
        raise ValueError(f"{folder}: inzerat.md nemá Cena")
    return cena


def report(folders, cena=None):
    """What ``bazos.py balik`` prints: each folder's price, the sum, the lot
    price, and with ``cena`` (the price the bundle sold for) each share."""
    if len(folders) < 2:
        raise ValueError("balík potřebuje aspoň 2 složky")
    prices = [folder_cena(f) for f in folders]
    out = {"items": [{"folder": f, "cena": p} for f, p in zip(folders, prices)],
           "sum": sum(prices), "lot": lot_price(prices)}
    if cena is not None:
        out["split"] = [{"folder": f, "share": s}
                        for f, s in zip(folders, split(cena, prices))]
    return out


def _check(prices):
    if len(prices) < 2:
        raise ValueError("balík potřebuje aspoň 2 položky")
    if any(int(p) <= 0 for p in prices):
        raise ValueError(f"každá cena musí být kladná: {prices}")
