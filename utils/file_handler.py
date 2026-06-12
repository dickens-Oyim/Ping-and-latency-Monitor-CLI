import json
import os

# Path to the JSON file where results are stored
DATA_FILE = "data/results.json"

def load_results():
    # Check if the results file exists
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                # Read the file and strip whitespace
                content = f.read().strip()
                # If the file is empty, return an empty dictionary
                if not content:
                    return {}
                # Parse JSON content into a Python dictionary
                return json.loads(content)
            except json.JSONDecodeError:
                # If the file is corrupted or invalid JSON, return empty dictionary
                return {}
    # If the file doesn't exist, return empty dictionary
    return {}

def save_results(results):
    # Save the results dictionary back into the JSON file
    with open(DATA_FILE, "w") as f:
        # Dump JSON with indentation for readability
        json.dump(results, f, indent=4)
