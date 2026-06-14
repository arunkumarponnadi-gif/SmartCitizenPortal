from flask import Flask
from .config import Config
from .extensions import db, migrate, jwt, bcrypt, cors
import os

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    cors.init_app(app)

    # Ensure upload folder exists
    os.makedirs(os.path.join(app.root_path, '..', app.config['UPLOAD_FOLDER']), exist_ok=True)

    # Register blueprints
    from app.routes.auth_routes import bp as auth_bp
    from app.routes.complaint_routes import bp as complaints_bp
    from app.routes.department_routes import bp as departments_bp
    from app.routes.user_routes import bp as users_bp
    from app.routes.analytics_routes import bp as analytics_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/v1/auth')
    app.register_blueprint(complaints_bp, url_prefix='/api/v1/complaints')
    app.register_blueprint(departments_bp, url_prefix='/api/v1/departments')
    app.register_blueprint(users_bp, url_prefix='/api/v1/users')
    app.register_blueprint(analytics_bp, url_prefix='/api/v1/analytics')
    
    # Import models to ensure they are registered with SQLAlchemy
    from app.models import user, department, complaint, notification

    @app.route('/health', methods=['GET'])
    def health_check():
        return {'status': 'healthy'}

    return app
