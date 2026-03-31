#!/bin/bash

# AuRUM ERP - Startup Script
echo "🏆 AuRUM ERP - Precious Metals Financial Dashboard"
echo "=================================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Initialize database if it doesn't exist
if [ ! -f "precious_metals_erp.db" ]; then
    echo "🗄️ Initializing database..."
    python3 -c "from database import init_database, seed_initial_data, generate_sample_transactions; init_database(); seed_initial_data(); generate_sample_transactions(); print('Database initialized successfully!')"
fi

# Start the application
echo "🚀 Starting AuRUM ERP Dashboard..."
echo "📊 Dashboard will be available at: http://localhost:5000"
echo "🔄 Auto-refresh enabled (every 2 hours)"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

python3 app.py
