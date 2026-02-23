# Installation and Setup Guide

## System Requirements

### Minimum
- CPU: 2-Core processor
- RAM: 4 GB
- Storage: 5 GB free space
- OS: Windows 7+, macOS 10.12+, or Linux

### Recommended
- CPU: 4+ Core processor
- RAM: 8 GB+
- Storage: 10 GB SSD
- OS: Windows 10/11, macOS 12+, or Linux (Ubuntu 20.04+)

## Step-by-Step Installation

### 1. Install Python

#### Windows
1. Download Python 3.10+ from [python.org](https://www.python.org/)
2. Run the installer
3. **Important**: Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
```bash
python --version
pip --version
```

#### macOS
```bash
# Using Homebrew
brew install python@3.10
# Verify
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
python3 --version
```

### 2. Install MongoDB

#### Windows
1. Visit [mongodb.com/try/download/community](https://www.mongodb.com/try/download/community)
2. Download Community Server
3. Run MSI installer
4. Accept license agreement
5. Choose "Complete" setup
6. Configure MongoDB as a service
7. Click "Install"

#### macOS
```bash
brew install mongodb-community
brew services start mongodb-community
```

#### Linux (Ubuntu)
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-5.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/5.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-5.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
```

### 3. Install Node.js (Optional - for web server)

Download from [nodejs.org](https://nodejs.org/) or:

#### Ubuntu/Debian
```bash
curl -sL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
```

#### macOS
```bash
brew install node
```

### 4. Clone/Setup Project

```bash
# Navigate to project directory
cd signature-verification-blockchain

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install backend dependencies
cd backend
pip install -r requirements.txt

# Go back to root
cd ..
```

### 5. Configure Environment

Create `.env` file in `backend/` directory:
```
# Server Configuration
HOST=0.0.0.0
PORT=5000
DEBUG=True
SECRET_KEY=your-secret-key-here

# Database Configuration
MONGO_URI=mongodb://localhost:27017/signature_verification

# Blockchain Configuration
BLOCKCHAIN_TYPE=local
ETHEREUM_NETWORK=ganache
ETHEREUM_RPC_URL=http://localhost:8545
CONTRACT_ADDRESS=
PRIVATE_KEY=

# API Configuration
JWT_SECRET_KEY=your-jwt-secret-key

# Logging
LOG_LEVEL=INFO
LOG_FILE=app.log
```

### 6. Start Services

#### Terminal 1 - MongoDB
```bash
# Windows
mongod

# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

#### Terminal 2 - Flask Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python app.py
```

#### Terminal 3 - Frontend Server
```bash
cd frontend
# Option 1: Python
python -m http.server 8000

# Option 2: Node.js
npx http-server . -p 8000

# Option 3: Live Server (if installed in VS Code)
# Use VS Code Live Server extension
```

### 7. Access Application

Open browser and navigate to: **http://localhost:8000**

## Optional: Ethereum Setup (for blockchain testing)

### Install Ganache
```bash
npm install -g ganache-cli
# or
npm install -g @ganache/cli
```

### Start Ganache
```bash
ganache-cli --host 0.0.0.0 --port 8545
```

### Deploy Smart Contract
```bash
# Install Truffle
npm install -g truffle

# Compile contracts
truffle compile

# Deploy to Ganache
truffle migrate
```

## Docker Setup (Optional)

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  mongodb:
    image: mongo:5.0
    ports:
      - "27017:27017"
    environment:
      MONGO_INITDB_DATABASE: signature_verification

  backend:
    build: ./backend
    ports:
      - "5000:5000"
    depends_on:
      - mongodb
    environment:
      MONGO_URI: mongodb://mongodb:27017/signature_verification

  frontend:
    image: node:18
    working_dir: /app/frontend
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    command: npx http-server . -p 8000
```

Run with Docker:
```bash
docker-compose up
```

## Verification

1. **Check Backend**: Visit `http://localhost:5000/api/health`
2. **Check Frontend**: Visit `http://localhost:8000`
3. **Check MongoDB**: 
```bash
mongosh
show dbs
```

## Troubleshooting

### Python not found
- Ensure Python is in PATH
- Restart terminal/IDE

### MongoDB connection refused
- Check MongoDB is running
- Verify connection string in .env

### Port already in use
- Change PORT in .env
- Or kill existing process

### CORS errors
- Ensure Flask backend is running with CORS enabled
- Check frontend URL in allowed origins

### Module import errors
- Activate virtual environment
- Reinstall requirements: `pip install -r requirements.txt`

## Next Steps

1. Register a test user
2. Draw signature
3. Verify with same signature
4. Check blockchain records
5. Review API documentation

For detailed API documentation, see [API_DOCS.md](API_DOCS.md)
