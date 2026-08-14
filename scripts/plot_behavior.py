from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

data_path = Path("data/raw/behavior_trials.csv")
trials = pd.read_csv(data_path)

plt.hist(trials["reaction_time_s"], bins=20)
plt.xlabel("Reaction Time (s)")
plt.ylabel("Number of Trials")
plt.title("Reaction Time Distribution")
plt.tight_layout()

figure_path = Path("figures/reaction_time_histogram.png")
plt.savefig(figure_path)
plt.show()

print("Saved figure:", figure_path)