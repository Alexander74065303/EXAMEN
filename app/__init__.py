from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app():

    app = Flask(__name__)

    app.config.from_object('config.Config')

    db.init_app(app)
    migrate.init_app(app, db)

    from app import models
    
    from app.medicos import bp_medicos
    from app.pacientes import bp_pacientes
    from app.citas import bp_citas

    app.register_blueprint(
        bp_medicos,
        url_prefix='/medicos'
    )

    app.register_blueprint(
        bp_pacientes,
        url_prefix='/pacientes'
    )

    app.register_blueprint(
        bp_citas,
        url_prefix='/citas'
    )

    from flask import redirect

    @app.route('/')
    def home():
        return redirect('/medicos')

    return app