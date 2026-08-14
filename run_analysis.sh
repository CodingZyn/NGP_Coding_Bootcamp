set -e

python scripts/create_processed_data.py
python scripts/plot_behavior.py

echo "Analysis completed successfully."