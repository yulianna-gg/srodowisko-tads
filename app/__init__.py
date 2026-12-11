import logging
import time
from datetime import date
from flask import Flask, g
from flask_wtf.csrf import CSRFProtect
from .commands import zarejestruj_polecenia
from .config import KONFIGURACJE
from .converters import RegionConverter
from .errors import zarejestruj_obsluge_bledow
from .extensions import db, login_manager, migrate
from .filters import zarejestruj_filtry
from .services import dostepne_regiony

csrf = CSRFProtect()


def create_app(nazwa_konfiguracji="rozwojowa"):
    app = Flask(__name__)
    app.config.from_object(KONFIGURACJE[nazwa_konfiguracji])
    app.logger.setLevel(logging.INFO)

    app.url_map.converters["region"] = RegionConverter

    @app.before_request
    def start_czasu():
        g.start = time.perf_counter()

    @app.after_request
    def dodaj_naglowek_czasu(odpowiedz):
        czas = (time.perf_counter() - g.start) * 1000
        odpowiedz.headers["X-Czas-Ms"] = f"{czas:.2f}"
        return odpowiedz

    csrf.init_app(app)
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)

    from . import models  # noqa: F401

    zarejestruj_obsluge_bledow(app)
    zarejestruj_filtry(app)
    zarejestruj_polecenia(app)

    @app.context_processor
    def dane_wspolne():
        return {
            "regiony": dostepne_regiony(),
            "rok_biezacy": date.today().year,
        }

    from .api_v3 import api_v3_bp
    from .auth import auth_bp
    from .routes_api import api_bp
    from .routes_panel import panel_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(panel_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(api_bp, url_prefix="/api/v2", name="api_v2")
    app.register_blueprint(api_v3_bp, url_prefix="/api/v3")
    app.json.ensure_ascii = False
    csrf.exempt(api_v3_bp)
    return app