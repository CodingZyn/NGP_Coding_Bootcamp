from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

data_path = Path("data/raw/neuron_spike_counts.csv")
spikes = pd.read_csv(data_path)

regions = ["V1", "A1", "PFC"]
stimuli = ["visual", "auditory", "multisensory"]

region_stimulus_rows = []

for region_name in regions:
    region_rows = spikes[spikes["region"] == region_name]

    for stimulus_name in stimuli:
        stimulus_rows = region_rows[region_rows["stimulus"] == stimulus_name]
        mean_spike_count = stimulus_rows["spike_count"].mean()

        region_stimulus_rows.append(
            [region_name, stimulus_name, mean_spike_count]
        )

region_stimulus_summary = pd.DataFrame(
    region_stimulus_rows,
    columns = ["region", "stimulus", "mean_spike_count"]
)

print(region_stimulus_summary)
print("Number of combinations:", len(region_stimulus_summary))

region_stimulus_path = Path("results/region_stimulus.csv")
region_stimulus_summary.to_csv(region_stimulus_path, index=False)

print("Svaved region-stimulus summary to:", region_stimulus_path)

plot_labels = (
    region_stimulus_summary["region"]
    + " - "
    + region_stimulus_summary["stimulus"]
)

plt.bar(plot_labels, region_stimulus_summary["mean_spike_count"])
plt.xlabel("Region and stimulus")
plt.ylabel("Mean spike count")
plt.title("Mean spike count by region and stimulus")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

figure_path = Path("figures/region_stimulus_plot.png")
plt.savefig(figure_path)
plt.close()

print("Saved region-stimulus figure:")
print(figure_path)