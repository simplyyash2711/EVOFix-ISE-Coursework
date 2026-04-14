import subprocess
import tempfile
import os

def evaluate_patch(code, tests_code):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
            # Combine the proposed patch with the tests
            full_code = f"{code}\n\n{tests_code}"
            f.write(full_code.encode())
            filename = f.name

        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=5
        )

        success = result.returncode == 0

        # Clean up the temp file
        os.remove(filename)

        return {
            "success": success,
            "error": result.stderr,
            "output": result.stdout
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "output": ""
        }
