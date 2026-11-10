import csv
import sys
import os


def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries exactly as it is (messy).
    """
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    raw_tweets = []
    with open(filename, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_tweets.append(row)

    return raw_tweets


def to_int(value):
    """
    Helper: convert a CSV value to an int.
    Empty / missing / non-numeric values become 0.
    Returns (number, was_fixed) so the caller can count repairs.
    """
    if value is None:
        return 0, True
    value = str(value).strip()
    if value == "":
        return 0, True
    try:
        return int(float(value)), False   # handles "12" and "12.0"
    except ValueError:
        return 0, True


def clean_data(tweets):
    """
    QUEST 1: Handle missing fields.
    - Missing Text            -> remove the tweet
    - Missing Likes/Retweets  -> replace with 0
    Prints how many bad rows were fixed or removed and returns the clean list.
    """
    cleaned = []
    removed = 0
    fixed = 0

    for tweet in tweets:
        text = tweet.get("Text")
        if text is None or text.strip() == "":
            removed += 1
            continue

        likes, likes_fixed = to_int(tweet.get("Likes"))
        retweets, retweets_fixed = to_int(tweet.get("Retweets"))

        tweet["Likes"] = likes
        tweet["Retweets"] = retweets
        if likes_fixed or retweets_fixed:
            fixed += 1

        cleaned.append(tweet)

    print("--- Quest 1: Data Auditor ---")
    print(f"Rows removed (missing Text): {removed}")
    print(f"Rows fixed (missing Likes/Retweets set to 0): {fixed}")
    print(f"Total bad rows handled: {removed + fixed}")
    print(f"Clean tweets remaining: {len(cleaned)}\n")
    return cleaned


def find_viral_tweet(tweets):
    """
    QUEST 2: Loop through the list to find the tweet with the highest 'Likes'.
    Do not use the max() function.
    """
    print("--- Quest 2: The Viral Post ---")
    if len(tweets) == 0:
        print("No tweets available to analyze.\n")
        return None

    viral = tweets[0]
    for tweet in tweets:
        if tweet["Likes"] > viral["Likes"]:
            viral = tweet

    print(f"Username: {viral.get('Username')}")
    print(f"Likes:    {viral['Likes']}")
    print(f"Text:     {viral['Text']}\n")
    return viral


def custom_sort_by_likes(tweets):
    """
    QUEST 3: Selection Sort by 'Likes' in descending order.
    Works on a copy so the original list is untouched. NO .sort() allowed!
    """
    items = []
    for tweet in tweets:          # manual copy (no external help)
        items.append(tweet)

    n = len(items)
    for i in range(n):
        biggest = i
        for j in range(i + 1, n):
            if items[j]["Likes"] > items[biggest]["Likes"]:
                biggest = j
        if biggest != i:
            items[i], items[biggest] = items[biggest], items[i]
    return items


def show_top_ten(tweets):
    print("--- Quest 3: Top 10 Most Liked Tweets ---")
    if len(tweets) == 0:
        print("No tweets to sort.\n")
        return
    sorted_tweets = custom_sort_by_likes(tweets)
    top_ten = sorted_tweets[:10]
    rank = 1
    for tweet in top_ten:
        print(f"{rank}. @{tweet.get('Username')} | Likes: {tweet['Likes']}")
        print(f"   {tweet['Text']}")
        rank += 1
    print()


def search_tweets(tweets, keyword):
    """
    QUEST 4: Search for a keyword and extract matching tweets into a new list.
    Case-insensitive.
    """
    matches = []
    needle = keyword.strip().lower()
    for tweet in tweets:
        if needle in tweet["Text"].lower():
            matches.append(tweet)
    return matches


def run_search(tweets):
    print("--- Quest 4: The Content Filter ---")
    keyword = input("Enter a search word (e.g. Python): ").strip()
    while keyword == "":
        print("Error: the search word cannot be empty. Example: Python")
        keyword = input("Enter a search word (e.g. Python): ").strip()

    results = search_tweets(tweets, keyword)
    print(f"\n{len(results)} tweet(s) matched '{keyword}'.\n")
    for tweet in results:
        print(f"@{tweet.get('Username')} (Likes: {tweet['Likes']}): {tweet['Text']}")
    print()


if __name__ == "__main__":
    # Load the messy data
    dataset = load_raw_data("twitter_dataset.csv")
    print(f"Loaded {len(dataset)} raw tweets.\n")

    clean_dataset = clean_data(dataset)
    find_viral_tweet(clean_dataset)
    show_top_ten(clean_dataset)
    run_search(clean_dataset)
