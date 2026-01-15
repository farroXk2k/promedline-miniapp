#!/bin/bash

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}ProMedLine Telegram Mini App - Startup Script${NC}\n"

# Function to check if port is in use
is_port_in_use() {
    lsof -i :$1 > /dev/null 2>&1
    return $?
}

# Check if ports are available
echo "Checking ports..."
if is_port_in_use 5000; then
    echo -e "${RED}Error: Port 5000 is already in use${NC}"
    echo "Kill the process: lsof -ti:5000 | xargs kill -9"
    exit 1
fi

if is_port_in_use 8080; then
    echo -e "${YELLOW}Warning: Port 8080 is already in use${NC}"
    echo "Frontend will try to use next available port"
fi

echo -e "${GREEN}✓ Ports are available${NC}\n"

# Start Backend
echo -e "${YELLOW}Starting Backend (Flask)...${NC}"
cd backend
pip install -r requirements.txt > /dev/null 2>&1
python app.py &
BACKEND_PID=$!
echo -e "${GREEN}✓ Backend started (PID: $BACKEND_PID)${NC}"
echo -e "${GREEN}  Server: http://localhost:5000${NC}\n"

sleep 2

# Start Frontend
echo -e "${YELLOW}Starting Frontend (Vue)...${NC}"
cd ../pro-med-line
npm install > /dev/null 2>&1
npm run serve &
FRONTEND_PID=$!
echo -e "${GREEN}✓ Frontend started (PID: $FRONTEND_PID)${NC}"
echo -e "${GREEN}  Server: http://localhost:8080${NC}\n"

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Both servers are running!${NC}"
echo -e "${GREEN}========================================${NC}\n"

echo "Frontend: http://localhost:8080"
echo "Backend:  http://localhost:5000"
echo ""
echo "To stop servers, press Ctrl+C or run:"
echo "  kill $BACKEND_PID $FRONTEND_PID"
echo ""

# Keep script running
wait
