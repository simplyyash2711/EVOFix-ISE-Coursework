import os
import json
import re
from llm_interface import generate_patch
from evaluator import evaluate_patch
from prompt_engine import build_prompt
from patch_ranker import rank_patches

def extract_code_block(text):
    # LLMs tend to generate markdown, try to extra just the python code
    pattern = r"```(?:python)?(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text.strip()

def evofix(code, tests_code, iterations=5):
    error_history = []
    patches = []

    print("🚀 Starting EvoFix...")

    for i in range(iterations):
        print(f"\n--- Iteration {i+1} ---")
        prompt = build_prompt(code, error_history)
        raw_code = generate_patch(prompt)
        new_code = extract_code_block(raw_code)

        if not new_code:
            print("Failed to generate code from LLM.")
            break

        print("Evaluating generated patch...")
        result = evaluate_patch(new_code, tests_code)

        patches.append({
            "iteration": i + 1,
            "code": new_code,
            "success": result["success"],
            "error": result["error"],
            "prompt": prompt
        })

        if result["success"]:
            print(f"✅ Fast Success! Issue fixed at iteration {i+1}.")
            break
        else:
            print(f"❌ Failed. Error snippet: {result['error'][:100].strip()}...")
            error_history.append(result["error"])

    print("\nRanking patches...")
    best_patch = rank_patches(patches)
    
    # Save logs
    os.makedirs("../results", exist_ok=True)
    with open("../results/logs.json", "w") as f:
        json.dump(patches, f, indent=4)

    return best_patch

if __name__ == "__main__":
    if "OPENAI_API_KEY" not in os.environ:
        print("Error: Please set OPENAI_API_KEY environment variable.")
        exit(1)

    with open("../data/buggy_code.py") as f:
        buggy_code = f.read()
    with open("../data/tests.py") as f:
        tests_code = f.read()

    best_patch = evofix(buggy_code, tests_code, iterations=5)
    
    print("\n================== BEST PATCH FOUND ==================")
    print(best_patch["code"])
    print("======================================================")
    if best_patch["success"]:
        print("\n🎉 The bug was successfully fixed!")
    else:
        print("\n⚠️ EvoFix couldn't find a fully working patch in the given iterations.")
