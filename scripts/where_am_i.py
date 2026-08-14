from pathlib import Path

print("The current working directory is:")
print(Path.cwd().resolve())

print("The current file is located at:")
print(Path(__file__))

