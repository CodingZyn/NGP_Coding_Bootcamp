from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

data_path = Path("data/raw/neuron_spike_counts.csv")
spikes = pd.read_csv(data_path)

print(spikes.head())
print(spikes.columns)
print(spikes.shape)

# I'll be asking: Within A1 is mean spike count higher during auditory trials 
# than during visual trials

analysis_rows = spikes[spikes["region"] == "A1"]
group_column = "stimulus"
group_a = "auditory"
group_v = "visual"

group_a_rows = analysis_rows[analysis_rows[group_column] == group_a]
group_v_rows = analysis_rows[analysis_rows[group_column] == group_v]

group_a_mean = group_a_rows["spike_count"].mean()
group_v_mean = group_v_rows["spike_count"].mean()

print(group_a)
print("Auditory mean spikes:", group_a_mean)
print(group_v)
print("Visual mean spikes:", group_v_mean)

print("Auditory rows:", len(group_a_rows))
print("Visual rows:", len(group_v_rows))
print("Minimum spike count:", analysis_rows["spike_count"].min())
print("Maximum spike count:", analysis_rows["spike_count"].max())

if len(group_a_rows) == 0 or len(group_v_rows) == 0:
    print("Warning: at least one group is empty. Check the group names.")
else: 
    print("All good! both groups contain rows")


summary = pd.DataFrame(
    [
        [group_a, group_a_mean],
        [group_v, group_v_mean],
    ],
    columns=[group_column, "mean_spike_count"],
)

print(summary)

summary_path = Path("results/capstone_summary.csv")
summary.to_csv(summary_path, index=False)

print("Saved summary to:", summary_path)


if group_a_mean > group_v_mean:
    print("Auditory trials had the higher mean spike count.")
elif group_v_mean > group_a_mean:
    print("Visual trials had the higher mean spike count.")
else:
    print("Auditory and visual spikes were equal.")


plt.bar(summary[group_column], summary["mean_spike_count"])
plt.xlabel(group_column)
plt.ylabel("Mean spike count")
plt.title("Capstone spike-count comparison")
plt.tight_layout()

figure_path = Path("figures/capstone_plot.png")
plt.savefig(figure_path)
plt.show()

print("Saved figure:")
print(figure_path)

