# API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
Current version uses rate limiting. Future versions will implement JWT authentication.

## Endpoints

### Health Check
```
GET /api/health

Response (200):
{
    "status": "healthy",
    "timestamp": "2024-02-23T10:30:00.000000"
}
```

### Register Signature
```
POST /api/register-signature

Rate Limit: 10 requests per minute

Request Body:
{
    "username": "string",          # Required, unique
    "email": "string",             # Required, valid email
    "signature_image": "string",   # Required, base64 encoded
    "metadata": {
        "bounding_box": {
            "minX": number,
            "maxX": number,
            "minY": number,
            "maxY": number,
            "width": number,
            "height": number
        },
        "path_count": number
    }
}

Response (201):
{
    "message": "Signature registered successfully",
    "user_id": "string",
    "blockchain_hash": "string",
    "transaction_hash": "string"
}

Errors:
- 400: Missing required fields
- 409: User already registered
- 500: Server error
```

### Verify Signature
```
POST /api/verify-signature

Rate Limit: 20 requests per minute

Request Body:
{
    "username": "string",          # Required, must be registered
    "signature_image": "string",   # Required, base64 encoded
    "metadata": {
        "bounding_box": {...},
        "path_count": number
    }
}

Response (200):
{
    "message": "Signature verification complete",
    "username": "string",
    "status": "Genuine" | "Forged",
    "confidence": number (0-1),
    "blockchain_hash": "string",
    "transaction_hash": "string",
    "verification_id": "string"
}

Errors:
- 400: Missing required fields
- 404: User not found
- 500: Server error
```

### Get Verification History
```
GET /api/history/{username}

Response (200):
{
    "username": "string",
    "total_verifications": number,
    "history": [
        {
            "id": number,
            "status": "Genuine" | "Forged",
            "confidence": number,
            "timestamp": "ISO 8601 date string",
            "blockchain_hash": "string"
        }
    ]
}

Errors:
- 404: User not found
- 500: Server error
```

### Get Blockchain Records
```
GET /api/blockchain/records/{username}

Response (200):
{
    "username": "string",
    "total_records": number,
    "records": [
        {
            "block_number": number,
            "block_hash": "string",
            "tx_hash": "string",
            "status": "Genuine" | "Forged",
            "confidence": number,
            "data_hash": "string",
            "verified_by": "string",
            "timestamp": "ISO 8601 date string"
        }
    ]
}

Errors:
- 404: User not found
- 500: Server error
```

### Verify Blockchain Record
```
GET /api/blockchain/verify/{tx_hash}

Response (200):
{
    "verified": boolean,
    "record": {
        "block_number": number,
        "block_hash": "string",
        "tx_hash": "string",
        "data": {...},
        "timestamp": "ISO 8601 date string"
    }
}

Errors:
- 404: Record not found
- 500: Server error
```

### Get System Statistics
```
GET /api/stats

Response (200):
{
    "total_users": number,
    "total_verifications": number,
    "blockchain_records": number,
    "timestamp": "ISO 8601 date string"
}

Errors:
- 500: Server error
```

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 404 | Not Found |
| 409 | Conflict (e.g., duplicate username) |
| 429 | Rate Limit Exceeded |
| 500 | Internal Server Error |

## Rate Limiting

The API implements token bucket rate limiting:

- Registration: 10 requests per minute
- Verification: 20 requests per minute
- History/Records: No limit (same as verification)

Rate limit information is sent in response headers:
```
X-RateLimit-Limit: 10
X-RateLimit-Remaining: 8
X-RateLimit-Reset: 1234567890
```

## Error Responses

All error responses follow this format:
```json
{
    "message": "Error description",
    "error_code": "optional error identifier"
}
```

## Request/Response Examples

### Example 1: Register User

**Request:**
```bash
curl -X POST http://localhost:5000/api/register-signature \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "signature_image": "data:image/png;base64,iVBORw0KGgoAAAA..."
  }'
```

**Response:**
```json
{
    "message": "Signature registered successfully",
    "user_id": "65d4a5c3f7e8b9c0d1e2f3g4",
    "blockchain_hash": "0x7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6g",
    "transaction_hash": "tx_001"
}
```

### Example 2: Verify Signature

**Request:**
```bash
curl -X POST http://localhost:5000/api/verify-signature \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "signature_image": "data:image/png;base64,iVBORw0KGgoAAAA..."
  }'
```

**Response:**
```json
{
    "message": "Signature verification complete",
    "username": "john_doe",
    "status": "Genuine",
    "confidence": 0.94,
    "blockchain_hash": "0xhabcdef1234567890abcdef1234567890ab",
    "transaction_hash": "tx_002",
    "verification_id": "65d4a5c3f7e8b9c0d1e2f3h5"
}
```

### Example 3: Get History

**Request:**
```bash
curl http://localhost:5000/api/history/john_doe
```

**Response:**
```json
{
    "username": "john_doe",
    "total_verifications": 5,
    "history": [
        {
            "id": 1,
            "status": "Genuine",
            "confidence": 0.94,
            "timestamp": "2024-02-23T10:30:00",
            "blockchain_hash": "0xhabcdef1234567890abcdef1234567890ab"
        }
    ]
}
```

## WebSocket (Future Enhancement)

Real-time updates via WebSocket:
```javascript
const socket = io('http://localhost:5000');

socket.on('verification_complete', (data) => {
    console.log('Verification:', data);
});
```

## Pagination (Future Enhancement)

Future versions will support pagination:
```
GET /api/history/{username}?page=1&per_page=10
```

## Authentication (Future Enhancement)

Future versions will use JWT tokens:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

For implementation examples, see frontend/app.js
