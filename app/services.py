import csv
import io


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


def zapisz_raport(rok, region, uwagi=""):
    _RAPORTY.append({"rok": rok, "region": region, "uwagi": uwagi})


def raporty_roku(rok):
    return [r for r in _RAPORTY if r["rok"] == rok]


def wykaz_raportow():
    return list(_RAPORTY)

def zestawienie_regionow(sciezka):
    return [policz_wskazniki(sciezka, r) for r in dostepne_regiony(sciezka)]

def wczytaj_zbior(strumien):
    tekst = strumien.read().decode("utf-8")
    czytnik = csv.DictReader(io.StringIO(tekst))
    wymagane = {"data", "region", "przychod", "koszt"}
    obecne = set(czytnik.fieldnames or [])
    brakujace = sorted(wymagane - obecne)
    if brakujace:
        raise ValueError(f"brak kolumn: {', '.join(brakujace)}")
    return sum(1 for _ in czytnik)