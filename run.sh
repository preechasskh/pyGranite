#!/bin/bash
# Granite-4.0 WebUI Launcher for Linux/Mac

echo "========================================"
echo "Granite-4.0 WebUI Launcher"
echo "========================================"
echo

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python -m venv venv"
    echo "Then run: source venv/bin/activate"
    echo "Then run: pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
python -c "import torch, transformers, fastapi" 2>/dev/null
if [ $? -ne 0 ]; then
    echo
    echo "Dependencies not found!"
    echo "Installing requirements..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo
        echo "Failed to install dependencies!"
        exit 1
    fi
fi

# Start the application
echo
echo "Starting Granite-4.0 WebUI..."
echo
echo "Access the UI at: http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo

# Set PYTHONPATH to include the project directory
export PYTHONPATH="$PWD"
python backend/app.py
