#!/bin/bash
# feed-analyzer.sh - Top 5 most active users in a Twitter CSV dataset
# Usage: ./feed-analyzer.sh twitter_dataset.csv

if [ $# -ne 1 ]; then
    echo "Error: expected 1 argument."
    echo "Usage: ./feed-analyzer.sh twitter_dataset.csv"
    exit 1
fi

FILE="$1"

if [ ! -f "$FILE" ]; then
    echo "Error: file '$FILE' not found."
    exit 1
fi

# Find which column is "Username" from the header (falls back to column 2)
COL=$(head -n 1 "$FILE" | tr -d '\r' | tr ',' '\n' | grep -n -x 'Username' | cut -d: -f1)
COL=${COL:-2}

echo "Top 5 Most Active Users:"
# skip header -> extract Username -> drop blanks -> sort -> count -> sort by count -> top 5
tail -n +2 "$FILE" | grep -E "^[0-9]+," | cut -d',' -f"$COL" | tr -d '\r' | grep -v '^$' \
    | sort | uniq -c | sort -nr | head -n 5
