from pathlib import Path

import pandas as pd

data_path = Path("data/raw/behavior_trials.csv")
trials = pd.read_csv(data_path)

print("First five rows:")
print(trials.head())

print("Column names:", trials.columns)
print("Table shape:", trials.shape)



reaction_times = trials["reaction_time_s"]

print("First five reaction times:")
print(reaction_times.head())

print("Container type:", type(reaction_times))
print("Value data type:", reaction_times.dtype)


selected_columns = trials[["subject_id", "reaction_time_s"]]
print("Selected columns:", selected_columns.head())


print("Mean reaction time:", round(reaction_times.mean(), 3))
print("Proportion correct:", round(trials["correct"].mean(), 3))


mean_rt = reaction_times.mean()
print("Mean reaction time:", round(mean_rt, 3))

print("Minimum reaction time:", reaction_times.min())
print("Maximum reaction time:", reaction_times.max())

stimuli = trials["stimulus"]
print("First five stimuli:")
print(stimuli.head())


is_visual = trials["stimulus"] == "visual"
print("First five visual trials:")
print(is_visual.head())

visual_trials = trials[is_visual]
print("First five visual trials:")
print(visual_trials.head())

visual_mean = visual_trials["reaction_time_s"].mean()
print("Mean visual reaction time:", round(visual_mean, 3))

is_auditory = trials["stimulus"] == "auditory"
auditory_trials = trials[is_auditory]
print("First five auditory trials")
print(auditory_trials.head())
print("Number of auditory trials:", len(auditory_trials))

mean_auditory_rt = auditory_trials["reaction_time_s"].mean()
print("Mean auditory reaction time:", round(mean_auditory_rt, 3))



stimulus_types = ["visual", "auditory", "multisensory"]

for stimulus_type in stimulus_types:
    is_selected_stimulus = trials["stimulus"] == stimulus_type
    selected_trials = trials[is_selected_stimulus]

    print("Stimulus type:", stimulus_type)
    print("Number of trials:", len(selected_trials))
    print("Mean reaction time:", selected_trials["reaction_time_s"].mean())



index = 0
fast_count = 0
medium_count = 0
slow_count = 0

while index < len(reaction_times):
    reaction_time = reaction_times[index]

    if reaction_time <= 0.55:
        fast_count = fast_count + 1
    elif reaction_time <= 0.70:
        medium_count = medium_count + 1
    else:
        slow_count = slow_count + 1

    index = index + 1

print("Fast trials:", fast_count)
print("Medium trials:", medium_count)
print("Slow trials:", slow_count)
print("Total classified:", fast_count + medium_count + slow_count)
print("Rows in dataset:", len(reaction_times))


