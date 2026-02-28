#!/bin/bash
# Adaptive Education AI - Startup Script

echo "=========================================="
echo "🎓 Adaptive Education AI - Starting..."
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install it first."
    exit 1
fi

echo "✓ Python 3 found"

# Check if .env file exists
if [ ! -f ".env/.env" ]; then
    echo "❌ .env file not found!"
    echo "📋 Creating .env from example..."
    if [ -f ".env.example" ]; then
        cp .env.example .env/.env
        echo "✓ .env file created. Please edit it with your API keys."
    else
        echo "❌ .env.example not found"
        exit 1
    fi
fi

# Check if API key is set
if grep -q "sk_your_openai_key_here" ".env/.env" || grep -q "OPENAI_API_KEY=$" ".env/.env"; then
    echo "⚠️  WARNING: OPENAI_API_KEY not configured!"
    echo "📋 Please edit .env/.env and add your OpenAI API key"
    echo "   Get it from: https://platform.openai.com/api-keys"
    echo ""
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating Python virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements_fixed.txt > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed"
else
    echo "⚠️  Some dependencies may have failed to install"
fi

echo ""
echo "=========================================="
echo "🚀 Starting Backend Server..."
echo "=========================================="
PORT=${PORT:-8000}
echo "Server will start on: http://localhost:${PORT}"
echo "API Documentation: http://localhost:${PORT}/docs"
echo ""
echo "To stop the server, press Ctrl+C"
echo "=========================================="
echo ""

# Start the backend
cd backend
python -m uvicorn main:app --host localhost --port ${PORT} --reload

# Note: In production, you would also start the frontend separately
# For now, access the frontend at: http://localhost:8000/
