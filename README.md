# Blockchain-Based Handwritten Signature Verification System

## 📋 Project Overview

This project implements a comprehensive blockchain-based handwritten signature verification system using Machine Learning. It combines state-of-the-art AI technologies with blockchain security to create an immutable and tampering-proof signature verification system.

## 🎯 Key Features

- **AI-Powered Signature Recognition**: Uses deep learning (CNN) to extract and compare signature features
- **Blockchain Security**: Immutable record storage on blockchain
- **Web-Based Interface**: User-friendly HTML/CSS/JavaScript interface
- **Real-time Verification**: Instant signature authentication
- **Verification History**: Complete audit trail of all verifications
- **Multi-blockchain Support**: Ethereum, Hyperledger, or local blockchain
- **MongoDB Integration**: Persistent data storage


## 📁 Project Structure

```
signature-verification-blockchain/
├── frontend/               # Web Interface
│   ├── index.html         # Main HTML page
│   ├── styles.css         # Styling
│   ├── canvas.js          # Canvas drawing functionality
│   └── app.js             # Frontend logic
├── backend/               # Python/Flask Backend
│   ├── app.py             # Main Flask application
│   ├── config.py          # Configuration
│   ├── requirements.txt    # Python dependencies
│   ├── src/               # Source modules
│   │   ├── signature_model.py    # ML model
│   │   └── image_processor.py    # Image processing
│   ├── blockchain/        # Blockchain modules
│   │   ├── blockchain_manager.py # Blockchain operations
│   │   └── SignatureVerificationRegistry.sol # Ethereum contract
│   └── database/          # Database modules
│       └── mongo_db.py    # MongoDB operations
├── data/                  # Data storage
├── docs/                  # Documentation
└── README.md             # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js (for web server)
- MongoDB
- Ganache CLI (for local Ethereum testing) - Optional

### Installation

1. **Install Python Dependencies**
```bash
cd backend
pip install -r requirements.txt
```

2. **Install MongoDB**
- Windows: Download from https://www.mongodb.com/try/download/community
- Mac: `brew install mongodb-community`
- Linux: Follow official MongoDB installation guide

3. **Setup Environment Variables**
Create a `.env` file in the backend directory:
```
MONGO_URI=mongodb://localhost:27017/signature_verification
HOST=0.0.0.0
PORT=5000
DEBUG=True
BLOCKCHAIN_TYPE=local
```

### Running the Application

1. **Start MongoDB**
```bash
# Windows
mongod

# Mac/Linux
brew services start mongodb-community
```

2. **Start Flask Backend**
```bash
cd backend
python app.py
```

3. **Serve Frontend**
```bash
# Using Python
cd frontend
python -m http.server 8000

# Or using Node.js http-server
npx http-server frontend -p 8000
```

4. **Access Application**
Open browser and navigate to: `http://localhost:8000`

## 📚 API Endpoints

### User Registration
```
POST /api/register-signature
{
    "username": "john_doe",
    "email": "john@example.com",
    "signature_image": "base64_encoded_image",
    "metadata": {
        "bounding_box": {...},
        "path_count": 5
    }
}
```

### Signature Verification
```
POST /api/verify-signature
{
    "username": "john_doe",
    "signature_image": "base64_encoded_image",
    "metadata": {...}
}
```

### Get Verification History
```
GET /api/history/{username}
```

### Get Blockchain Records
```
GET /api/blockchain/records/{username}
```

### System Statistics
```
GET /api/stats
```

## 🤖 Machine Learning Model

### Model Architecture
- **Input**: 256x128 grayscale signature image
- **Architecture**: CNN with batch normalization and dropout
- **Layers**:
  - Conv2D (32 filters) → BatchNorm → MaxPool
  - Conv2D (64 filters) → BatchNorm → MaxPool
  - Conv2D (128 filters) → BatchNorm → MaxPool
  - GlobalAveragePooling
  - Dense layers (256, 128, 64, 32)

### Feature Extraction
- Histogram features
- Contour analysis
- Edge detection
- Moment invariants
- Texture features (LBP)

### Similarity Metrics
- Cosine similarity for feature comparison
- Confidence threshold: 0.75

## ⛓️ Blockchain Implementation

