def build_prompt(code, error_history):
    base_prompt = f"""
Fix the following Python code. Return ONLY valid Python code, without markdown formatting or introductory text. Do not wrap the code in ```python tags.

```python
{code}
```
"""

    if not error_history:
        return base_prompt

    last_error = error_history[-1]

    base_prompt += f"\n\nObservation: The previous attempt failed with this error:\n{last_error}\n"

    if "SyntaxError" in last_error:
        base_prompt += "\nEnsure syntax is correct."
    if "AssertionError" in last_error:
        base_prompt += "\nFix logical errors and ensure the code produces the expected behavior for all test cases."
    if "TypeError" in last_error:
        base_prompt += "\nCheck variable types carefully."
    if "NameError" in last_error:
        base_prompt += "\nEnsure all variables and functions are defined before use."

    base_prompt += "\nPlease provide an improved fix."
    return base_prompt
