# NGP Coding Bootcamp

## Purpose

This project is me trying my best.

## Project Structure

- 'data/raw/': original course data
- 'data/processed/': data processed thru script
- ...
- ...

## Setup

From the project root, create a Python environment:

```bash
python3 -m venv .venv
```

Then install required packages:

```bash
paython -m pip install - requirements.txt
```

## Run the analysis

From the project root:

```bash
python scripts/create_processed_data.py
python scripts/plot_behavior.py
```

## Expected outputs

- 'data/processed/correct_trials.csv'
- 'figures/reaction_time_histogram.png'

## Data Notes
This data is synthetic and contains no real participant data