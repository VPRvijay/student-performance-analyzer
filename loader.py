"""File loading with try/except/else/finally demonstration."""
from analysis import load_data

def safe_load(data_dir="."):
    try:
        students, departments = load_data(data_dir)
    except (FileNotFoundError, ValueError) as error:
        print(f"Could not load project data: {error}")
        return None, None
    else:
        print(f"Loaded {len(students)} student rows and {len(departments)} departments.")
        return students, departments
    finally:
        print("CSV loading attempt finished.")
