#!/bin/bash

# 🚀 DSA Self-Tutor - Quick Start Script

echo "🎓 DSA Self-Tutor - Starting Application"
echo "=========================================="

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

echo -e "${BLUE}📋 Checking requirements...${NC}"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.8+"
    exit 1
fi
echo -e "${GREEN}✅ Python3 found${NC}"

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi
echo -e "${GREEN}✅ Node.js found${NC}"

# Check npm
if ! command -v npm &> /dev/null; then
    echo "❌ npm not found. Please install npm"
    exit 1
fi
echo -e "${GREEN}✅ npm found${NC}"

echo ""
echo -e "${BLUE}🔧 Setting up backend...${NC}"

# Backend setup
cd backend

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ backend/.env not found"
    echo "Please create backend/.env with:"
    echo "  OPENAI_API_KEY=your_api_key_here"
    echo "  SERVER_HOST=0.0.0.0"
    echo "  SERVER_PORT=8000"
    exit 1
fi

echo -e "${GREEN}✅ backend/.env found${NC}"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "📦 Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies
echo "📦 Installing backend dependencies..."
pip install -q -r requirements.txt 2>/dev/null

cd ..

echo ""
echo -e "${BLUE}🔧 Setting up frontend...${NC}"

cd frontend

# Install npm dependencies
if [ ! -d "node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    npm install -q 2>/dev/null
fi

echo -e "${GREEN}✅ Setup complete!${NC}"

echo ""
echo -e "${BLUE}════════════════════════════════════════${NC}"
echo -e "${GREEN}🎉 Ready to start!${NC}"
echo -e "${BLUE}════════════════════════════════════════${NC}"
echo ""
echo "To start the application, run these commands in separate terminals:"
echo ""
echo -e "${GREEN}Terminal 1 (Backend):${NC}"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000"
echo ""
echo -e "${GREEN}Terminal 2 (Frontend):${NC}"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo -e "${GREEN}Then open:${NC}"
echo "  🌐 http://localhost:3000"
echo ""
