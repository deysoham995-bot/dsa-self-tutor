from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Message(BaseModel):
    """Represents a single message in the conversation."""
    role: str = Field(..., description="Either 'user', 'assistant', or 'system'")
    content: str = Field(..., description="Message content")


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    problem: str = Field(..., description="The DSA problem statement", min_length=10)
    student_message: str = Field(..., description="Student's message/question", min_length=1)
    history: List[Message] = Field(default_factory=list, description="Previous conversation history")
    hint_level: int = Field(default=1, ge=1, le=5, description="Hint level from 1 to 5")


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str = Field(..., description="Tutor's response")
    hint_level: int = Field(..., description="Hint level used")


class HintRequest(BaseModel):
    """Request model for hints endpoint."""
    problem: str = Field(..., description="The DSA problem statement", min_length=10)
    current_code: Optional[str] = Field(None, description="Student's current code attempt")
    hint_level: int = Field(default=1, ge=1, le=5, description="Desired hint level")


class HintResponse(BaseModel):
    """Response model for hints endpoint."""
    hint: str = Field(..., description="The hint")
    level: int = Field(..., description="Hint level provided")
    next_steps: List[str] = Field(..., description="Suggested next steps")


class CodeAnalysisRequest(BaseModel):
    """Request model for code analysis endpoint."""
    code: str = Field(..., description="Code to analyze", min_length=1)
    problem: Optional[str] = Field(None, description="The problem context")


class CodeAnalysisResponse(BaseModel):
    """Response model for code analysis endpoint."""
    complexity: str = Field(..., description="Time/space complexity analysis")
    issues: List[str] = Field(..., description="Identified issues")
    suggestions: List[str] = Field(..., description="Improvement suggestions")


class EvaluationRequest(BaseModel):
    """Request model for evaluation endpoint."""
    code: str = Field(..., description="Code to evaluate", min_length=1)
    problem: Optional[str] = Field(None, description="The problem context")


class EvaluationResponse(BaseModel):
    """Response model for evaluation endpoint."""
    feedback: List[str] = Field(..., description="Feedback on the code")
    quality_score: float = Field(..., ge=0, le=100, description="Code quality score 0-100")
    suggestions: List[str] = Field(..., description="Improvement suggestions")


class ErrorResponse(BaseModel):
    """Standard error response."""
    error: str = Field(..., description="Error message")
    status_code: int = Field(..., description="HTTP status code")


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., description="Service status")
    timestamp: str = Field(..., description="Current timestamp")
    version: str = Field(default="1.0.0", description="API version")
