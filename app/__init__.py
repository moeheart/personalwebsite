import os
from flask import Flask, request, session, current_app
from flask_babel import Babel, get_locale, format_date
from datetime import date

babel = Babel()


def _build_date():
    value = os.environ.get("BUILD_DATE")
    if value:
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            pass
    return date.today()


def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="change-this-key",
        BABEL_DEFAULT_LOCALE="en",
        BABEL_DEFAULT_TIMEZONE="UTC",
        LANGUAGES={"en": "English", "zh": "中文"},
        BUILD_DATE=_build_date(),
    )

    def _select_locale():
        lang = session.get('lang')
        languages = current_app.config.get('LANGUAGES', {})
        if lang in languages:
            return lang
        # Default to app's configured locale (English) on first visit,
        # instead of inferring from the browser language.
        return app.config.get("BABEL_DEFAULT_LOCALE", "en")

    babel.init_app(app, locale_selector=_select_locale)

    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    @app.context_processor
    def inject_i18n():
        try:
            return {
                "current_locale": str(get_locale()),
                "last_updated": format_date(app.config["BUILD_DATE"]),
            }
        except Exception:
            return {
                "current_locale": app.config.get("BABEL_DEFAULT_LOCALE", "en"),
                "last_updated": app.config["BUILD_DATE"].strftime("%Y-%m-%d"),
            }

    return app
