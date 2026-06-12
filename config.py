import os 
from datetime import timedelta
from dotenv import load_dotenv
load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class BaseConfig:
    """ Base configuration class with common settings. """
    SQLALCHEMY_TRACK_MODIFICATIONS = os.getenv('SQLALCHEMY_TRACK_MODIFICATIONS', False)
    SECRET_KEY = os.getenv('APP_SECRET_KEY')
    # JWT settings
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=7)
    JWT_COOKIE_CSRF_PROTECT = False
    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_COOKIE_SECURE = False  # Set to True in production with HTTPS
    JWT_ALGORITHM = "HS256"
    
class DevelopmentConfig(BaseConfig):
    """ Development configuration class. """
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///"+ os.path.join(BASE_DIR,"app","dev.db")


class TestConfig(BaseConfig):
    """ Testing configuration class. """
    DEBUG = False
    # In memory database for testing purposes
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_TEST_URL", "sqlite:///:memory:")
    TESTING = True

    
class ProductionConfig(BaseConfig):
    """ Production configuration class. """
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_PROD_URL")
    
    
def get_config():
    """ Return the right configuration class based on the environment. """
    env = os.getenv("FLASK_ENV", "development").lower().strip()
    if env == "development":
        return DevelopmentConfig
    elif env == "testing":
        return TestConfig
    elif env == "production":
        return ProductionConfig
    else:
        raise ValueError(f"Unknown FLASK_ENV: {env}")

