#!/usr/bin/python3
"""
Module 0-count: recursively queries the Reddit API and counts how many
times given keywords appear in the titles of a subreddit's hot articles.
"""
import requests


def count_words(subreddit, word_list, after=None, counts=None):
    """
    Print a sorted count of keywords found in the hot articles' titles.

    Each call fetches one page of hot articles, adds the keyword
    occurrences of its titles to the running counts, then calls itself
    with the next page until there is none left. The results are printed
    once the last page has been processed.

    Args:
        subreddit (str): name of the subreddit to query.
        word_list (list): keywords to count (case-insensitive). A keyword
                          listed several times has its count multiplied.
        after (str): pagination cursor of the next page (internal use).
        counts (dict): occurrences counted so far (internal use).
    """
    if counts is None:
        counts = {}
        for word in word_list:
            counts[word.lower()] = 0

    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "linux:count_it:v1.0.0"}
    params = {"limit": 100}
    if after:
        params["after"] = after

    try:
        response = requests.get(url, headers=headers, params=params,
                                allow_redirects=False, timeout=10)
        if response.status_code != 200:
            return
        data = response.json().get("data", {})
    except (requests.RequestException, ValueError, AttributeError):
        return

    for post in data.get("children", []):
        title = post.get("data", {}).get("title", "")
        for token in title.lower().split():
            if token in counts:
                counts[token] += 1

    if data.get("after"):
        return count_words(subreddit, word_list, data["after"], counts)

    totals = {}
    for word in word_list:
        key = word.lower()
        totals[key] = totals.get(key, 0) + counts[key]

    for word, total in sorted(totals.items(), key=lambda x: (-x[1], x[0])):
        if total > 0:
            print("{}: {}".format(word, total))
