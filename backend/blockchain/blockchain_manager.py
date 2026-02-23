"""
Blockchain Manager for storing verification records
Supports both local blockchain and Ethereum integration
"""
import hashlib
import json
import time
from datetime import datetime
from typing import Dict, List, Tuple
import os


class LocalBlockchain:
    """Simple local blockchain implementation"""
    
    def __init__(self, difficulty=2):
        self.chain = []
        self.pending_transactions = []
        self.difficulty = difficulty
        self.difficulty_target = '0' * difficulty
        
        # Create genesis block
        self._create_genesis_block()
    
    def _create_genesis_block(self):
        """Create the first block"""
        genesis_block = {
            'index': 0,
            'timestamp': datetime.now().isoformat(),
            'transactions': [],
            'previous_hash': '0',
            'nonce': 0,
            'hash': ''
        }
        genesis_block['hash'] = self._calculate_hash(genesis_block)
        self.chain.append(genesis_block)
    
    def _calculate_hash(self, block):
        """Calculate SHA256 hash of a block"""
        block_string = json.dumps({
            'index': block['index'],
            'timestamp': block['timestamp'],
            'transactions': block['transactions'],
            'previous_hash': block['previous_hash'],
            'nonce': block['nonce']
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def _mine_block(self, block):
        """Mine block by finding valid nonce"""
        while not block['hash'].startswith(self.difficulty_target):
            block['nonce'] += 1
            block['hash'] = self._calculate_hash(block)
    
    def add_transaction(self, transaction):
        """Add transaction to pending pool"""
        self.pending_transactions.append(transaction)
    
    def mine_pending_transactions(self, miner_address='system'):
        """Mine pending transactions into a new block"""
        if not self.pending_transactions:
            return None
        
        new_block = {
            'index': len(self.chain),
            'timestamp': datetime.now().isoformat(),
            'transactions': self.pending_transactions,
            'previous_hash': self.chain[-1]['hash'],
            'nonce': 0,
            'hash': '',
            'miner': miner_address
        }
        
        self._mine_block(new_block)
        self.chain.append(new_block)
        
        # Clear pending transactions
        self.pending_transactions = []
        
        return new_block
    
    def is_chain_valid(self):
        """Validate the entire blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Verify current block's hash
            if current_block['hash'] != self._calculate_hash(current_block):
                return False
            
            # Verify link to previous block
            if current_block['previous_hash'] != previous_block['hash']:
                return False
        
        return True
    
    def get_block(self, block_hash):
        """Get block by hash"""
        for block in self.chain:
            if block['hash'] == block_hash:
                return block
        return None
    
    def get_block_by_index(self, index):
        """Get block by index"""
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None


class BlockchainManager:
    """Manage blockchain operations"""
    
    def __init__(self, blockchain_type='local'):
        self.blockchain_type = blockchain_type
        
        if blockchain_type == 'local':
            self.blockchain = LocalBlockchain(difficulty=2)
            self.records_map = {}  # Map transaction hash to record
        else:
            # Ethereum integration would go here
            self.blockchain = None
            self.contract_address = os.getenv('CONTRACT_ADDRESS')
            self.web3 = None
    
    def record_signature(self, record_data: Dict) -> Tuple[str, str]:
        """
        Record signature verification on blockchain
        Returns: (blockchain_hash, transaction_hash)
        """
        try:
            if self.blockchain_type == 'local':
                return self._record_local(record_data)
            else:
                return self._record_ethereum(record_data)
        except Exception as e:
            print(f"Error recording on blockchain: {e}")
            return ('', '')
    
    def _record_local(self, record_data: Dict) -> Tuple[str, str]:
        """Record on local blockchain"""
        transaction = {
            'id': hashlib.sha256(json.dumps(record_data, sort_keys=True).encode()).hexdigest()[:16],
            'timestamp': datetime.now().isoformat(),
            'data': record_data
        }
        
        self.blockchain.add_transaction(transaction)
        
        # Mine block if we have pending transactions
        if len(self.blockchain.pending_transactions) >= 1:
            block = self.blockchain.mine_pending_transactions()
            
            if block:
                self.records_map[transaction['id']] = {
                    'block_number': block['index'],
                    'block_hash': block['hash'],
                    'tx_hash': transaction['id'],
                    'data': record_data,
                    'timestamp': block['timestamp']
                }
                
                return (block['hash'], transaction['id'])
        
        return ('', transaction['id'])
    
    def _record_ethereum(self, record_data: Dict) -> Tuple[str, str]:
        """
        Record on Ethereum blockchain
        This would interact with smart contract
        """
        # Placeholder for Ethereum integration
        try:
            from web3 import Web3
            
            if not self.web3:
                rpc_url = os.getenv('ETHEREUM_RPC_URL', 'http://localhost:8545')
                self.web3 = Web3(Web3.HTTPProvider(rpc_url))
            
            # Contract interaction would happen here
            tx_hash = hashlib.sha256(json.dumps(record_data).encode()).hexdigest()
            
            return ('', tx_hash)
        except ImportError:
            print("Web3 not installed. Install with: pip install web3")
            return ('', '')
    
    def verify_record(self, tx_hash: str) -> Dict:
        """Verify a blockchain record"""
        if self.blockchain_type == 'local':
            return self.records_map.get(tx_hash)
        else:
            # Ethereum verification would go here
            return None
    
    def get_user_records(self, username: str) -> List[Dict]:
        """Get all blockchain records for a user"""
        records = []
        
        if self.blockchain_type == 'local':
            for tx_hash, record in self.records_map.items():
                if record['data'].get('username') == username:
                    records.append({
                        'block_number': record['block_number'],
                        'block_hash': record['block_hash'],
                        'tx_hash': record['tx_hash'],
                        'status': record['data'].get('status', 'N/A'),
                        'confidence': record['data'].get('confidence', 0),
                        'data_hash': record['data'].get('data_hash', ''),
                        'verified_by': record['data'].get('verified_by', 'system'),
                        'timestamp': record['timestamp']
                    })
        
        return sorted(records, key=lambda x: x['block_number'])
    
    def get_total_records(self) -> int:
        """Get total number of records"""
        return len(self.records_map)
    
    def get_chain_info(self) -> Dict:
        """Get blockchain information"""
        if self.blockchain_type == 'local':
            return {
                'blockchain_type': self.blockchain_type,
                'total_blocks': len(self.blockchain.chain),
                'pending_transactions': len(self.blockchain.pending_transactions),
                'is_valid': self.blockchain.is_chain_valid(),
                'difficulty': self.blockchain.difficulty,
                'total_records': len(self.records_map)
            }
        else:
            return {'blockchain_type': self.blockchain_type}
    
    def export_chain(self, filename='blockchain.json'):
        """Export blockchain to JSON file"""
        if self.blockchain_type == 'local':
            with open(filename, 'w') as f:
                json.dump({
                    'chain': self.blockchain.chain,
                    'records_map': self.records_map
                }, f, indent=2, default=str)
            return True
        return False
    
    def import_chain(self, filename='blockchain.json'):
        """Import blockchain from JSON file"""
        if self.blockchain_type == 'local':
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                    self.blockchain.chain = data['chain']
                    self.records_map = data['records_map']
                return True
            except Exception as e:
                print(f"Error importing blockchain: {e}")
                return False
        return False
