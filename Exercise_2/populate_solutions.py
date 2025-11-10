import json
import os

# --- Configuration ---
# 1. CHOOSE YOUR SOLUTION SET
SOLUTIONS_FILE = "llama3_self_debug_solutions.jsonl" 

# 2. DEFINE THE OUTPUT DIRECTORY
OUTPUT_DIR = "solutions"
# --- End Configuration ---

def main():
    # 1. Create the 'solutions/' directory if it doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 2. Create an empty __init__.py file to make it a Python package
    with open(os.path.join(OUTPUT_DIR, "__init__.py"), "w") as f:
        pass # Just create the file

    print(f"Reading solutions from {SOLUTIONS_FILE}...")
    
    # 3. Read the JSONL file line by line
    try:
        with open(SOLUTIONS_FILE, 'r') as f_in:
            for line in f_in:
                try:
                    # Load the JSON data from one line
                    solution_data = json.loads(line)
                    
                    task_id = solution_data.get("task_id")
                    completion_code = solution_data.get("completion")

                    if not task_id or completion_code is None:
                        print(f"Skipping malformed line: {line}")
                        continue
                    
                    # Get the problem number (e.g., "HumanEval/0" -> "0")
                    problem_number = task_id.split('/')[-1]
                    
                    # Define the new .py filename (e.g., "he_0.py")
                    output_filename = f"he_{problem_number}.py"
                    output_path = os.path.join(OUTPUT_DIR, output_filename)
                    
                    # 4. Write the code to the file
                    with open(output_path, "w") as f_out:
                        f_out.write(completion_code)
                        
                except json.JSONDecodeError:
                    print(f"Skipping invalid JSON line: {line}")
    
    except FileNotFoundError:
        print(f"ERROR: Cannot find {SOLUTIONS_FILE}. Make sure it's in the same directory.")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return

    print(f"Successfully populated {OUTPUT_DIR}/ with 10 solution files.")

if __name__ == "__main__":
    main()