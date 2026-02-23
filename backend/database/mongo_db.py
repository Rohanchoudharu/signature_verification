"""
MongoDB database operations
"""
from datetime import datetime
from bson.objectid import ObjectId


class MongoDB:
    """MongoDB operations for signature verification system"""
    
    def __init__(self, db):
        self.db = db
        self.users_collection = db['users']
        self.verifications_collection = db['verifications']
        self.setup()
    
    def setup(self):
        """Create indexes and setup database"""
        try:
            # Create unique index on username
            self.users_collection.create_index('username', unique=True)
            
            # Create index on verification username
            self.verifications_collection.create_index('username')
            
            # Create index on timestamp for efficient querying
            self.verifications_collection.create_index('verified_at')
            
            print("Database indexes created successfully")
        except Exception as e:
            print(f"Error creating indexes: {e}")
    
    def register_user(self, user_data):
        """Register a new user"""
        try:
            result = self.users_collection.insert_one(user_data)
            return result
        except Exception as e:
            print(f"Error registering user: {e}")
            return None
    
    def get_user(self, username):
        """Get user by username"""
        try:
            user = self.users_collection.find_one({'username': username})
            return user
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    def update_user_blockchain_hash(self, username, blockchain_hash, tx_hash):
        """Update user with blockchain hash"""
        try:
            self.users_collection.update_one(
                {'username': username},
                {
                    '$set': {
                        'blockchain_hash': blockchain_hash,
                        'tx_hash': tx_hash
                    }
                }
            )
            return True
        except Exception as e:
            print(f"Error updating user: {e}")
            return False
    
    def add_verification_record(self, username, record_data):
        """Add a verification record"""
        try:
            record_data['username'] = username
            result = self.verifications_collection.insert_one(record_data)
            return result.inserted_id
        except Exception as e:
            print(f"Error adding verification record: {e}")
            return None
    
    def update_verification_blockchain_hash(self, record_id, blockchain_hash, tx_hash):
        """Update verification record with blockchain hash"""
        try:
            self.verifications_collection.update_one(
                {'_id': ObjectId(record_id)},
                {
                    '$set': {
                        'blockchain_hash': blockchain_hash,
                        'tx_hash': tx_hash
                    }
                }
            )
            return True
        except Exception as e:
            print(f"Error updating verification record: {e}")
            return False
    
    def get_verification_history(self, username, limit=100):
        """Get verification history for user"""
        try:
            history = list(self.verifications_collection.find(
                {'username': username}
            ).sort('verified_at', -1).limit(limit))
            return history
        except Exception as e:
            print(f"Error getting verification history: {e}")
            return []
    
    def get_verification_by_id(self, record_id):
        """Get specific verification record"""
        try:
            record = self.verifications_collection.find_one({'_id': ObjectId(record_id)})
            return record
        except Exception as e:
            print(f"Error getting verification record: {e}")
            return None
    
    def get_total_users(self):
        """Get total number of registered users"""
        try:
            return self.users_collection.count_documents({})
        except Exception as e:
            print(f"Error getting total users: {e}")
            return 0
    
    def get_total_verifications(self):
        """Get total number of verifications"""
        try:
            return self.verifications_collection.count_documents({})
        except Exception as e:
            print(f"Error getting total verifications: {e}")
            return 0
    
    def get_user_verifications_count(self, username):
        """Get number of verifications for a user"""
        try:
            return self.verifications_collection.count_documents({'username': username})
        except Exception as e:
            print(f"Error getting user verifications count: {e}")
            return 0
    
    def get_genuine_count(self, username):
        """Get count of genuine verifications"""
        try:
            return self.verifications_collection.count_documents({
                'username': username,
                'status': 'Genuine'
            })
        except Exception as e:
            print(f"Error getting genuine count: {e}")
            return 0
    
    def get_forged_count(self, username):
        """Get count of forged verification attempts"""
        try:
            return self.verifications_collection.count_documents({
                'username': username,
                'status': 'Forged'
            })
        except Exception as e:
            print(f"Error getting forged count: {e}")
            return 0
    
    def get_statistics(self):
        """Get overall system statistics"""
        try:
            return {
                'total_users': self.get_total_users(),
                'total_verifications': self.get_total_verifications(),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error getting statistics: {e}")
            return {}
    
    def delete_user(self, username):
        """Delete user and their verification history"""
        try:
            self.verifications_collection.delete_many({'username': username})
            self.users_collection.delete_one({'username': username})
            return True
        except Exception as e:
            print(f"Error deleting user: {e}")
            return False
