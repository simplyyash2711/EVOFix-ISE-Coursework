# EvoFix: A Self-Evolving Feedback-Driven Automated Bug Repair System using Adaptive LLM Prompting

Instead of standard code repair approaches that generate candidate patches and stop there, EvoFix implements an interactive feedback loop. 
Generated patches are executed against test suites; on failure, EvoFix analyzes runtime errors, dynamically adapts the language model's prompt with specific guidance, and tries again.

## Architecture Diagram

```mermaid
graph TD
    A[Buggy Code] --> B[LLM Generates Patch]
    B --> C[Execute Code + Tests]
    C -->|Pass| D[Rank Patches & Return Best]
    C -->|Fail| E[Extract Errors]
    E --> F[Adapt Prompt Strategy]
    F --> B
```

## How to Run

1. **Install requirements**:
    ```bash
    pip install -r requirements.txt
    ```

2. **Set your OpenAI key**:
    ```bash
    # On Windows (cmd):
    set OPENAI_API_KEY=your_key_here
    
    # On Windows (Powershell):
    $env:OPENAI_API_KEY="your_key_here"
    ```

3. **Run the Baseline (single-shot)**:
    ```bash
    cd src
    python baseline.py
    ```

4. **Run EvoFix**:
    ```bash
    cd src
    python main.py
    ```

5. **Examine Results**:
    Execution logs are stored as JSON in the `results/` directory.

## Sample Results

EvoFix successfully demonstrates iterative repair logic. When the single-shot prompt misses an edge-case, the adaptive prompt feeds the `AssertionError` directly back to the LLM, prompting a revised algorithmic approach that fixes all test cases successfully within 2-3 iterations.

## Patent-Ready Claim

**A method for automated software repair comprising:**
1. Generating candidate fixes using a language model.
2. Executing said fixes against unit tests.
3. Extracting runtime execution feedback.
4. Dynamically modifying prompts with diagnostic context.
5. Iteratively improving fixes for unresolved anomalies prioritized through a scoring system.
