

import os

class Config:
    SQLALCHEMY_TRACK_MODIFICATIONS = True
    JWT_SECRET_KEY= "c9bc0a7b18ac0d0ceb9d1cfdb9790b862b1fa430c083d24f2e8c3dadcf189403"  #os.urandom(24)
    JWT_TOKEN_LOCATION = ["headers"]
class DevelopmentConfig(Config):
    DEVELOPMENT = True
    DEBUG = True
    # SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost:3306/buffet"
    # DEVELOPMENT_DATABASE_URL = 'postgresql://postgres:10224@localhost:5432/eveshop'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:10224@localhost:5432/farmapp_db'
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = "martinallen722@gmail.com"
    MAIL_PASSWORD = "xugu lljy lxpo khqr" 
class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL")
class StagingConfig(Config):
    DEVELOPMENT = True
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.getenv("STAGING_DATABASE_URL")
class ProductionConfig(Config):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv("PRODUCTION_DATABASE_URL")
config = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "staging": StagingConfig,
    "production": ProductionConfig
    }
