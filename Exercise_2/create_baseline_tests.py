import os
from datasets import load_dataset

# This file will hold all our baseline tests
TEST_FILE_PATH = "tests/test_baseline.py"

# Import all the solution functions we just created
IMPORTS = [f"from solutions.he_{i} import *" for i in range(10)]

# We need the `entry_point` (function name) for each problem
ENTRY_POINTS = {}

print("Loading HumanEval dataset...")
he_data = load_dataset("openai_humaneval", split="test")

with open(TEST_FILE_PATH, "w") as f:
    f.write("# This file is auto-generated\n")
    f.write("import pytest\n")
    f.write("\n".join(IMPORTS) + "\n\n")

    print("Writing tests to tests/test_baseline.py...")

    # Get problems 0-9
    for i in range(10):
        task = he_data[i]
        task_id = task["task_id"]
        entry_point = task["entry_point"]

        # The official test is a single Python function.
        # We just need to rename it to start with `test_`
        test_function_name = f"test_{entry_point}_{i}"

        # Get the official test code
        test_code = task["test"]

        # Rename the test function
        test_code = test_code.replace(f"def {entry_point}", f"def {test_function_name}", 1)

        # Write the test function to our file
        f.write(test_code + "\n\n")

print(f"Done! Baseline test file created at {TEST_FILE_PATH}")