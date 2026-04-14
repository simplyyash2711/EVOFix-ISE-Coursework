import os
from llm_interface import generate_patch
from evaluator import evaluate_patch
import re
import json

def extract_code_block(text):
    pattern = r"```(?:python)?(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text.strip()

def run_baseline(code, tests_code):
    print("🚀 Starting Baseline (Single-Shot)...")
    prompt = f"Fix the following Python code. Return ONLY valid Python code, without markdown formatting.\n\n```python\n{code}\n```"
    
    raw_code = generate_patch(prompt)
    new_code = extract_code_block(raw_code)
    
    result = evaluate_patch(new_code, tests_code)
    
    log = {
        "method": "Baseline",
        "code": new_code,
        "success": result["success"],
        "error": result["error"]
    }
    
    os.makedirs("../results", exist_ok=True)
    with open("../results/baseline_log.json", "w") as f:
        json.dump(log, f, indent=4)
        
    return log

if __name__ == "__main__":
    if "OPENAI_API_KEY" not in os.environ:
        print("Error: Please set OPENAI_API_KEY environment variable.")
        exit(1)

    with open("../data/buggy_code.py") as f:
        buggy_code = f.read()
    with open("../data/tests.py") as f:
        tests_code = f.read()
        
    log = run_baseline(buggy_code, tests_code)
    
    print("\n=== Baseline Result ===")
    if log["success"]:
        print("✅ Baseline succeeded.")
    else:
        print("❌ Baseline failed.")
        print("Error:", log["error"])
