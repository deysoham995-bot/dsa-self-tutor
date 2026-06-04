# 🎓 DSA Self-Tutor

An AI-powered Data Structures and Algorithms (DSA) tutoring platform that helps you solve problems step-by-step without giving direct answers. Perfect for practicing on LeetCode, CodeSignal, or any other coding platform.

## ✨ Features

### 🤖 Intelligent Tutoring
- **5-Level Hint System**: From minimal conceptual hints to full solutions
- **Guided Learning**: Step-by-step guidance without spoilers
- **Adaptive Feedback**: Responses tailored to your understanding level
- **Problem-Aware**: Context-aware hints based on the specific problem

### 📊 Code Analysis
- **Complexity Analysis**: Automatic time and space complexity detection
- **Code Quality Evaluation**: Feedback on code structure and patterns
- **Performance Issues**: Identifies optimization opportunities
- **Best Practices**: Suggests coding improvements

### 💬 Interactive Chat
- **Real-time Conversation**: Chat interface for natural problem-solving
- **Chat History**: Maintain conversation context
- **Multi-problem Support**: Work on multiple problems simultaneously

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- OpenAI API Key

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Run the server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Set up environment variables (already configured in .env.local)

# Run development server
npm run dev
```

Frontend will be available at `http://localhost:3000`

## 📚 API Documentation

### Endpoints

#### 1. Chat Endpoint
```
POST /api/tutor/chat
```
**Request:**
```json
{
  "problem": "Find the two numbers that add up to target",
  "student_message": "I'm not sure how to start",
  "history": [],
  "hint_level": 1
}
```

**Response:**
```json
{
  "response": "Let's think about this step by step...",
  "hint_level": 1
}
```

#### 2. Hints Endpoint
```
POST /api/tutor/hints
```
**Request:**
```json
{
  "problem": "Your problem statement",
  "current_code": "def solution():\n    pass",
  "hint_level": 2
}
```

**Response:**
```json
{
  "hint": "Consider using a hash map...",
  "level": 2,
  "next_steps": ["Choose data structure", "Implement algorithm"]
}
```

#### 3. Code Analysis Endpoint
```
POST /api/tutor/analyze
```
**Request:**
```json
{
  "code": "your code here",
  "problem": "problem context"
}
```

**Response:**
```json
{
  "complexity": "O(n²) - nested loops detected",
  "issues": ["Nested loops detected - check if this is necessary"],
  "suggestions": ["Try using a more efficient algorithm"]
}
```

#### 4. Code Evaluation Endpoint
```
POST /api/tutor/evaluate
```
**Request:**
```json
{
  "code": "your code here",
  "problem": "problem context"
}
```

**Response:**
```json
{
  "feedback": ["✓ Good use of comments"],
  "quality_score": 75,
  "suggestions": ["Consider breaking this into smaller functions"]
}
```

## 🎯 Hint Levels Explained

| Level | Name | What You Get |
|-------|------|-------------|
| 1 | 🤔 Minimal | Tiny conceptual hints about the problem pattern |
| 2 | 💡 Concepts | Algorithmic direction and data structure suggestions |
| 3 | 📝 Algorithm | Pseudocode outline of the solution |
| 4 | ✍️ Partial | Partial implementation with TODOs |
| 5 | ✅ Full | Complete solution (use when stuck!) |

## 💻 Usage Guide

### Solving a Problem

1. **Copy the Problem**
   - Paste your DSA problem statement in the problem area
   - This can be from LeetCode, CodeSignal, or any platform

2. **Set Your Hint Level**
   - Start with Level 1 (minimal hints)
   - Gradually increase as needed
   - Each level provides more detail

3. **Ask Questions**
   - Describe what you've tried
   - Ask specific questions
   - The tutor responds with guidance

4. **Use Code Analysis**
   - Click "Analyze Code" to check complexity
   - Get feedback on code quality
   - See optimization suggestions

5. **Learn and Implement**
   - Understand each hint
   - Implement the solution
   - Test with edge cases

### Best Practices

✅ **Do:**
- Start with low hint levels
- Try to solve before increasing hint level
- Analyze your code after implementing
- Test multiple test cases
- Understand the solution, don't memorize

❌ **Don't:**
- Jump directly to full solutions
- Copy-paste without understanding
- Skip complexity analysis
- Ignore edge cases
- Rush through the learning process

## 🏗️ Project Structure

```
dsa-self-tutor/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app setup
│   │   ├── models.py            # Pydantic models
│   │   ├── tutor_engine.py      # AI tutor logic
│   │   ├── prompts.py           # System prompts
│   │   ├── routes/
│   │   │   └── tutor.py         # API endpoints
│   │   └── services/
│   │       ├── hint_service.py  # Hint generation
│   │       ├── complexity_service.py  # Complexity analysis
│   │       └── evaluator.py     # Code evaluation
│   ├── requirements.txt
│   ├── .env.example
│   └── .gitignore
├── frontend/
│   ├── app/
│   │   ├── page.tsx             # Main page
│   │   ├── layout.tsx           # Layout
│   │   ├── components/          # React components
│   │   └── globals.css          # Global styles
│   ├── lib/
│   │   ├── api.ts               # API client
│   │   └── types.ts             # TypeScript types
│   ├── package.json
│   ├── .env.local
│   └── tsconfig.json
└── README.md
```

## 🔧 Configuration

### Backend Configuration

Create `backend/.env`:
```bash
OPENAI_API_KEY=your_api_key_here
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=False
```

### Frontend Configuration

`frontend/.env.local` is already set up:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

For production, update the API URL.

## 📦 Dependencies

### Backend
- **FastAPI**: Modern web framework
- **Pydantic**: Data validation
- **OpenAI**: GPT-4 API
- **python-dotenv**: Environment variables
- **Uvicorn**: ASGI server

### Frontend
- **Next.js**: React framework
- **TypeScript**: Type safety
- **Tailwind CSS**: Styling
- **Axios**: HTTP client

## 🚀 Deployment

### Deploy Backend

#### Heroku
```bash
cd backend
heroku login
heroku create your-tutor-backend
git push heroku main
```

#### Docker
```bash
cd backend
docker build -t dsa-tutor-backend .
docker run -p 8000:8000 -e OPENAI_API_KEY=your_key dsa-tutor-backend
```

### Deploy Frontend

#### Vercel (Recommended)
```bash
cd frontend
vercel
```

#### Docker
```bash
cd frontend
npm run build
docker build -t dsa-tutor-frontend .
docker run -p 3000:3000 dsa-tutor-frontend
```

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Important Notes

- **API Key Security**: Never commit your `.env` file to version control
- **Rate Limiting**: Be aware of OpenAI API rate limits and costs
- **Content**: Always verify solutions are correct for your platform
- **Learning**: Use this as a learning tool, not just for answers

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check if Python 3.9+ is installed
python --version

# Check if virtual environment is activated
source venv/bin/activate

# Verify dependencies installed
pip install -r requirements.txt
```

### Frontend can't connect to backend
```bash
# Check backend is running
curl http://localhost:8000

# Verify API URL in .env.local
cat frontend/.env.local

# Check browser console for CORS errors
```

### OpenAI API errors
- Verify your API key is correct
- Check your account has sufficient credits
- Ensure API key has necessary permissions

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the documentation

---

Made with ❤️ for DSA learners everywhere!
