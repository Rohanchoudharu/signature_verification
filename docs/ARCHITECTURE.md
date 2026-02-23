# System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                           │
│                   (HTML/CSS/JavaScript)                         │
│          Canvas Drawing + Web Interface (Port 8000)             │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP/REST
┌────────────────────────────▼────────────────────────────────────┐
│                      FLASK BACKEND API                          │
│              (Python, Port 5000, CORS Enabled)                  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              API Endpoints                              │  │
│  │  • /register-signature                                 │  │
│  │  • /verify-signature                                   │  │
│  │  • /history/{username}                                 │  │
│  │  • /blockchain/records/{username}                      │  │
│  │  • /stats                                              │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │          ML/AI Processing Engine                        │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │  Image Processor                                │   │  │
│  │  │  - Base64 Conversion                            │   │  │
│  │  │  - Grayscale Conversion                         │   │  │
│  │  │  - Hashing (SHA256)                             │   │  │
│  │  │  - Feature Extraction                           │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │  Signature Model (TensorFlow CNN)               │   │  │
│  │  │  - Signature Comparison                         │   │  │
│  │  │  - Feature Extraction                           │   │  │
│  │  │  - Similarity Scoring                           │   │  │
│  │  │  - Model Training                               │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │           Blockchain Manager                            │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │  Local Blockchain                               │   │  │
│  │  │  - Proof of Work                                │   │  │
│  │  │  - Block Mining                                 │   │  │
│  │  │  - Chain Validation                             │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │  Ethereum Integration (Optional)                │   │  │
│  │  │  - Smart Contract Deployment                    │   │  │
│  │  │  - Transaction Signing                          │   │  │
│  │  │  - Gas Optimization                             │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                    ┌────────┴────────┐
                    │                 │
        ┌───────────▼──────────┐  ┌──▼──────────────────┐
        │   MongoDB Database   │  │  Blockchain Storage │
        │                      │  │                      │
        │ • users collection   │  │ • Block Chain       │
        │ • verifications col. │  │ • Transaction Pool  │
        │ • history records    │  │ • Records Map       │
        └──────────────────────┘  └─────────────────────┘
```

## Data Flow

### Registration Flow
```
User Draw Signature
        ↓
Base64 Encode
        ↓
Image Processor (Grayscale, Resize, Extract Features)
        ↓
Create SHA256 Hash
        ↓
Store in MongoDB
        ↓
Record on Blockchain
        ↓
Return Blockchain Hash & TX Hash to Frontend
```

### Verification Flow
```
User Draw New Signature
        ↓
Base64 Encode
        ↓
Image Processor (Preprocess)
        ↓
Extract Features
        ↓
ML Model: Compare with Original
        ↓
Generate Similarity Score
        ↓
Determine: Genuine/Forged
        ↓
Store in MongoDB
        ↓
Record on Blockchain
        ↓
