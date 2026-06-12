from flask import Flask
from config import get_config
from app.extensions import init_extensions
from app.Models.models import User, Blog
from app.routes.auth import auth
from app.routes.main import main
from app.routes.posts import posts
import logging


def create_app():
    """ Application factory function."""
    app = Flask(__name__)
    
    # Load configuration based on environment
    config_class = get_config()
    app.config.from_object(config_class)
    
    # Initialize extensions
    init_extensions(app)
    
    # Register Blueprints
    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(main)
    app.register_blueprint(posts, url_prefix='/posts')
    
    # Log logs to app.log file
    logging.basicConfig(filename='app.log', level=logging.INFO,format="%(asctime)s [%(levelname)s] %(message)s")
    
    return app
