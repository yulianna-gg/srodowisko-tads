from apispec import APISpec
from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from flask import current_app
from .schemas import LogowanieApiSchema, ZamowienieSchema

POZA_DOKUMENTACJA = {"api_v3.dokumentacja", "api_v3.openapi_json"}


def odpowiedz(opis, schemat):
    adres = f"#/components/schemas/{schemat}"
    return {
        "description": opis,
        "content": {"application/json": {"schema": {"$ref": adres}}},
    }


def zarejestruj_komponenty(spec):
    spec.components.security_scheme(
        "bearerAuth", {"type": "http", "scheme": "bearer"}
    )
    spec.components.schema("Zamowienie", schema=ZamowienieSchema)
    spec.components.schema("Logowanie", schema=LogowanieApiSchema)
    spec.components.schema(
        "Blad",
        {
            "type": "object",
            "required": ["blad", "kod"],
            "properties": {
                "blad": {"type": "string"},
                "kod": {"type": "integer"},
            },
        },
    )
    spec.components.schema(
        "BladWalidacji",
        {
            "type": "object",
            "required": ["blad", "kod", "pola"],
            "properties": {
                "blad": {"type": "string"},
                "kod": {"type": "integer"},
                "pola": {
                    "type": "object",
                    "additionalProperties": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                },
            },
        },
    )
    spec.components.schema(
        "Token",
        {
            "type": "object",
            "required": ["token", "typ", "wygasa_za_s"],
            "properties": {
                "token": {"type": "string"},
                "typ": {"type": "string"},
                "wygasa_za_s": {"type": "integer"},
            },
        },
    )
    spec.components.schema(
        "StronaZamowien",
        {
            "type": "object",
            "required": ["dane", "strona", "na_strone", "razem", "stron"],
            "properties": {
                "dane": {
                    "type": "array",
                    "items": {"$ref": "#/components/schemas/Zamowienie"},
                },
                "strona": {"type": "integer"},
                "na_strone": {"type": "integer"},
                "razem": {"type": "integer"},
                "stron": {"type": "integer"},
            },
        },
    )
    spec.components.parameter(
        "IdZamowienia",
        "path",
        {
            "name": "id_zamowienia",
            "required": True,
            "schema": {"type": "integer"},
            "description": "Identyfikator zamówienia",
        },
    )
    spec.components.response(
        "BrakTokenu", odpowiedz("Brak lub nieprawidłowy token", "Blad")
    )
    spec.components.response(
        "BrakUprawnien", odpowiedz("Brak uprawnień do tej operacji", "Blad")
    )
    spec.components.response(
        "BrakNaglowka", odpowiedz("Wymagany nagłówek Content-Type", "Blad")
    )
    spec.components.response(
        "NiepoprawneDane", odpowiedz("Niepoprawne dane", "BladWalidacji")
    )


def zarejestruj_widoki(spec):
    for regula in current_app.url_map.iter_rules():
        if (
            regula.rule.startswith("/api/v3/")
            and regula.endpoint not in POZA_DOKUMENTACJA
        ):
            spec.path(view=current_app.view_functions[regula.endpoint])


def zbuduj_specyfikacje():
    spec = APISpec(
        title="Interfejs zamówień TADS",
        version="3.0.0",
        openapi_version="3.0.3",
        plugins=[FlaskPlugin(), MarshmallowPlugin()],
    )
    zarejestruj_komponenty(spec)
    zarejestruj_widoki(spec)
    return spec