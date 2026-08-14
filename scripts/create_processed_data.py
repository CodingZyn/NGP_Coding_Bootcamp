from pathlib import Path
import pandas as pd

raw_path = Path("data/raw/behavior_trials.csv")
processed_path = Path("data/processed/correct_trials.csv")

trials = pd.read_csv(raw_path)
is_correct = trials["correct"] == 1
correct_trials = trials[is_correct]

correct_trials.to_csv(processed_path, index=False)

print("Raw trials:", len(trials))
print("Correct trials:", len(correct_trials))
print("Saved processed data to:", processed_path)