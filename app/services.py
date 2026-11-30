import csv


def wczytaj_zamowienia(sciezka):
    with open(sciezka, encoding="utf-8", newline="") as plik:
        return list(csv.DictReader(plik))


def dostepne_regiony(sciezka):
    zamowienia = wczytaj_zamowienia(sciezka)
    return sorted({w["region"] for w in zamowienia})


def policz_wskazniki(sciezka, region=None):
    zamowienia = wczytaj_zamowienia(sciezka)
    if region is not None:
        zamowienia = [w for w in zamowienia if w["region"] == region]

    przychod = round(sum(float(w["przychod"]) for w in zamowienia), 2)
    koszt = round(sum(float(w["koszt"]) for w in zamowienia), 2)
    marza = round((przychod - koszt) / przychod, 4) if przychod > 0 else 0.0

    return {
        "region": region if region is not None else "wszystkie",
        "liczba_zamowien": len(zamowienia),
        "przychod": przychod,
        "koszt": koszt,
        "marza": marza,
    }

_RAPORTY = []


def zapisz_raport(rok, region):
    _RAPORTY.append({"rok": rok, "region": region})


def raporty_roku(rok):
    return [r for r in _RAPORTY if r["rok"] == rok]

def zestawienie_regionow(sciezka):
    return [policz_wskazniki(sciezka, r) for r in dostepne_regiony(sciezka)]