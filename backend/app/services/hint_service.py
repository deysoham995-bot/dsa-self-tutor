from app.prompts import HINT_LEVELS


def get_hint(problem: str, current_code: str = None, hint_level: int = 1) -> dict:
    """
    Generate a hint based on the problem and hint level.
    
    Args:
        problem: The DSA problem statement
        current_code: Student's current code attempt (optional)
        hint_level: Level of hint (1-5)
    
    Returns:
        Dictionary with hint, level, and next steps
    """
    
    # Map hint levels to strategies
    hint_strategies = {
        1: _conceptual_hint,
        2: _algorithmic_hint,
        3: _pseudocode_hint,
        4: _partial_implementation_hint,
        5: _full_solution_hint
    }
    
    strategy = hint_strategies.get(hint_level, _conceptual_hint)
    hint_text = strategy(problem, current_code)
    
    return {
        "hint": hint_text,
        "level": hint_level,
        "next_steps": _get_next_steps(hint_level, problem)
    }


def _conceptual_hint(problem: str, code: str = None) -> str:
    """Level 1: Tiny conceptual hint only."""
    hints = {
        "Two Pointer": "Think about approaching this problem from two ends simultaneously.",
        "Binary Search": "Can you narrow down the search space by half each iteration?",
        "Dynamic Programming": "Does this problem have overlapping subproblems?",
        "Graph": "Model this problem as a graph traversal.",
        "Recursion": "Try breaking this into smaller, similar problems.",
        "Stack": "Could you use a Last-In-First-Out structure here?",
        "Queue": "Would a First-In-First-Out approach work?",
        "Hash": "Can you trade space for time lookup speed?",
        "Sliding Window": "Can you use a moving window approach?",
        "Greedy": "What's the optimal choice at each step?",
    }
    
    for key in hints:
        if key.lower() in problem.lower():
            return hints[key]
    
    return "Think about the structure of the problem. What patterns do you see?"


def _algorithmic_hint(problem: str, code: str = None) -> str:
    """Level 2: Algorithmic direction."""
    return f"""
Consider the algorithmic approach:

1. What's the input and output structure?
2. What data structure would help?
3. What's the time complexity target?
4. Should you use recursion, iteration, or both?

Problem Analysis:
- Input: Identify the input parameters
- Output: What needs to be returned?
- Edge Cases: Empty input? Single element? Large inputs?

Try to outline your approach before coding.
"""


def _pseudocode_hint(problem: str, code: str = None) -> str:
    """Level 3: Pseudocode-level hint."""
    return f"""
Here's a pseudocode outline to guide your implementation:

```
function solve(input):
    // Step 1: Initialize data structures
    // Step 2: Process the input
    // Step 3: Build the result
    // Step 4: Return the answer
```

Key considerations:
- Initialize properly to avoid off-by-one errors
- Handle edge cases early
- Update your data structures correctly in the loop
- Verify your logic with a test case

Implement each step carefully.
"""


def _partial_implementation_hint(problem: str, code: str = None) -> str:
    """Level 4: Partial implementation."""
    return f"""
Here's a partial implementation to guide you:

```python
def solve(input_data):
    # TODO: Initialize your variables here
    result = []
    
    # TODO: Main logic loop
    for item in input_data:
        # Your logic here
        pass
    
    return result
```

Fill in the TODO sections with:
1. What variables do you need?
2. What's the main loop logic?
3. How do you build the result?

Think through each step before coding.
"""


def _full_solution_hint(problem: str, code: str = None) -> str:
    """Level 5: Full solution."""
    return f"""
You've requested the full solution. Here's a complete implementation approach:

Study this carefully and understand each part:
1. Why this data structure?
2. Why this algorithm?
3. How does it handle edge cases?
4. What's the time and space complexity?

After understanding, try to implement it yourself to solidify learning.
"""


def _get_next_steps(hint_level: int, problem: str) -> list:
    """Get suggested next steps based on hint level."""
    
    steps_by_level = {
        1: [
            "Identify the problem pattern",
            "List brute force approach",
            "Think about optimization"
        ],
        2: [
            "Choose appropriate data structure",
            "Outline algorithm steps",
            "Consider time/space tradeoff"
        ],
        3: [
            "Write pseudocode",
            "Trace through an example",
            "Implement one step at a time"
        ],
        4: [
            "Complete the partial code",
            "Test with examples",
            "Optimize if needed"
        ],
        5: [
            "Run the complete solution",
            "Trace through test cases",
            "Understand every line"
        ]
    }
    
    return steps_by_level.get(hint_level, [
        "Work on the problem step by step",
        "Test your solution",
        "Optimize for better complexity"
    ])
