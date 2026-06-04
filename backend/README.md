# Backend - DSA Self-Tutor API

FastAPI backend for the DSA Self-Tutor application. Powers all tutoring, analysis, and evaluation features.

## Quick Start

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

# Run server
python -m uvicorn app.main:app --reload
```

Server runs at `http://localhost:8000`

## API Documentation

Access interactive documentation at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
app/
├── main.py              # FastAPI app with CORS, error handling
├── models.py            # Pydantic data models for validation
├── tutor_engine.py      # AI tutor using OpenAI GPT-4
├── prompts.py           # System prompts for the AI
├── routes/
│   └── tutor.py         # API endpoints (/chat, /hints, /analyze, /evaluate)
└── services/
    ├── hint_service.py      # 5-level hint generation
    ├── complexity_service.py # Time/space complexity analysis
    └── evaluator.py         # Code quality evaluation
```

## Endpoints

### POST `/api/tutor/chat`
Chat with the AI tutor about a DSA problem.

**Request:**
```json
{
  "problem": "Two Sum - find two numbers that add up to target",
  "student_message": "I don't know where to start",
  "history": [],
  "hint_level": 1
}
```

**Response:**
```json
{
  "response": "Let's break this down...",
  "hint_level": 1
}
```

### POST `/api/tutor/hints`
Get guided hints for a problem.

**Request:**
```json
{
  "problem": "Your problem",
  "current_code": "def solve():\n    pass",
  "hint_level": 2
}
```

**Response:**
```json
{
  "hint": "Consider a hash map approach...",
  "level": 2,
  "next_steps": ["Choose algorithm", "Implement solution"]
}
```

### POST `/api/tutor/analyze`
Analyze code complexity and performance.

**Request:**
```json
{
  "code": "for i in range(n):\n    for j in range(n):\n        print(i, j)",
  "problem": "optional context"
}
```

**Response:**
```json
{
  "complexity": "O(n²) - nested loops detected",
  "issues": ["Nested loops detected"],
  "suggestions": ["Use a more efficient algorithm"]
}
```

### POST `/api/tutor/evaluate`
Evaluate code quality and get feedback.

**Request:**
```json
{
  "code": "your code here",
  "problem": "optional problem context"
}
```

**Response:**
```json
{
  "feedback": ["Good use of comments"],
  "quality_score": 75,
  "suggestions": ["Consider adding error handling"]
}
```

## Environment Variables

Create `.env` file:
```
OPENAI_API_KEY=sk-...your-key...
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=False
```

## Services

### Hint Service (`hint_service.py`)
- **Level 1**: Conceptual hints only
- **Level 2**: Algorithmic direction
- **Level 3**: Pseudocode
- **Level 4**: Partial implementation
- **Level 5**: Full solution

### Complexity Service (`complexity_service.py`)
- Detects loop nesting depth
- Analyzes recursion patterns
- Identifies common inefficiencies
- Suggests optimizations

### Evaluator Service (`evaluator.py`)
- Code quality scoring (0-100)
- Best practices feedback
- Style and naming suggestions
- Pattern analysis

## Development

### Run with auto-reload
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Run without reload
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### With custom settings
```bash
# Debug mode
DEBUG=True python -m uvicorn app.main:app --reload

# Different port
python -m uvicorn app.main:app --port 8001
```

## Testing

```bash
# Manual testing with curl
curl -X POST "http://localhost:8000/api/tutor/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "problem": "Find two numbers that add up to a target",
    "student_message": "I am stuck",
    "history": [],
    "hint_level": 1
  }'
```

## Dependencies

See `requirements.txt` for full list:
- fastapi - Web framework
- pydantic - Data validation
- openai - GPT API client
- python-dotenv - Environment management
- uvicorn - ASGI server
- httpx - HTTP client

## Error Handling

The API returns appropriate HTTP status codes:
- `200 OK` - Successful request
- `400 Bad Request` - Invalid input
- `500 Internal Server Error` - Server error

Error responses:
```json
{
  "error": "Error message",
  "status_code": 400
}
```

## Security Notes

⚠️ **Important:**
- Never commit `.env` to version control
- Use `.env.example` as a template
- Rotate API keys regularly
- Use environment variables in production
- Implement rate limiting for production
- Add authentication if needed

## Deployment

### Docker
```bash
docker build -t dsa-tutor-backend .
docker run -p 8000:8000 -e OPENAI_API_KEY=your_key dsa-tutor-backend
```

### Production
- Use Gunicorn or similar production ASGI server
- Add authentication and rate limiting
- Enable HTTPS
- Configure appropriate CORS
- Monitor API usage and costs

---

For more information, see the main [README.md](../README.md)
