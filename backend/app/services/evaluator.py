import re


def evaluate_student_code(code: str, problem: str = None) -> dict:
    """
    Evaluate student's code and provide feedback.
    
    Args:
        code: The code to evaluate
        problem: The problem context (optional)
    
    Returns:
        Dictionary with feedback, score, and suggestions
    """
    
    feedback = _generate_feedback(code, problem)
    quality_score = _calculate_quality_score(code, feedback)
    suggestions = _generate_suggestions(code, problem)
    
    return {
        "feedback": feedback,
        "quality_score": quality_score,
        "suggestions": suggestions
    }


def _generate_feedback(code: str, problem: str = None) -> list:
    """Generate feedback on the code."""
    
    feedback = []
    code_lower = code.lower()
    
    # Check for comments
    has_comments = '#' in code or '"""' in code or "'''" in code
    if not has_comments:
        feedback.append("💡 Add comments to explain your logic")
    else:
        feedback.append("✓ Good use of comments")
    
    # Check for meaningful variable names
    if re.search(r'\b[a-z]\b|\ba\b|\bb\b|\bc\b', code):
        feedback.append("⚠️  Use more descriptive variable names (e.g., 'current_node' instead of 'n')")
    else:
        feedback.append("✓ Good variable naming")
    
    # Check for error handling
    if 'try' in code_lower and 'except' in code_lower:
        feedback.append("✓ Good error handling with try-except")
    else:
        feedback.append("�� Consider adding error handling for edge cases")
    
    # Check for unnecessary sort
    if 'sort(' in code_lower:
        feedback.append("❓ You're using sort. Is sorting necessary for this problem?")
    
    # Check for nested loops
    if code_lower.count('for') >= 2:
        feedback.append("⚠️  Multiple nested loops detected. Can you optimize?")
    
    # Check for function length
    lines = code.split('\n')
    if len(lines) > 50:
        feedback.append("💡 Consider breaking this into smaller functions")
    
    # Check for base case in recursion
    if 'def ' in code and re.search(r'return.*def', code, re.DOTALL):
        if 'if' not in code:
            feedback.append("⚠️  Recursive function detected. Add a base case check")
    
    # Check for None handling
    if 'None' not in code:
        feedback.append("💡 Consider checking for None/null edge cases")
    
    # Check for redundancy
    if code.count('for') == 2 and code_lower.count('if') > 3:
        feedback.append("⚠️  Consider if you're checking the same condition multiple times")
    
    return feedback


def _calculate_quality_score(code: str, feedback: list) -> float:
    """Calculate code quality score 0-100."""
    
    score = 50  # Base score
    code_lower = code.lower()
    
    # Add points for good practices
    if '#' in code or '"""' in code:
        score += 10
    
    if 'try' in code_lower and 'except' in code_lower:
        score += 10
    
    if len(code.split('\n')) < 30:
        score += 5
    
    if re.search(r'[a-z_]+[a-z0-9_]*\s*=', code):  # Decent variable names
        score += 10
    
    # Subtract points for issues
    if 'TODO' in code or 'FIXME' in code:
        score -= 10
    
    if code_lower.count('for') >= 3:
        score -= 10
    
    if 'sort(' in code_lower:
        score -= 5
    
    # Penalize poor practices
    negative_patterns = [
        (r'\b[a-z]\s*=', 3),  # Single letter vars
        (r'print\(', 2),      # Debug prints left in
        (r'pass', 2),         # Incomplete code
    ]
    
    for pattern, penalty in negative_patterns:
        if re.search(pattern, code):
            score -= penalty
    
    # Ensure score is in range
    return max(0, min(100, score))


def _generate_suggestions(code: str, problem: str = None) -> list:
    """Generate suggestions for improvement."""
    
    suggestions = []
    code_lower = code.lower()
    
    # Algorithmic suggestions
    if 'sort(' in code_lower:
        suggestions.append("Before using sort, ask: Is sorting necessary? Can I solve without it?")
    
    if code_lower.count('for') >= 2:
        suggestions.append("Review the nested loops. Could a hash map eliminate one loop?")
    
    if 'if' in code and 'for' in code_lower:
        if code_lower.count('if') > 3:
            suggestions.append("Many conditions detected. Consider using a data structure instead")
    
    # Code quality suggestions
    if not any(c in code for c in '#"""\''):
        suggestions.append("Add comments to explain your algorithm")
    
    if 'TODO' in code or 'FIXME' in code or 'XXX' in code:
        suggestions.append("Remove TODO comments and complete the implementation")
    
    # Pattern suggestions
    if '+=' in code and ('"' in code or "'" in code):
        if 'for' in code_lower:
            suggestions.append("Use list and join() instead of string concatenation in loops")
    
    # Testing suggestions
    suggestions.append("Test with edge cases: empty input, single element, duplicates")
    suggestions.append("Verify your solution works with the provided examples")
    
    # Optimization suggestions
    if code_lower.count('for') >= 2 and 'while' not in code_lower:
        suggestions.append("Consider if a while loop with two pointers could work")
    
    return suggestions[:5]  # Return top 5 suggestions
