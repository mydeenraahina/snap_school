from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api
from config import Development

# module-level db and api
db = SQLAlchemy()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Development)

    db.init_app(app)
    api.init_app(app)

    with app.app_context():
        from app import models
        db.create_all()
    @app.route('/')
    def dashboard():
        return  render_template("dashboard.html")
    from app.resources.teachers import Teachers_details
    from app.resources.students import Students_details

    api.add_resource(Teachers_details, '/teacher')
    api.add_resource(Students_details, '/student')

    return app
