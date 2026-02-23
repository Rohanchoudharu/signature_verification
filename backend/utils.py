"""
Utility scripts for development and testing
"""

import os
import sys
import json
from datetime import datetime
import hashlib

def create_sample_signature():
    """Create sample signature for testing"""
    print("Creating sample signature data...")
    # This would create test signature images
    pass

def test_database_connection():
    """Test MongoDB connection"""
    try:
        from pymongo import MongoClient
        from urllib.parse import quote_plus
        
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/signature_verification')
        client = MongoClient(mongo_uri)
        
        # Verify connection
        client.admin.command('ping')
        print("✓ MongoDB connection successful!")
        
        # Get database
        db = client.get_default_database()
        print(f"✓ Database: {db.name}")
        print(f"✓ Collections: {db.list_collection_names()}")
        
        return True
    except Exception as e:
        print(f"✗ MongoDB connection failed: {e}")
        return False

def test_api_health():
    """Test API health endpoint"""
    try:
        import requests
        
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            print("✓ API health check passed!")
            print(f"  Response: {response.json()}")
            return True
        else:
            print(f"✗ API health check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Could not connect to API: {e}")
        return False

def test_ml_model():
    """Test ML model loading"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from src.signature_model import SignatureModel
        
        model = SignatureModel()
        info = model.get_model_info()
        print("✓ ML model loaded successfully!")
        print(f"  Model info: {info}")
        return True
    except Exception as e:
        print(f"✗ ML model loading failed: {e}")
        return False

def test_blockchain():
    """Test blockchain initialization"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'blockchain'))
        from blockchain_manager import BlockchainManager
        
        blockchain_manager = BlockchainManager('local')
        info = blockchain_manager.get_chain_info()
        print("✓ Blockchain initialized successfully!")
        print(f"  Blockchain info: {info}")
        return True
    except Exception as e:
        print(f"✗ Blockchain initialization failed: {e}")
        return False

def run_diagnostics():
    """Run all diagnostic checks"""
    print("=" * 60)
    print("Signature Verification System - Diagnostics")
    print("=" * 60)
    print()
    
    print("1. Testing MongoDB Connection...")
    db_ok = test_database_connection()
    print()
    
    print("2. Testing API Health...")
    api_ok = test_api_health()
    print()
    
    print("3. Testing ML Model...")
    ml_ok = test_ml_model()
    print()
    
    print("4. Testing Blockchain...")
    bc_ok = test_blockchain()
    print()
    
    print("=" * 60)
    print("Diagnostic Summary")
    print("=" * 60)
    print(f"✓ Database:   {'OK' if db_ok else 'FAILED'}")
    print(f"✓ API:        {'OK' if api_ok else 'FAILED'}")
    print(f"✓ ML Model:   {'OK' if ml_ok else 'FAILED'}")
    print(f"✓ Blockchain: {'OK' if bc_ok else 'FAILED'}")
    print()
    
    if all([db_ok, api_ok, ml_ok, bc_ok]):
        print("✓ All systems operational!")
        return 0
    else:
        print("✗ Some systems failed. Check logs for details.")
        return 1

def generate_hash(data):
    """Generate SHA256 hash"""
    return hashlib.sha256(data.encode()).hexdigest()

def export_database_stats():
    """Export database statistics"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'database'))
        from mongo_db import MongoDB
        from pymongo import MongoClient
        
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/signature_verification')
        client = MongoClient(mongo_uri)
        db = client.get_default_database()
        
        mongo_db = MongoDB(db)
        stats = mongo_db.get_statistics()
        
        print(json.dumps(stats, indent=2, default=str))
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Utility scripts for Signature Verification System')
    parser.add_argument('--diagnostics', action='store_true', help='Run diagnostic checks')
    parser.add_argument('--db-stats', action='store_true', help='Export database statistics')
    parser.add_argument('--hash', type=str, help='Generate SHA256 hash')
    parser.add_argument('--test-db', action='store_true', help='Test database connection')
    parser.add_argument('--test-api', action='store_true', help='Test API health')
    parser.add_argument('--test-ml', action='store_true', help='Test ML model')
    parser.add_argument('--test-blockchain', action='store_true', help='Test blockchain')
    
    args = parser.parse_args()
    
    if args.diagnostics:
        sys.exit(run_diagnostics())
    elif args.db_stats:
        export_database_stats()
    elif args.hash:
        print(generate_hash(args.hash))
    elif args.test_db:
        test_database_connection()
    elif args.test_api:
        test_api_health()
    elif args.test_ml:
        test_ml_model()
    elif args.test_blockchain:
        test_blockchain()
    else:
        parser.print_help()
