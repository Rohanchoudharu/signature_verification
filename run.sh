#!/bin/bash
# Shell script to start all services (macOS/Linux)

echo "Starting Blockchain Signature Verification System..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed!"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

# Check if MongoDB is running
if ! mongosh --eval "db.adminCommand('ping')" &> /dev/null; then
    echo "Warning: MongoDB might not be running!"
    echo "Starting MongoDB..."
    if command -v brew &> /dev/null; then
        brew services start mongodb-community
    else
        sudo systemctl start mongod
    fi
    sleep 3
fi

# Create virtual environment if it doesn't exist
if [ ! -d "backend/venv" ]; then
    echo "Creating virtual environment..."
    cd backend
    python3 -m venv venv
    cd ..
fi

# Activate virtual environment
source backend/venv/bin/activate

# Install requirements if not already installed
echo "Checking dependencies..."
pip list | grep -q Flask
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r backend/requirements.txt
fi

# Show menu
echo ""
echo "What would you like to start?"
echo "1. Start all services (Backend + Frontend)"
echo "2. Start Backend only"
echo "3. Start Frontend only"
echo "4. Run diagnostics"
echo "5. Train model"
echo "6. Exit"
echo ""
read -p "Enter your choice (1-6): " choice

case $choice in
    1)
        echo "Starting all services..."
        open -a Terminal "python backend/app.py"
        sleep 2
        open -a Terminal "cd frontend && python -m http.server 8000"
        echo ""
        echo "Services started!"
        echo "Backend: http://localhost:5000"
        echo "Frontend: http://localhost:8000"
        ;;
    2)
        echo "Starting backend..."
        python backend/app.py
        ;;
    3)
        echo "Starting frontend..."
        cd frontend
        python -m http.server 8000
        ;;
    4)
        echo "Running diagnostics..."
        python backend/utils.py --diagnostics
        ;;
    5)
        echo "Training model..."
        python backend/train.py
        ;;
    6)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid choice!"
        ;;
esac