Return Result to Frontend
```

## Component Details

### Frontend Components
1. **Canvas Drawing Interface** (`canvas.js`)
   - Capture signature strokes
   - Store path data
   - Calculate bounding box
   - Support undo/clear

2. **Application Logic** (`app.js`)
   - API communication
   - Form handling
   - Result display
   - History management

3. **UI/UX** (`index.html`, `styles.css`)
   - Responsive design
   - Navigation
   - Status indicators
   - Mobile support

### Backend Components

#### API Layer (app.py)
- Request handling
- Validation
- Rate limiting
- Error handling
- CORS support

#### ML/AI Layer
- **Image Processor**: Image manipulation and feature extraction
- **Signature Model**: CNN-based comparison and scoring
- **Feature Extraction**:
  - Histogram analysis
  - Contour detection
  - Edge mapping
  - Moment invariants
  - Texture analysis

#### Blockchain Layer
- **Local Blockchain**: Proof-of-work, chain validation
- **Blockchain Manager**: Transaction handling, record storage
- **Ethereum Integration**: Smart contracts, wallet integration

#### Database Layer
- **MongoDB**: Persistent storage
- **Collections**: Users, Verifications
- **Indexes**: Username, timestamp
- **Operations**: CRUD, queries

## Technology Stack

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript (No framework - lightweight)
- Canvas API

### Backend
- Python 3.8+
- Flask 2.3+
- TensorFlow/Keras
- OpenCV
- NumPy/Scikit-learn

### Database
- MongoDB 5.0+

### Blockchain
- Local Blockchain (Python)
- Ethereum (Optional - Solidity contracts)
- Web3.py (Optional)

### Tools
- Git
- Docker (Optional)
- Postman (For API testing)

## Security Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Security Layers                      │
├─────────────────────────────────────────────────────────┤
│  Layer 1: Input Validation                             │
│  • Type checking                                        │
│  • Length constraints                                   │
│  • Format validation                                    │
├─────────────────────────────────────────────────────────┤
│  Layer 2: Rate Limiting                                │
│  • Token bucket algorithm                              │
│  • Per-endpoint limits                                 │
│  • IP-based tracking                                   │
├─────────────────────────────────────────────────────────┤
│  Layer 3: Data Integrity                               │
│  • SHA256 hashing                                      │
│  • Blockchain verification                            │
│  • Immutable records                                   │
├─────────────────────────────────────────────────────────┤
│  Layer 4: Access Control                               │
│  • CORS validation                                     │
│  • Username verification                              │
│  • User-specific queries                              │
├─────────────────────────────────────────────────────────┤
│  Layer 5: Error Handling                               │
│  • Secure error messages                               │
│  • No sensitive data leakage                           │
│  • Logging & monitoring                                │
└─────────────────────────────────────────────────────────┘
```

## Scalability Considerations

### Horizontal Scaling
- Stateless API design
- Load balancer (Nginx/HAProxy)
- Multiple backend instances
- MongoDB replica sets

### Vertical Scaling
- GPU acceleration for ML
- In-memory caching (Redis)
- Database indexing optimization
- Query optimization

### Performance Optimization
- Model quantization
- Feature caching
- Batch processing
- Async operations

## Deployment Architecture

### Development
```
Local Machine
├── Frontend (localhost:8000)
├── Backend (localhost:5000)
├── MongoDB (localhost:27017)
└── Ganache (localhost:8545) - Optional
```

### Production
```
Cloud Provider (AWS/GCP/Azure)
├── Load Balancer
├── API Servers (Multiple instances)
├── MongoDB Cluster (Replica set)
├── Blockchain Node
├── CDN (For frontend)
└── Monitoring/Logging
```

### Docker Deployment
```
Docker Host
├── Frontend Container (nginx)
├── Backend Container (Flask)
├── MongoDB Container
└── Blockchain Node Container (Optional)
```

## Database Schema Design

### Users Collection
```
{
  _id: ObjectId,
  username: String (indexed, unique),
  email: String,
  original_signature: Binary,
  features: {
    histogram: [256],
    contours: {...},
    edges: {...},
    moments: {...},
    texture: [59]
  },
  metadata: {...},
  created_at: Date,
  blockchain_hash: String,
  tx_hash: String,
  status: String,
  last_verified: Date
}
```

### Verifications Collection
```
{
  _id: ObjectId,
  username: String (indexed),
  signature_image: Binary,
  status: String,
  confidence: Number,
  metadata: {...},
  verified_at: Date (indexed),
  blockchain_hash: String,
  tx_hash: String
}
```

## API Request/Response Cycle

```
Request
   ↓
Router (Flask)
   ↓
Validation
   ↓
Authentication (Future)
   ↓
Business Logic
   ↓
Database Operations
   ↓
Blockchain Operations
   ↓
Response Formatting
   ↓
Error Handling
   ↓
Response
```

## Module Dependencies

```
app.py
├── config.py
├── src/
│   ├── signature_model.py (imports: tensorflow, numpy)
│   └── image_processor.py (imports: cv2, PIL, numpy)
├── blockchain/
│   └── blockchain_manager.py (imports: hashlib, json)
└── database/
    └── mongo_db.py (imports: pymongo, bson)
```

---

For detailed implementation, see respective module files.
