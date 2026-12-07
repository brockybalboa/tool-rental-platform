from flask import Flask
from flask_migrate import Migrate
from flask_talisman import Talisman

from .config.db import db
from .config.limiter import limiter


def create_app():
    app = Flask(__name__)

    db.init_app(app)
    Migrate(app, db)

    Talisman(app)
    limiter.init_app(app)

    return app
