#!/bin/bash

# Article Generator Startup Script

echo "🚀 Starting Article Generator..."
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create a .env file with your OPENAI_API_KEY"
    echo ""
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Navigate to Django project
cd articlegenerator

# Check for migrations
echo "🔄 Checking database..."
python manage.py migrate --check > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "⚠️  Running migrations..."
    python manage.py migrate
fi

# Start server
echo ""
echo "✅ Starting development server..."
echo "📝 Access the application at: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python manage.py runserver

