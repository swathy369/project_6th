from flask import Flask, request, jsonify, redirect, url_for
from config import Config
from database.database import db
from flask_login import LoginManager
from flask_migrate import Migrate
from models.user import User

from routes.auth_routes import auth_bp
from routes.application_routes import application_bp
from routes.company_routes import company_bp
from routes.vacancy_routes import vacancy_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @login_manager.unauthorized_handler
    def unauthorized():
        # For API clients that expect JSON, return 401 JSON instead of redirecting to HTML login
        if request.accept_mimetypes.accept_json or (request.path and request.path.startswith('/vacancies')):
            return jsonify({'error': 'Authentication required'}), 401
        return redirect(url_for('auth.login', next=request.path))

    # Migration
    Migrate(app, db)

    # ✅ Register Blueprints (ALL here)
    app.register_blueprint(auth_bp)
    app.register_blueprint(application_bp)
    app.register_blueprint(company_bp)
    app.register_blueprint(vacancy_bp)

    @app.route("/")
    def home():
        return "Website Main Project is running successfully!"

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
