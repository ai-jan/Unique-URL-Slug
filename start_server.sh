#!/bin/bash

# MCP AI Instructions Server Startup Script

echo "Starting MCP AI Instructions Server..."
echo "========================================"

# Check if Python3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed or not in PATH"
    exit 1
fi

# Check if dependencies are installed
echo "Checking dependencies..."
python3 -c "import mcp" 2>/dev/null || {
    echo "Installing dependencies..."
    python3 -m pip install -r requirements.txt
}

echo "Dependencies OK"
echo ""

# Start the server
echo "Starting MCP server..."
echo "Press Ctrl+C to stop the server"
echo ""

python3 mcp_server.py