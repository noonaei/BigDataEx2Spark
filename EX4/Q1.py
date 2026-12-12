import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: spark-word-count.py <s3_bucket_or_path>", file=sys.stderr)
        sys.exit(1)

    conf = SparkConf().setAppName("python-longest-word")
    sc = SparkContext(conf=conf)
    sc.setLogLevel("WARN")

    text_file = sc.textFile("s3a://" + sys.argv[1])
    words = (
        text_file.flatMap(lambda line: line.split())
        .map(lambda word: word.rstrip(".,"))
        .filter(lambda word: word.isalpha())
    )

    longest_word = words.reduce(
        lambda a, b: max(a, b, key=lambda word: (len(word), word))
    )

    print(f"Longest word: {longest_word}")
    print(f"Number of letters: {len(longest_word)}")
