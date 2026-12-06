# word-frequency-counter

## The problem
You want to know which words appear most in a document — for example to find the topic of a text or to spot overused words.

## What it does
Counts every word in a text file and prints the most frequent ones. You can choose how many to show, ignore short words, and ignore common English stopwords.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 word-frequency-counter.py <file> [-n N] [--min-length N] [--stopwords]
```

## Examples
```bash
python3 word-frequency-counter.py essay.txt
python3 word-frequency-counter.py essay.txt -n 20 --stopwords
```

## Example output
```
52 words, 40 unique

      4  python
      3  code
      2  data
```

## License
MIT
