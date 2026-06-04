from fastapi import APIRouter, HTTPException, status
from app.models import (
    ChatRequest, ChatResponse, HintRequest, HintResponse,
    CodeAnalysisRequest, CodeAnalysisResponse,
    EvaluationRequest, EvaluationResponse
)
from app.tutor_engine import DSATutor
from app.services.hint_service import get_hint
from app.services.complexity_service import analyze_complexity
from app.services.evaluator import evaluate_student_code

router = APIRouter()
tutor = DSATutor()


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """
    Send a message to the DSA tutor and get a response.
    
    - **problem**: The DSA problem statement
    - **student_message**: Your question or message
    - **history**: Previous conversation messages
    - **hint_level**: Level of hints (1-5)
    """
    try:
        # Validate inputs
        if not req.problem or len(req.problem.strip()) < 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Problem statement must be at least 10 characters"
            )
        
        if not req.student_message or len(req.student_message.strip()) < 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student message cannot be empty"
            )
        
        # Convert Message objects to dicts for tutor engine
        history_dicts = [
            {"role": msg.role, "content": msg.content}
            for msg in req.history
        ]
        
        # Get response from tutor
        response = tutor.get_response(
            problem=req.problem,
            student_message=req.student_message,
            history=history_dicts,
            hint_level=req.hint_level
        )
        
        return ChatResponse(
            response=response,
            hint_level=req.hint_level
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing request: {str(e)}"
        )


@router.post("/hints", response_model=HintResponse)
def get_hints(req: HintRequest):
    """
    Get guided hints for a problem.
    
    - **problem**: The DSA problem statement
    - **current_code**: Your current code attempt (optional)
    - **hint_level**: Desired hint level (1-5)
    """
    try:
        if not req.problem or len(req.problem.strip()) < 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Problem statement must be at least 10 characters"
            )
        
        hint_data = get_hint(
            problem=req.problem,
            current_code=req.current_code,
            hint_level=req.hint_level
        )
        
        return HintResponse(**hint_data)
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating hint: {str(e)}"
        )


@router.post("/analyze", response_model=CodeAnalysisResponse)
def analyze_code(req: CodeAnalysisRequest):
    """
    Analyze code for complexity and performance issues.
    
    - **code**: The code to analyze
    - **problem**: Problem context (optional)
    """
    try:
        if not req.code or len(req.code.strip()) < 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Code cannot be empty"
            )
        
        analysis = analyze_complexity(req.code)
        
        return CodeAnalysisResponse(
            complexity=analysis["time_complexity"],
            issues=analysis["issues"],
            suggestions=analysis["suggestions"]
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error analyzing code: {str(e)}"
        )


@router.post("/evaluate", response_model=EvaluationResponse)
def evaluate_code(req: EvaluationRequest):
    """
    Evaluate student code quality and get feedback.
    
    - **code**: The code to evaluate
    - **problem**: Problem context (optional)
    """
    try:
        if not req.code or len(req.code.strip()) < 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Code cannot be empty"
            )
        
        evaluation = evaluate_student_code(req.code, req.problem)
        
        return EvaluationResponse(
            feedback=evaluation["feedback"],
            quality_score=evaluation["quality_score"],
            suggestions=evaluation["suggestions"]
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error evaluating code: {str(e)}"
        )
