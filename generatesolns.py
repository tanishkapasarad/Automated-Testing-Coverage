import os
import json
import time
import ollama  # Import the new ollama library
from datasets import load_dataset

# --- 1. CONFIGURATION ---
# NO API KEY NEEDED!
GENERATION_TEMPERATURE = 0.7  # Use a non-zero temp for variety

# --- 2. DEFINE PROMPT STRATEGIES ---
# (This section is 100% unchanged)

PROMPT_STRATEGIES = {
    "cot": {
        "system_prompt": (
            "You are an expert Python programmer. Your task is to solve the given problem. "
            "You must output *only* the final, corrected Python code. "
            "Do not include your thinking process, any 'here is the code' text, "
            "or any markdown '```python' formatting. Just the raw code."
        ),
        "user_prompt_template": (
            "Here is the problem:\n\n{problem_prompt}\n\n"
            "# Instructions:\n"
            "1.  **Think (Chain of Thought):** First, think step-by-step. What is the problem "
            "asking? What are the inputs, outputs, and constraints? What are the "
            "edge cases (e.g., empty lists, 0, 1)?\n"
            "2.  **Code:** Based on your plan, write the Python code to solve it.\n"
            "3.  **Finalize:** Output *only* the complete, final Python function."
        )
    },
    "self_debug": {
        "system_prompt": (
            "You are an expert Python programmer. Your task is to solve the given problem. "
            "You must output *only* the final, corrected Python code. "
            "Do not include your thinking process, any 'here is the code' text, "
            "or any markdown '```python' formatting. Just the raw code."
        ),
        "user_prompt_template": (
            "Here is the problem:\n\n{problem_prompt}\n\n"
            "# Instructions:\n"
            "1.  **Code (Draft):** First, write a draft of the Python code to solve the problem.\n"
            "2.  **Debug (Self-Debug):** Critically review your draft. Run through it with "
            "examples. Check for off-by-one errors, type mismatches, or logic flaws. "
            "Correct any bugs you find.\n"
            "3.  **Finalize:** Output *only* the complete, final, *corrected* Python function."
        )
    }
}

# --- 3. DEFINE EXPERIMENTAL CONFIGURATIONS ---
# We've changed the model names to the ones Ollama uses

# --- 3. DEFINE EXPERIMENTAL CONFIGURATIONS ---
# We've changed "mixtral" to the much faster "mistral"

CONFIGURATIONS = [
    {
        "file_key": "llama3_cot",
        "model_name": "llama3",
        "strategy": "cot"
    },
    {
        "file_key": "mistral_cot",
        "model_name": "mistral",  # <-- CHANGED FROM mixtral
        "strategy": "cot"
    },
    {
        "file_key": "llama3_self_debug",
        "model_name": "llama3",
        "strategy": "self_debug"
    },
    {
        "file_key": "mistral_self_debug",
        "model_name": "mistral",  # <-- CHANGED FROM mixtral
        "strategy": "self_debug"
    }
]

# --- 4. PROBLEM LOADER (Unchanged) ---

def get_problems():
    """
    Fetches 10 specific problems from the HumanEval dataset (0-9).
    """
    print("Loading datasets from Hugging Face...")
    problems = []
    
    # Load HumanEval problems 0-9 (which are indices 0-9)
    try:
        he_data = load_dataset("openai_humaneval", split="test")
        
        # Loop to get the first 10 problems
        for i in range(10): 
            task = he_data[i]
            problems.append({
                "task_id": f"HumanEval/{i}",
                "prompt": task["prompt"]
            })
            
    except Exception as e:
        print(f"!! ERROR: Failed to load HumanEval dataset. {e}")

    print(f"Successfully loaded {len(problems)} problems.")
    return problems

    

# --- 5. LLM GENERATION & PARSING (Modified for Ollama) ---

def get_llm_solution(problem_prompt, model_name, strategy_name):
    """
    Calls the local Ollama API with the specified model and prompt strategy.
    """
    
    # 1. Get the correct prompt templates
    strategy = PROMPT_STRATEGIES[strategy_name]
    system_prompt = strategy["system_prompt"]
    user_prompt = strategy["user_prompt_template"].format(problem_prompt=problem_prompt)

    try:
        # 2. This is the new Ollama call
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            options={
                'temperature': GENERATION_TEMPERATURE
            }
        )
        
        # 3. The response format is different
        content = response['message']['content']
        return parse_code_from_response(content)
        
    except Exception as e:
        print(f"  !! Ollama Error: {e}")
        # This can happen if the model isn't pulled or Ollama isn't running
        return "def failed_to_generate():\n    pass\n"

def parse_code_from_response(response_content):
    """
    (This function is unchanged)
    Extracts Python code from the LLM's response.
    """
    if "```python" in response_content:
        start = response_content.find("```python") + 9
        end = response_content.find("```", start)
        if end != -1:
            return response_content[start:end].strip()
            
    if "```" in response_content:
        start = response_content.find("```") + 3
        end = response_content.find("```", start)
        if end != -1:
            return response_content[start:end].strip()

    # Fallback: assume the whole response is code (as requested by system prompt)
    return response_content.strip()

# --- 6. MAIN EXECUTION (Unchanged, but removed sleep) ---

def main():
    problems = get_problems()
    
    # Loop over all 4 configurations
    for config in CONFIGURATIONS:
        model_name = config["model_name"]
        strategy_name = config["strategy"]
        output_file = f"{config['file_key']}_solutions.jsonl"
        
        print(f"\n--- Starting Experiment: {config['file_key']} ---")
        print(f"  Model: {model_name}, Strategy: {strategy_name}")
        
        with open(output_file, 'w') as f:
            total_problems = len(problems)
            for i, problem in enumerate(problems):
                print(f"  Problem {i+1}/{total_problems}: Generating solution for {problem['task_id']}...")
                
                # Get one solution (k=1) for this problem/model/strategy combo
                start_time = time.time()
                solution_code = get_llm_solution(problem['prompt'], model_name, strategy_name)
                end_time = time.time()
                print(f"    - Generated in {end_time - start_time:.2f} seconds.")
                
                record = {
                    "task_id": problem['task_id'],
                    "completion": solution_code
                }
                
                f.write(json.dumps(record) + "\n")
                
                # No need to sleep for a local API!
                    
        print(f"Successfully generated {output_file} (10 solutions)")

    print("\n--- All 40 Solutions Generated! ---")
    print("You now have 4 files:")
    for config in CONFIGURATIONS:
        print(f"  - {config['file_key']}_solutions.jsonl")
    print("\nYou can now run `evalplus.evaluate` on each file.")

if __name__ == "__main__":
    print("Checking for Ollama... (Make sure the Ollama app is running!)")
    main()