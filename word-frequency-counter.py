#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""word-frequency-counter: count the most frequent words in a text file.

Problem: you want to know which words appear most in a document — for
example to find the topic of a text or to spot overused words.
"""

import argparse
import re
import sys
from collections import Counter

WORD_RE = re.compile(r"[a-zA-Z']+")


def main():
    parser = argparse.ArgumentParser(
        description="Count the most frequent words in a text file.")
    parser.add_argument("file", help="text file to analyze")
    parser.add_argument("-n", "--top", type=int, default=10,
                        help="how many top words to show (default: 10)")
    parser.add_argument("--min-length", type=int, default=1,
                        help="ignore words shorter than this (default: 1)")
    parser.add_argument("--stopwords", action="store_true",
                        help="ignore common English stopwords")
    args = parser.parse_args()

    stopwords = set()
    if args.stopwords:
        stopwords = {"the", "a", "an", "and", "or", "of", "to", "in", "on",
                     "is", "it", "that", "this", "with", "for", "as", "at",
                     "by", "from", "are", "was", "be", "have", "has", "i",
                     "you", "he", "she", "we", "they", "not", "but", "if"}

    try:
        with open(args.file, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    words = [w.lower() for w in WORD_RE.findall(text)]
    words = [w for w in words
             if len(w) >= args.min_length and w not in stopwords]
    counts = Counter(words)

    print(f"{len(words)} words, {len(counts)} unique")
    print()
    for word, count in counts.most_common(args.top):
        print(f"  {count:>6}  {word}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
