# Python Debugging and AI Code Improvement — Analysis

## Part 1: Fix Buggy Code With AI Help

**File:** `buggy_program.py`

**Objective:** Identify and correct four bugs in a Python program that calculates statistics from a list of scores.

### Bug 1 — Missing Colon

**Error type:** SyntaxError

**Problem:** The `if num > average` statement was missing a colon at the end.

**Correction:**

```python
if num > average:
```

**Explanation:** Python requires a colon after an `if` statement to introduce its indented code block.

### Bug 2 — Incorrect Data Type

**Error type:** TypeError

**Problem:** The scores list contained `"70"` as a string instead of an integer. Calling `sum()` on a mixture of strings and integers raises a TypeError.

**Correction:** Changed `"70"` to `70`.

**Explanation:** The program performs numerical calculations, so every score must be a number.

### Bug 3 — Incorrect Dictionary Key Syntax

**Error type:** SyntaxError

**Problem:** The f-string referencing `result['average']` had incorrect quotation marks.

**Correction:**

```python
print(f"Average: {result['average']:.2f}")
```

**Explanation:** Correct quotation marks allow Python to access the dictionary value and format the average to two decimal places.

### Bug 4 — Unterminated F-String

**Error type:** SyntaxError

**Problem:** The final print statement was missing a closing quotation mark.

**Correction:**

```python
print(f"Above average: {result['above_count']} scores")
```

**Explanation:** The completed f-string displays the number of scores above the average.

### AI Assistance

I attempted to identify and fix the bugs myself before using AI assistance. For the final bug, I asked AI to guide me toward the problematic area without directly providing the solution.

The exercise helped reinforce Python syntax, data types, dictionary access, and debugging techniques.

### Additional Reliability Improvement

I added validation for an empty list:

```python
if not numbers:
    raise ValueError("The numbers list cannot be empty.")
```

This prevents division by zero and provides a clearer error message.

## Part 2: Improve Working Code With AI

I reviewed a previous Python exercise and asked AI for suggestions related to Pythonic style, edge cases, and security or reliability.

### Suggestion 1 — Improve Readability

AI suggested simplifying unnecessary syntax and making calculations more concise.

**Decision:** Implemented selected improvements.

**Reason:** Shorter, clearer expressions made the code easier to understand without changing its behavior.

### Suggestion 2 — Consider Edge Cases

AI identified situations where the program could receive unexpected input.

**Decision:** Implemented selected validation improvements.

**Reason:** Considering edge cases helps prevent unexpected crashes and incorrect results.

### Suggestion 3 — Review Security and Reliability

AI noted that the exercise did not have major security risks associated with file access, databases, network requests, or executing user-provided code. However, invalid inputs could still cause crashes or incorrect results.

**Decision:** Focused on reliability improvements.

**Reason:** Even small Python programs should validate inputs and handle foreseeable errors.

## Conclusion

This assignment demonstrated how AI can support debugging and code review while leaving the final implementation decisions to the developer.

I corrected the four original bugs, verified the program's output, and added empty-input validation. I also evaluated AI recommendations for readability, edge cases, and reliability rather than automatically accepting every suggestion.
