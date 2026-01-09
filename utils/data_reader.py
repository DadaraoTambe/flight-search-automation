import json
import yaml
import pandas as pd
import os

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read_json(relative_path):
    full_path = os.path.join(PROJECT_ROOT, relative_path)
    with open(full_path, "r", encoding="utf-8") as f:
        return json.load(f)

def read_csv(relative_path):
    full_path = os.path.join(PROJECT_ROOT, relative_path)
    return pd.read_csv(full_path).to_dict(orient="records")

def read_yaml(relative_path):
    full_path = os.path.join(PROJECT_ROOT, relative_path)
    with open(full_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
