import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: count_words_in_line.py <s3_bucket_or_path>", file=sys.stderr)
        sys.exit(1)

    conf = SparkConf().setAppName("count_words_in_line")
    sc = SparkContext(conf=conf)
    sc.setLogLevel("WARN")

    lines = sc.textFile("s3a://" + sys.argv[1])
    lines_with_counts = lines.map(lambda line: (len(line.split()), line))

    word_count, line = lines_with_counts.reduce(max)

    print(f"Maximum words in a line: {word_count}")
    print(f"Line: {line}")
