# Quick Start Guide

## 5-Minute Setup

### Windows
```bash
# 1. Install dependencies
cd backend
pip install -r requirements.txt
cd ..

# 2. Start MongoDB (Run as Administrator)
mongod

# 3. In new terminal - Start Flask
cd backend
python app.py

# 4. In new terminal - Start Frontend
cd frontend
python -m http.server 8000
```

### macOS/Linux
```bash
# 1. Install dependencies
cd backend
pip3 install -r requirements.txt
cd ..

# 2. Start MongoDB (Terminal 1)
brew services start mongodb-community  # macOS
# or
sudo systemctl start mongod  # Linux

# 3. Start Flask (Terminal 2)
cd backend
python3 app.py

# 4. Start Frontend (Terminal 3)
cd frontend
python3 -m http.server 8000
```

### Access
Open browser to **http://localhost:8000**

## What to Do First

1. **Register**: Go to "Register Signature", draw your signature
2. **Verify**: Go to "Verify Signature", draw again
3. **Check History**: See verification records
4. **View Blockchain**: See tamper-proof records

## Key Files to Understand

- `frontend/index.html` - Main web interface
- `backend/app.py` - REST API server
- `backend/src/signature_model.py` - ML model
- `backend/blockchain/blockchain_manager.py` - Blockchain operations

## Common Issues

| Problem | Solution |
|---------|----------|
| Port 5000 in use | `netstat -ano \| findstr :5000` (Windows) or `lsof -i :5000` (Mac) |
| MongoDB not running | Start MongoDB service manually |
| Module not found | Run `pip install -r requirements.txt` |
| CORS error | Ensure backend is running |

## Next Steps

1. Read [SETUP.md](SETUP.md) for detailed installation
2. Check [API_DOCS.md](API_DOCS.md) for API reference
3. Review [PROJECT_ARCHITECTURE.md](PROJECT_ARCHITECTURE.md)
4. Train model with real data

## Need Help?

- Check logs: `app.log`
- MongoDB shell: `mongosh`
- API test: postman or curl

**Happy Verifying!** 🎉
