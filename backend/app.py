"""
Main Flask Application for Blockchain Signature Verification System
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_pymongo import PyMongo
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from datetime import datetime
import os
import sys

# Add src to path - ensure it works from any directory
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, backend_dir)

try:
    from src.signature_model import SignatureModel
    ML_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  ML modules not available: {e}")
    ML_AVAILABLE = False
    SignatureModel = None

try:
    from blockchain.blockchain_manager import BlockchainManager
    BLOCKCHAIN_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  Blockchain modules not available: {e}")
    BLOCKCHAIN_AVAILABLE = False
    BlockchainManager = None

try:
    from database.mongo_db import MongoDB
    DB_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  Database modules not available: {e}")
    DB_AVAILABLE = False
    MongoDB = None

try:
    from src.image_processor import ImageProcessor
    IMG_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  Image processor not available: {e}")
    IMG_AVAILABLE = False
    ImageProcessor = None

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config.from_object('config.Config')

# Initialize extensions - optional
try:
    mongo = PyMongo(app)
except Exception as e:
    print(f"⚠️  PyMongo initialization skipped: {e}")
    mongo = None

limiter = Limiter(app=app, key_func=get_remote_address)

# Initialize managers
if ML_AVAILABLE and SignatureModel:
    signature_model = SignatureModel()
else:
    signature_model = None
    print("⚠️  ML model disabled")

blockchain_manager = BlockchainManager()

if DB_AVAILABLE and MongoDB and mongo:
    try:
        db = MongoDB(mongo.db)
    except Exception as e:
        print(f"⚠️  Database unavailable: {e}")
        db = None
else:
    db = None
    print("⚠️  Database disabled")

if ImageProcessor:
    image_processor = ImageProcessor()
else:
    image_processor = None

# Routes

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/register-signature', methods=['POST'])
@limiter.limit("10 per minute")
def register_signature():
    """
    Register a new original signature
    Expected JSON:
    {
        "username": "string",
        "email": "string",
        "signature_image": "base64_string",
        "metadata": {...}
    }
    """
    try:
        data = request.get_json()
        
        # Validate input
        if not all(k in data for k in ['username', 'email', 'signature_image']):
            return jsonify({'message': 'Missing required fields'}), 400

        username = data['username']
        email = data['email']
        signature_image = data['signature_image']
        metadata = data.get('metadata', {})

        # Check if user already exists
        if db:
            existing_user = db.get_user(username)
            if existing_user:
                return jsonify({'message': 'User already registered'}), 409

        # Process image and extract deterministic features
        features = image_processor.extract_features(signature_image)
        
        # Create hash for blockchain
        data_hash = image_processor.create_hash(signature_image)

        # Store in MongoDB
        user_data = {
            'username': username,
            'email': email,
            'original_signature': signature_image,
            'features': features,
            'metadata': metadata,
            'created_at': datetime.now(),
            'status': 'active'
        }
        
        if db:
            result = db.register_user(user_data)
            user_id = str(result.inserted_id)
        else:
            user_id = f"{username}_{int(datetime.now().timestamp())}"
        
        # Store on blockchain
        blockchain_record = {
            'action': 'register',
            'username': username,
            'email': email,
            'data_hash': data_hash,
            'timestamp': datetime.now().isoformat()
        }
        
        blockchain_hash, tx_hash = blockchain_manager.record_signature(blockchain_record)

        # Update user document with blockchain hash
        if db:
            db.update_user_blockchain_hash(username, blockchain_hash, tx_hash)

        return jsonify({
            'message': 'Signature registered successfully',
            'user_id': user_id,
            'blockchain_hash': blockchain_hash,
            'transaction_hash': tx_hash
        }), 201

    except Exception as e:
        print(f"Error in register_signature: {str(e)}")
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.route('/api/verify-signature', methods=['POST'])
@limiter.limit("20 per minute")
def verify_signature():
    """
    Verify a signature against registered user's signature
    Expected JSON:
    {
        "username": "string",
        "signature_image": "base64_string",
        "metadata": {...}
    }
    """
    try:
        data = request.get_json()
        
        if not all(k in data for k in ['username', 'signature_image']):
            return jsonify({'message': 'Missing required fields'}), 400

        username = data['username']
        signature_image = data['signature_image']
        metadata = data.get('metadata', {})

        # Get user's registered signature
        if not db:
            return jsonify({'message': 'Database not available'}), 503
            
        user = db.get_user(username)
        if not user:
            return jsonify({'message': 'User not found'}), 404

        # Extract features from new signature (deterministic)
        new_features = image_processor.extract_features(signature_image)
        original_features = user.get('features', {})

        # Compare signatures using deterministic model
        if signature_model:
            is_genuine, confidence = signature_model.predict(
                original_features, 
                new_features
            )
        else:
            # Fallback if model unavailable: compare hashes directly
            original_hash = original_features.get('image_hash', '')
            new_hash = new_features.get('image_hash', '')
            is_genuine = original_hash == new_hash
            confidence = 1.0 if is_genuine else 0.0

        status = 'Genuine' if is_genuine else 'Forged'
        data_hash = image_processor.create_hash(signature_image)

        # Store verification record in MongoDB
        verification_record = {
            'username': username,
            'signature_image': signature_image,
            'status': status,
            'confidence': float(confidence),
            'metadata': metadata,
            'verified_at': datetime.now()
        }
        
        if db:
            record_id = db.add_verification_record(username, verification_record)
        else:
            record_id = None

        # Store result on blockchain
        blockchain_record = {
            'action': 'verify',
            'username': username,
            'verification_id': str(record_id) if record_id else 'N/A',
            'status': status,
            'confidence': float(confidence),
            'data_hash': data_hash,
            'timestamp': datetime.now().isoformat()
        }

        blockchain_hash, tx_hash = blockchain_manager.record_signature(blockchain_record)

        # Update verification record with blockchain hash
        if db and record_id:
            db.update_verification_blockchain_hash(record_id, blockchain_hash, tx_hash)

        return jsonify({
            'message': 'Signature verification complete',
            'username': username,
            'status': status,
            'confidence': float(confidence),
            'blockchain_hash': blockchain_hash,
            'transaction_hash': tx_hash,
            'verification_id': str(record_id) if record_id else 'N/A'
        }), 200

    except Exception as e:
        print(f"Error in verify_signature: {str(e)}")
        return jsonify({'message': f'Error: {str(e)}'}), 500

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.route('/api/history/<username>', methods=['GET'])
def get_user_history(username):
    """Get verification history for a user"""
    try:
        user = db.get_user(username)
        if not user:
            return jsonify({'message': 'User not found'}), 404

        history = db.get_verification_history(username)
        
        # Format history for response
        formatted_history = []
        for i, record in enumerate(history, 1):
            formatted_history.append({
                'id': i,
                'status': record['status'],
                'confidence': record['confidence'],
                'timestamp': record['verified_at'].isoformat(),
                'blockchain_hash': record.get('blockchain_hash', 'N/A')
            })

        return jsonify({
            'username': username,
            'total_verifications': len(formatted_history),
            'history': formatted_history
        }), 200

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.route('/api/blockchain/records/<username>', methods=['GET'])
def get_blockchain_records(username):
    """Get blockchain records for a user"""
    try:
        user = db.get_user(username)
        if not user:
            return jsonify({'message': 'User not found'}), 404

        records = blockchain_manager.get_user_records(username)

        return jsonify({
            'username': username,
            'total_records': len(records),
            'records': records
        }), 200

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.route('/api/blockchain/verify/<tx_hash>', methods=['GET'])
def verify_blockchain_record(tx_hash):
    """Verify a specific blockchain record"""
    try:
        record = blockchain_manager.verify_record(tx_hash)
        
        if not record:
            return jsonify({'message': 'Record not found'}), 404

        return jsonify({
            'verified': True,
            'record': record
        }), 200

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get system statistics"""
    try:
        stats = {
            'total_users': db.get_total_users(),
            'total_verifications': db.get_total_verifications(),
            'blockchain_records': blockchain_manager.get_total_records(),
            'timestamp': datetime.now().isoformat()
        }
        return jsonify(stats), 200

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500


@app.errorhandler(429)
def ratelimit_handler(e):
    """Handle rate limit exceeded"""
    return jsonify({'message': 'Rate limit exceeded'}), 429


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'message': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle internal server errors"""
    return jsonify({'message': 'Internal server error'}), 500


if __name__ == '__main__':
    # Create necessary indexes and setup - optional
    if db:
        try:
            db.setup()
        except Exception as e:
            print(f"⚠️  Database setup failed: {e}")
    
    print(f"✓ Backend starting on {app.config['HOST']}:{app.config['PORT']}")
    print(f"✓ API Documentation: http://localhost:{app.config['PORT']}/api/")
    print(f"✓ Health Check: http://localhost:{app.config['PORT']}/api/health")
    
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
