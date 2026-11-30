import csv


def wczytaj_zamowienia(sciezka):
    with open(sciezka, encoding="utf-8", newline="") as plik:
        return list(csv.DictReader(plik))


def dostepne_regiony(sciezka):
    zamowienia = wczytaj_zamowienia(sciezka)
    return sorted({w["region"] for w in zamowienia})


def policz_wskazniki(sciezka, region=None, rok=None):
    zamowienia = wczytaj_zamowienia(sciezka)
    if region:
        zamowienia = [z for z in zamowienia if z["region"] == region]
    if rok is not None:
        zamowienia = [z for z in zamowienia if str(z["data"]).startswith(str(rok))]
    przychod = sum(float(z["przychod"]) for z in zamowienia)
    koszt = sum(float(z["koszt"]) for z in zamowienia)
    marza = (przychod - koszt) / przychod if przychod else 0.0
    return {
        "region": region or "wszystkie",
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