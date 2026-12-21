
import os
import sys
import time
import json
import statistics
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

ROOT = Path(__file__).resolve().parents[1]
workers = int(sys.argv[1])

os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (
    SparkSession.builder
    .appName("ADM-Lab1-E1")
    .master(f"local[{workers}]")
    .config("spark.sql.shuffle.partitions", "4")
    .config("spark.default.parallelism", "2")
    .config("spark.driver.memory", "2g")
    .config("spark.sql.session.timeZone", "UTC")
    .getOrCreate()
)

try:
    df = spark.range(
        0, 1000000, numPartitions=2
    ).withColumn("group_id", F.col("id") % 10)

    def workload():
        return df.groupBy("group_id").count().collect()

    workload()

    times = []

    for i in range(3):
        start = time.perf_counter()
        result = workload()
        elapsed = time.perf_counter() - start

        assert len(result) == 10
        assert all(row["count"] == 100000 for row in result)

        times.append(elapsed)
        print(f"Run {i+1}: {elapsed:.6f} seconds")

    report = {
        "master": spark.sparkContext.master,
        "rows": 1000000,
        "partitions": df.rdd.getNumPartitions(),
        "times_seconds": times,
        "median_seconds": statistics.median(times)
    }

    outfile = ROOT / "reports" / f"lab1_e1_local{workers}.json"

    outfile.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=2))

finally:
    spark.stop()
