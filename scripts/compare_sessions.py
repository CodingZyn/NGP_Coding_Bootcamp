from pathlib import Path
import pandas as pd

data_path = Path("data/processed/correct_trials.csv")

correct_trials = pd.read_csv(data_path)
subject_ids = correct_trials["subject_id"].unique()

faster_count = 0

comparison_rows = []

for subject_id in subject_ids:
    is_subject = correct_trials["subject_id"] == subject_id
    subject_trials = correct_trials[is_subject]

    is_session_1 = subject_trials["session"] == 1
    session_1_trials = subject_trials[is_session_1]

    is_session_2 = subject_trials["session"] == 2
    session_2_trials = subject_trials[is_session_2]

    session_1_mean = session_1_trials["reaction_time_s"].mean()
    session_2_mean = session_2_trials["reaction_time_s"].mean()

    print("Subject ID:", subject_id)
    print("Session 1 mean reaction time:", round(session_1_mean, 3))
    print("Session 2 mean reaction time:", round(session_2_mean, 3))

    if session_2_mean < session_1_mean:
        faster_count = faster_count + 1
        print("Session 2 was faster.")
    else:
        print("Session 1 was faster.")

    comparison_rows.append(
        {
            "subject_id": subject_id,
            "session_1_mean_rt": round(session_1_mean, 3),
            "session_2_mean_rt": round(session_2_mean, 3),
            "faster_in_session_2": session_2_mean < session_1_mean
        }
    )


print("Total subjects:", len(subject_ids))
print("Number of subjects with faster session 2:", faster_count)
print("Was every subject faster in session 2?", faster_count == len(subject_ids))

comparison_results = pd.DataFrame(comparison_rows)

output_path = Path("results/session_comparison.csv")
comparison_results.to_csv(output_path, index=False)

print("Saved results to:", output_path)

