"""
Configuration file for Flask application
"""
import os
from datetime import timedelta

class Config:
    """Base configuration"""
    
    # Flask settings
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    DEBUG = os.getenv('DEBUG', True)
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # MongoDB settings
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/signature_verification')
    
    # Blockchain settings
    BLOCKCHAIN_TYPE = os.getenv('BLOCKCHAIN_TYPE', 'local')  # 'local', 'ethereum', 'hyperledger'
    ETHEREUM_NETWORK = os.getenv('ETHEREUM_NETWORK', 'ganache')  # ganache, ropsten, mainnet
    ETHEREUM_RPC_URL = os.getenv('ETHEREUM_RPC_URL', 'http://localhost:8545')
    CONTRACT_ADDRESS = os.getenv('CONTRACT_ADDRESS', '')
    PRIVATE_KEY = os.getenv('PRIVATE_KEY', '')
    
    # API settings
    API_TITLE = 'Blockchain Signature Verification System'
    API_VERSION = '1.0.0'
    
    # Rate limiting
    RATELIMIT_STORAGE_URL = os.getenv('RATELIMIT_STORAGE_URL', 'memory://')
    
    # AI Model settings
    MODEL_PATH = os.getenv('MODEL_PATH', './models/signature_model.h5')
    IMAGE_SIZE = (256, 128)
    CONFIDENCE_THRESHOLD = 0.8
    
    # JWT settings
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_EXPIRATION = timedelta(hours=24)
    
    # File upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'app.log')


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    MONGO_URI = 'mongodb://localhost:27017/signature_verification_test'


# Configuration selector
config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig
}
