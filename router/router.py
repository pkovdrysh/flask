from controllers.animals_web import animals_web
from controllers.shelters_web import shelters_web


def register_routes(app):
    """
    Підключає всі маршрути до Flask застосунку.
    Дозволяє тримати app.py максимально чистим.
    """

    # JSON API для тваринок
    app.register_blueprint(animals_web)

    # JSON API для притулків
    app.register_blueprint(shelters_web)

    return app
