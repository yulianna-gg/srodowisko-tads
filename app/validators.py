from flask import abort, request


def parametr_int(nazwa, minimum, maksimum):
    surowy = request.args.get(nazwa)
    if surowy is None:
        abort(400, description=f"Brak parametru {nazwa}")
    try:
        wartosc = int(surowy)
    except ValueError:
        abort(400, description=f"Parametr {nazwa} musi być liczbą")
    if not (minimum <= wartosc <= maksimum):
        abort(422, description=f"Parametr {nazwa} poza zakresem {minimum}-{maksimum}")
    return wartosc