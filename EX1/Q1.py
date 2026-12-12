#code changed in spark-word-count.py:

             .reduceByKey(lambda a, b: a + b, numPartitions=5 ) \
