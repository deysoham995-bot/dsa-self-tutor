from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path
from typing import Optional, List

from app.prompts import SYSTEM_PROMPT

# Load .env file from backend directory
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables. Make sure backend/.env file exists with OPENAI_API_KEY set.")

client = OpenAI(api_key=api_key)

class DSATutor:
    def __init__(self):
        self.model = "gpt-4o-mini"
        self.temperature = 0.7
        self.max_tokens = 2000

    def get_response(
        self,
        problem: str,
        student_message: str,
        history: Optional[List[dict]] = None,
        hint_level: int = 1
    ) -> str:
        """
        Get a tutoring response from the DSA tutor.
        
        Args:
            problem: The DSA problem statement
            student_message: The student's question/message
            history: Previous conversation history
            hint_level: Level of hints (1-3, where 1 is minimal hints, 2 is algorithmic, 3 is detailed pseudocode)
        
        Returns:
            Tutor's response
        """
        if history is None:
            history = []

        # Build system prompt with hint level context
        system_prompt = self._build_system_prompt(hint_level)

        messages = [{"role": "system", "content": system_prompt}]

        # Add history
        messages.extend(history)

        # Add current problem
        messages.append({
            "role": "user",
            "content": f"""
Problem:
{problem}

Student Message:
{student_message}
"""
        })

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            error_msg = str(e)
            # Provide helpful fallback guidance based on the error
            if "quota" in error_msg.lower():
                return self._get_mock_response(problem, student_message, hint_level)
            elif "model" in error_msg.lower() and "not exist" in error_msg.lower():
                return self._get_mock_response(problem, student_message, hint_level)
            else:
                raise

    def _build_system_prompt(self, hint_level: int) -> str:
        """Build system prompt based on hint level."""
        base_prompt = SYSTEM_PROMPT
        
        hint_instructions = {
            1: """LEVEL 1: CONCEPTUAL HINTS ONLY
- Ask clarifying questions about the problem
- Help student understand what the problem is asking
- Suggest they think about edge cases
- Example: "What are the constraints? What happens with empty input?"
- DO NOT mention algorithms or data structures yet""",
            
            2: """LEVEL 2: ALGORITHMIC DIRECTION
- Suggest the best data structures for this problem (Array, Hash Map, Stack, Queue, Tree, etc.)
- Explain WHY each data structure helps
- Describe the general approach/strategy without code
- Example: "Consider using a hash map to store seen elements. Why? Because..."
- Mention time/space complexity considerations""",
            
            3: """LEVEL 3: DETAILED ALGORITHM BREAKDOWN
- Provide PSEUDOCODE showing the exact algorithm steps
- Break down the algorithm into phases
- Explain key insights that make the algorithm work
- Use numbered steps with logic flow
- Example: "Step 1: Create hash map. Step 2: Iterate through array. Step 3: Check if..."
- Mention which edge cases each step handles"""
        }
        
        instruction = hint_instructions.get(hint_level, hint_instructions[1])
        return f"{base_prompt}\n\n{instruction}"

    def _get_mock_response(self, problem: str, student_message: str, hint_level: int) -> str:
        """Generate a mock response for demonstration/testing when API is unavailable."""
        if hint_level == 1:
            return """Great question! Let me help you understand this problem better.

First, let's break down what the problem is asking:
1. **What is the input?** Look at the structure - is it an array, linked list, tree?
2. **What is the output?** What should we return?
3. **What are the constraints?** Are there bounds on values, array size, or special conditions?

Before we think about algorithms, answer these questions:
- Can you explain the problem in your own words?
- What would a brute force approach look like?
- Can you identify any patterns?

Try to understand the problem deeply first - that's where good solutions come from! 💡"""
        elif hint_level == 2:
            return """Alright, let's think about the algorithm strategically.

**Key Insights:**
- Consider what data structures might help you avoid redundant comparisons
- Think about whether you need to transform the data or access it in a specific order
- Ask yourself: "Can I solve this in one pass, or do I need multiple passes?"

**Common Approaches for Array Problems:**
1. **Hash Map/Set** - Great for lookups, O(1) access
2. **Two Pointers** - Efficient for sorted data or two-part comparisons  
3. **Sliding Window** - Perfect for contiguous subarrays
4. **Sorting** - Sometimes preprocessing helps

**For your problem:** Think about whether you need to:
- Remember previously seen elements?
- Compare pairs of elements?
- Find indices or values?

Which approach feels most natural to you? 🤔"""
        else:  # hint_level == 3
            return """Let me break down the algorithmic approach step by step:

**Phase 1: Data Preparation**
- Decide if you need to preprocess or transform the data
- Consider: Do I need to sort? Create a lookup table?

**Phase 2: Main Logic Loop**
- Iterate through your data structure
- At each iteration, what decision are you making?
- How are you checking your conditions?

**Phase 3: Result Construction**
- As you find what you're looking for, how do you build/store it?
- What's your exit condition?

**Pseudocode Template:**
```
for each element in input:
    check if condition_is_met:
        store/return result
```

**Key Insight:** The efficiency comes from avoiding redundant work - that's why the right data structure matters!

Try writing the pseudocode with the above steps before coding. 📝"""