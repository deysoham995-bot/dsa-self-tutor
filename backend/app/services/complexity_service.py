import re


def analyze_complexity(code: str) -> dict:
    """
    Analyze time and space complexity of the provided code.
    
    Args:
        code: The code to analyze
    
    Returns:
        Dictionary with complexity analysis
    """
    
    time_complexity = _estimate_time_complexity(code)
    space_complexity = _estimate_space_complexity(code)
    issues = _identify_complexity_issues(code)
    
    return {
        "time_complexity": time_complexity,
        "space_complexity": space_complexity,
        "issues": issues,
        "suggestions": _suggest_optimizations(code, time_complexity)
    }


def _estimate_time_complexity(code: str) -> str:
    """Estimate time complexity from code structure."""
    
    code_lower = code.lower()
    
    # Count nested loops
    nested_for = code_lower.count('for')
    nested_while = code_lower.count('while')
    
    # Look for recursion
    has_recursion = 'def ' in code and ('return ' in code and re.search(r'\w+\([^)]*\)', code))
    
    # Count loop depth
    max_depth = _calculate_loop_depth(code)
    
    # Analyze complexity
    if max_depth >= 3:
        return "O(n³) or worse - highly nested loops"
    elif max_depth == 2:
        return "O(n²) - nested loops detected"
    elif max_depth == 1 and has_recursion:
        return "O(2^n) or O(n!) - exponential recursion (consider memoization)"
    elif max_depth == 1:
        return "O(n) - linear time"
    elif 'log' in code_lower or 'binary' in code_lower.lower():
        return "O(n log n) - likely using binary search or sorting"
    else:
        return "O(1) or O(n) - likely constant or linear"


def _estimate_space_complexity(code: str) -> str:
    """Estimate space complexity from code structure."""
    
    code_lower = code.lower()
    
    # Check for common space-using structures
    has_array_alloc = 'list(' in code_lower or '[]' in code
    has_dict = 'dict' in code_lower or '{' in code and ':' in code
    has_recursion = 'def ' in code and re.search(r'\w+\([^)]*\)', code)
    
    # Analyze patterns
    if has_dict and has_array_alloc:
        return "O(n) - HashMap and array usage"
    elif has_dict:
        return "O(n) - HashMap/dictionary storage"
    elif has_array_alloc:
        return "O(n) - Array allocation"
    elif has_recursion:
        return "O(n) - Recursion stack depth"
    else:
        return "O(1) - Constant space"


def _calculate_loop_depth(code: str) -> int:
    """Calculate maximum nesting depth of loops."""
    
    max_depth = 0
    current_depth = 0
    
    in_string = False
    string_char = None
    
    for i, char in enumerate(code):
        # Handle strings
        if char in ('"', "'") and (i == 0 or code[i-1] != '\\'):
            if not in_string:
                in_string = True
                string_char = char
            elif char == string_char:
                in_string = False
        
        if in_string:
            continue
        
        # Track loop keywords
        if code[i:i+3] in ('for', 'whi'):
            # Make sure it's a keyword, not part of a word
            before_ok = i == 0 or not code[i-1].isalnum()
            after_ok = i+3 >= len(code) or not code[i+3].isalnum()
            
            if before_ok and after_ok:
                current_depth += 1
                max_depth = max(max_depth, current_depth)
        
        # Count braces to track scope
        if char == '{' or char == ':':
            pass  # Python uses indentation, but we check for : in for/while
        elif char in ('}',):
            current_depth = max(0, current_depth - 1)
    
    return max_depth


def _identify_complexity_issues(code: str) -> list:
    """Identify complexity-related issues."""
    
    issues = []
    code_lower = code.lower()
    
    # Check for nested loops
    if code_lower.count('for') >= 2 or code_lower.count('while') >= 2:
        issues.append("⚠️  Nested loops detected - check if this is necessary")
    
    # Check for sorting without need
    if 'sort(' in code_lower and 'sorted(' in code_lower:
        issues.append("⚠️  Sorting operation found - O(n log n), ensure it's necessary")
    
    # Check for exponential patterns
    if re.search(r'2\s*\*\*', code) or '**' in code:
        issues.append("⚠️  Exponentiation detected - may indicate exponential complexity")
    
    # Check for string concatenation in loops
    if 'for' in code_lower and ('+=' in code and '"' in code or "'" in code):
        issues.append("⚠️  String concatenation in loop - inefficient, use list and join()")
    
    # Check for function calls in loops
    if 'for' in code_lower and re.search(r'for.*:\s*.*\w+\([^)]*\)', code):
        issues.append("⚠️  Function calls inside loop - may be expensive, consider optimization")
    
    return issues


def _suggest_optimizations(code: str, time_complexity: str) -> list:
    """Suggest optimizations based on complexity analysis."""
    
    suggestions = []
    
    if "O(n³)" in time_complexity or "O(n²)" in time_complexity:
        suggestions.append("Try using a more efficient algorithm (hash map, binary search, etc.)")
        suggestions.append("Consider if sorting first would help")
    
    if "O(2^n)" in time_complexity or "exponential" in time_complexity.lower():
        suggestions.append("Use dynamic programming with memoization")
        suggestions.append("Consider iterative approach instead of recursion")
    
    if "nested loops" in time_complexity:
        suggestions.append("Could you use a hash map to reduce one loop?")
        suggestions.append("Look for two-pointer or sliding window approach")
    
    if suggestions:
        return suggestions
    else:
        return ["Current complexity seems reasonable", "Consider edge cases for further optimization"]
