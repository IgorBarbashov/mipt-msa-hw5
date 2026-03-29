import cProfile
import pstats
import tracemalloc
from collections import Counter

import requests


def get_text(url):
    response = requests.get(url)
    return response.text


def get_text_frequencies_counts(text):
    return Counter(text.split())


def main():
    url = "https://eng.mipt.ru/why-mipt/"
    words_file = "words.txt"

    text = get_text(url)
    text_frequencies_counts = get_text_frequencies_counts(text)
    words_frequencies_counts = {}

    with open(words_file, "r") as file:
        for line in file:
            word = line.strip()
            if word and word not in words_frequencies_counts:
                words_frequencies_counts[word] = (
                    text_frequencies_counts[word]
                    if word in text_frequencies_counts
                    else 0
                )

    print(words_frequencies_counts)


if __name__ == "__main__":
    tracemalloc.start()

    profiler = cProfile.Profile()
    profiler.enable()

    main()

    profiler.disable()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"\nCurrent memory usage: {current / 1024:.1f} KiB")
    print(f"Peak memory usage:    {peak / 1024:.1f} KiB\n")

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative").print_stats(20)
