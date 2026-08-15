from pathlib import Path

import pandas as pd


# Point to the raw data without changing or saving over it.
data_path = Path("data/raw/behavior_trials.csv")

# List the columns that the behavioral dataset should contain.
required_columns = [
    "subject_id",
    "session",
    "trial",
    "stimulus",
    "reaction_time_s",
    "correct",
    "confidence",
]

print("Behavior data quality report")
print("File:", data_path)

# Stop with a clear message if the expected file cannot be found.
if not data_path.exists():
    print("WARNING: Data file is missing.")
else:
    # Reading the CSV does not modify the raw data file.
    trials = pd.read_csv(data_path)

    print("Rows:", len(trials))
    print("Columns:", len(trials.columns))

    # Check that every column needed for the analysis is present.
    missing_columns = []
    for column in required_columns:
        if column not in trials.columns:
            missing_columns.append(column)

    if len(missing_columns) == 0:
        print("OK: All required columns are present.")
    else:
        print("WARNING: Missing required columns:", missing_columns)

    # Continue with the remaining checks only when all required columns exist.
    if len(missing_columns) == 0:
        # Count empty cells in each column.
        total_missing_values = 0
        for column in required_columns:
            missing_count = trials[column].isna().sum()
            total_missing_values = total_missing_values + missing_count

            if missing_count > 0:
                print("WARNING:", column, "has", missing_count, "missing values.")

        if total_missing_values == 0:
            print("OK: No missing values were found.")

        # A subject, session, and trial combination should identify one row.
        duplicate_rows = trials.duplicated(
            subset=["subject_id", "session", "trial"]
        ).sum()

        if duplicate_rows == 0:
            print("OK: No duplicate trials were found.")
        else:
            print("WARNING: Found", duplicate_rows, "duplicate trials.")

        # Check columns that should contain only a small set of allowed values.
        allowed_sessions = [1, 2]
        allowed_stimuli = ["auditory", "visual", "multisensory"]
        allowed_correct_values = [0, 1]

        invalid_sessions = (~trials["session"].isin(allowed_sessions)).sum()
        invalid_stimuli = (~trials["stimulus"].isin(allowed_stimuli)).sum()
        invalid_correct = (~trials["correct"].isin(allowed_correct_values)).sum()

        if invalid_sessions == 0:
            print("OK: All session values are allowed.")
        else:
            print("WARNING: Found", invalid_sessions, "invalid session values.")

        if invalid_stimuli == 0:
            print("OK: All stimulus values are allowed.")
        else:
            print("WARNING: Found", invalid_stimuli, "invalid stimulus values.")

        if invalid_correct == 0:
            print("OK: All correct values are 0 or 1.")
        else:
            print("WARNING: Found", invalid_correct, "invalid correct values.")

        # Reaction times should be positive, and confidence should be from 0 to 1.
        invalid_reaction_times = (trials["reaction_time_s"] <= 0).sum()
        invalid_confidence = (
            (trials["confidence"] < 0) | (trials["confidence"] > 1)
        ).sum()

        if invalid_reaction_times == 0:
            print("OK: All reaction times are greater than zero.")
        else:
            print(
                "WARNING: Found",
                invalid_reaction_times,
                "reaction times at or below zero.",
            )

        if invalid_confidence == 0:
            print("OK: All confidence values are between 0 and 1.")
        else:
            print(
                "WARNING: Found",
                invalid_confidence,
                "confidence values outside 0 to 1.",
            )

        # Each subject should have trials 1 through 60 in each session.
        expected_trials = set(range(1, 61))
        incomplete_sessions = 0

        for subject_id in trials["subject_id"].unique():
            subject_rows = trials[trials["subject_id"] == subject_id]

            for session in allowed_sessions:
                session_rows = subject_rows[subject_rows["session"] == session]
                observed_trials = set(session_rows["trial"])

                if observed_trials != expected_trials:
                    incomplete_sessions = incomplete_sessions + 1
                    print(
                        "WARNING: Incomplete trials for",
                        subject_id,
                        "session",
                        session,
                    )

        if incomplete_sessions == 0:
            print("OK: Every subject and session has trials 1 through 60.")

    print("Report complete. Raw data were not changed.")
