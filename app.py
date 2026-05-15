from flask import Flask

from models import db
from routes import init_routes


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "fittrack-dev-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    init_routes(app)

    with app.app_context():
        db.create_all()

    return app


app = create_app()


#run
if __name__ == "__main__":
    app.run(debug=True)
