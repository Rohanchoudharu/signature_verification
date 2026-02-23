# Verification Script

This file helps verify that all systems are working correctly.

## Manual Verification Steps

### 1. Verify Python Installation
```bash
python --version
# Should show Python 3.8 or higher
```

### 2. Verify MongoDB
```bash
mongosh
show dbs
exit
# Should connect and show databases
```

### 3. Verify Flask Installation
```bash
pip show flask
# Should show Flask version
```

### 4. Verify Backend
```bash
cd backend
python app.py
# Then in browser: http://localhost:5000/api/health
# Should return: {"status": "healthy", "timestamp": "..."}
```

### 5. Verify Frontend
```bash
cd frontend
python -m http.server 8000
# Then in browser: http://localhost:8000
# Should show signature verification interface
```

### 6. Verify API
```bash
curl http://localhost:5000/api/stats
# Should return JSON with statistics
```

## Automated Verification

Run all checks at once:
```bash
python backend/utils.py --diagnostics
```

This verifies:
- ✓ MongoDB connection
- ✓ API health
- ✓ ML model
- ✓ Blockchain

## Troubleshooting

If any check fails:
1. Read error message carefully
2. Check corresponding setup guide
3. Verify all prerequisites installed
4. Check firewall settings
5. Review port usage

## Success Indicators

✓ Backend responds to health check  
✓ Frontend loads in browser  
✓ MongoDB stores test data  
✓ ML model loads without errors  
✓ Blockchain initializes  

All checks passing? You're ready to use the system! 🎉
