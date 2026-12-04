from flask import Flask # importing the Flask class from the flask library
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def createApp():
    app = Flask(__name__) # creating an object from the Flask class, file will be imported as a module which makes __name__ = name of file

    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///users.db"
    app.secret_key = "this-is-my-secret-key"
    db.init_app(app)

    from app.auth.auth import authBP
    from app.dash.dash import dashBP
    from app.timer.timer import timerBP
    from app.calendar.calendar import calBP
    from app.assignment.assignment import assignmentBP
    from app.module.module import moduleBP

    app.register_blueprint(authBP, url_prefix="/auth")
    app.register_blueprint(dashBP, url_prefix="/dash")
    app.register_blueprint(timerBP, url_prefix="/timer")
    app.register_blueprint(calBP, url_prefix="/cal")
    app.register_blueprint(assignmentBP, url_prefix="/assi")
    app.register_blueprint(moduleBP, url_prefix="/modu")

    with app.app_context():
        db.create_all()

    return app