from pathlib import Path


important_paths = [
    "data/raw",
    "data/processed",
    "scripts",
    "results",
    "figures",
    "README.md",
    "requirements.txt",
]

for path_name in important_paths:
    path = Path(path_name)

    if path.exists():
        print("FOUND", path_name)
    else:
        print("MISSING", path_name)