### Local Blockchain
- Proof of Work with adjustable difficulty
- JSON-based block structure
- Transaction pooling
- Chain validation

### Ethereum Integration
- Smart contract for permanent storage
- Transaction hashing
- Block confirmation
- Audit trail

### Smart Contract Functions
```solidity
registerUser(username, email, signatureHash)
recordVerification(username, dataHash, status, confidence)
getVerificationRecord(username, index)
getStatistics()
```

## 💾 Database Schema

### Users Collection
```javascript
{
  _id: ObjectId,
  username: String (unique),
  email: String,
  original_signature: String (base64),
  features: Object,
  metadata: Object,
  created_at: Date,
  blockchain_hash: String,
  tx_hash: String,
  status: String
}
```

### Verifications Collection
```javascript
{
  _id: ObjectId,
  username: String,
  signature_image: String (base64),
  status: String ("Genuine" | "Forged"),
  confidence: Number,
  metadata: Object,
  verified_at: Date,
  blockchain_hash: String,
  tx_hash: String
}
```

## 🔒 Security Features

1. **Immutable Records**: Blockchain ensures records cannot be tampered with
2. **Hash Verification**: SHA256 hashing for data integrity
3. **Rate Limiting**: API rate limiting to prevent abuse
4. **CORS Protection**: Cross-origin request validation
5. **Input Validation**: Comprehensive input validation
6. **Error Handling**: Secure error messages

## 🧪 Testing

Run tests with pytest:
```bash
cd backend
pytest tests/
```

## 📊 Performance Metrics

- **Signature Registration**: ~2-3 seconds
- **Verification Speed**: ~1-2 seconds
- **Model Accuracy**: ~95% (with proper training data)
- **Blockchain Recording**: ~5-10 seconds (depends on blockchain type)

## 🔧 Configuration

### Model Tuning
Edit `backend/config.py`:
```python
CONFIDENCE_THRESHOLD = 0.75  # Adjust sensitivity
MODEL_PATH = './models/signature_model.h5'
```

### Blockchain Settings
```python
BLOCKCHAIN_TYPE = 'local'  # or 'ethereum', 'hyperledger'
ETHEREUM_NETWORK = 'ganache'
ETHEREUM_RPC_URL = 'http://localhost:8545'
```

## 📖 Usage Examples

### Registration Flow
1. User navigates to "Register Signature"
2. Draws signature on canvas
3. System extracts features using AI model
4. Creates blockchain hash
5. Stores on blockchain and MongoDB
6. Returns blockchain confirmation

### Verification Flow
1. User selects "Verify Signature"
2. Enters username
3. Draws new signature
4. AI model compares with original
5. Returns verification status
6. Stores result on blockchain

## 🐛 Troubleshooting

### MongoDB Connection Error
```
Error: connect ECONNREFUSED 127.0.0.1:27017
Solution: Ensure MongoDB is running
```

### Port Already in Use
```
Error: Address already in use :::5000
Solution: Kill existing process or use different port in config
```

### CORS Error
```
Error: CORS policy error
Solution: Ensure Flask is running with CORS enabled
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/Amazing`)
3. Commit changes (`git commit -am 'Add Amazing'`)
4. Push to branch (`git push origin feature/Amazing`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Team

- Lead Developer: Rohan choudhary
- ML Engineer: Rohan choudhary
- Blockchain Developer: Piyush

## 📞 Contact

For questions or suggestions, please contact: rohan321ch@example.com

## 🔗 Resources

- [TensorFlow Documentation](https://www.tensorflow.org/docs)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Ethereum Smart Contracts](https://ethereum.org/en/developers/docs/smart-contracts/)
- [Web3.py Documentation](https://web3py.readthedocs.io/)
- [OpenCV Documentation](https://docs.opencv.org/)

## 📈 Future Enhancements

- [ ] Mobile app development (React Native/Flutter)
- [ ] Advanced ML models (Siamese networks, GANs)
- [ ] Multi-signature support
- [ ] Integration with government databases
- [ ] IoT device support
- [ ] Real-time analytics dashboard
- [ ] Payment gateway integration

---

**Last Updated**: February 2024
**Version**: 1.0.0
**Status**: Active Development

