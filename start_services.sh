#!/bin/bash

# Video Silence Remover - Multi-Service Startup Script
# This script starts both FastAPI and Streamlit services

echo "🚀 Starting Video Silence Remover Services..."

# Create necessary directories
mkdir -p temp logs

# Function to check if a port is in use
check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo "⚠️  Port $port is already in use"
        return 1
    else
        echo "✅ Port $port is available"
        return 0
    fi
}

# Check if ports are available
echo "🔍 Checking port availability..."
if ! check_port 8000; then
    echo "❌ Port 8000 is already in use. Please stop the service using this port."
    exit 1
fi

if ! check_port 8501; then
    echo "❌ Port 8501 is already in use. Please stop the service using this port."
    exit 1
fi

# Start FastAPI in background
echo "🌐 Starting FastAPI server on port 8000..."
uvicorn app:app --host 0.0.0.0 --port 8000 --log-level info &
FASTAPI_PID=$!

# Wait for FastAPI to start
echo "⏳ Waiting for FastAPI to start..."
sleep 10

# Check if FastAPI is running
if ! curl -f http://localhost:8000/health >/dev/null 2>&1; then
    echo "❌ FastAPI failed to start properly"
    kill $FASTAPI_PID 2>/dev/null
    exit 1
fi

echo "✅ FastAPI is running successfully"

# Start Streamlit
echo "🎨 Starting Streamlit UI on port 8501..."
streamlit run ui.py \
    --server.port=8501 \
    --server.address=0.0.0.0 \
    --server.headless=true \
    --server.enableCORS=false \
    --server.enableXsrfProtection=false \
    --browser.gatherUsageStats=false

# Cleanup function
cleanup() {
    echo "🛑 Shutting down services..."
    kill $FASTAPI_PID 2>/dev/null
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Wait for any process to exit
wait
