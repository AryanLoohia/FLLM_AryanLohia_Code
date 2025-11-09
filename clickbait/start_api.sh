#!/bin/bash
# Linux/Mac script to start the Clickbait Detection API

echo "========================================"
echo "Clickbait Detection API"
echo "========================================"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ and try again"
    exit 1
fi

echo "Starting API server..."
echo ""
echo "API will be available at:"
echo "  - http://localhost:8003"
echo "  - http://localhost:8003/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 run.py


