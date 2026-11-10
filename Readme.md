# Lab 3: The Social Media Data Detective

Analyzes a Twitter dataset (`twitter_dataset.csv`) using pure Python (no external libraries, no `sort()`, `sorted()` or `max()`) and a Bash script.

## Files
- `data-detective.py` – the Python app
- `feed-analyzer.sh` – Bash version of the "most active users" analysis
- `twitter_dataset.csv` – dataset (from Kaggle)

## Run
```
python3 data-detective.py
chmod +x feed-analyzer.sh
./feed-analyzer.sh twitter_dataset.csv
```

## How it works
1. **Data Auditor** – removes tweets with no Text; replaces blank Likes/Retweets with 0 and converts them to integers. Prints how many rows were fixed/removed.
2. **Viral Post** – a single loop keeps track of the tweet with the highest Likes.
3. **Custom Sort** – Selection Sort (descending by Likes) on a copy of the list; top 10 shown by slicing.
4. **Content Filter** – asks for a keyword, does a case-insensitive search, builds a new list, prints its `len()` and the matches.
5. **Shell script** – `cut | sort | uniq -c | sort -nr | head -5` on the Username column, with argument and file checks.

## Notes
Empty or non-numeric Likes/Retweets are treated as 0. Empty search words are rejected with an example.
