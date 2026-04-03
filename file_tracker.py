import json
import os

FILE_PATH = "processed_files.json"

def load_processed_files():
    if not os.path.exists(FILE_PATH):
        return []
    
    try:
        with open(FILE_PATH, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)

    except json.JSONDecodeError:
        return []

def save_processed_file(file_name):
    files = load_processed_files()
    
    if file_name not in files:
        files.append(file_name)
        
        with open(FILE_PATH, "w") as f:
            json.dump(files, f)