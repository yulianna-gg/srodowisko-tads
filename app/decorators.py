from functools import wraps
from flask import abort
from flask_login import current_user, login_required


def rola_wymagana(*role):
    def dekorator(widok):
        @wraps(widok)
        def opakowany(*args, **kwargs):
            if not current_user.ma_role(*role):
                abort(403, description="Brak uprawnień do tej operacji")
            return widok(*args, **kwargs)

        return login_required(opakowany)

    return dekorator