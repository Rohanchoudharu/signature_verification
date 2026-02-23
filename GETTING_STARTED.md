# Signature Verification Project - Getting Started

## 🚀 Quick Start (Choose One Method)

### Method 1: Run with Batch File (Windows Only)
```bash
# Double-click
run.bat

# Or from command line
run.bat
```

### Method 2: Run with Shell Script (macOS/Linux)
```bash
chmod +x run.sh
./run.sh
```

### Method 3: Docker (All Platforms)
```bash
docker-compose up
# Then open: http://localhost:8000
```

### Method 4: Manual Setup

#### Install Dependencies
```bash
cd backend
pip install -r requirements.txt
cd ..
```

#### Start Services

**Terminal 1 - Backend:**
```bash
cd backend
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
python -m http.server 8000
```

**Terminal 3 - MongoDB:**
```bash
mongod
```

Then open: **http://localhost:8000** 🎉

## 📚 Documentation

- **Setup Guide**: [docs/SETUP.md](docs/SETUP.md)
- **API Docs**: [docs/API_DOCS.md](docs/API_DOCS.md)  
- **Architecture**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Quick Start**: [QUICK_START.md](QUICK_START.md)
- **Implementation**: [IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md)
- **Project Summary**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## ✨ Features

✅ AI-powered signature verification  
✅ Blockchain immutable records  
✅ Web-based interface  
✅ Real-time verification  
✅ Verification history  
✅ Secure authentication  

## 🔧 System Requirements

- Python 3.8+
- MongoDB 5.0+
- 4GB RAM minimum
- 1GB disk space

## 📞 Support

Check the [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for troubleshooting.

---

**Ready to verify signatures? Start above! ⬆️**
