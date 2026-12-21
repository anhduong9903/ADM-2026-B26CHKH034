
import csv
import json
import math
from common import ROOT, spark_session
from pyspark.sql import functions as F

spark = spark_session("ADM-Lab1-E2")

try:
    df = spark.read.csv(
        str(ROOT / "data/raw/hour.csv"),
        header=True,
        inferSchema=True
    )

    result = (
        df.filter(F.col("workingday") == 1)
        .groupBy("hr")
        .agg(
            F.count("*").alias("observations"),
            F.sum("cnt").alias("total_cnt"),
            F.avg("cnt").alias("avg_cnt")
        )
        .orderBy("hr")
    )

    print("HOURLY BIKE RENTALS ON WORKING DAYS")
    result.show(24, truncate=False)

    rows = result.collect()

    outfile = ROOT / "reports/lab1_e2_results.csv"

    with outfile.open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            "hour", "observations",
            "total_cnt", "avg_cnt"
        ])

        for row in rows:
            writer.writerow([
                row["hr"],
                row["observations"],
                row["total_cnt"],
                row["avg_cnt"]
            ])

    # Independent verification using Python
    check_hours = [8, 17]
    checks = []

    with (ROOT / "data/raw/hour.csv").open(
        encoding="utf-8"
    ) as f:
        raw_data = list(csv.DictReader(f))

    for hour in check_hours:
        values = [
            int(r["cnt"]) for r in raw_data
            if int(r["workingday"]) == 1
            and int(r["hr"]) == hour
        ]

        python_avg = sum(values) / len(values)

        spark_row = next(
            r for r in rows if r["hr"] == hour
        )

        spark_avg = spark_row["avg_cnt"]

        matched = (
            math.isclose(
                python_avg, spark_avg,
                rel_tol=1e-9
            )
            and len(values) == spark_row["observations"]
            and sum(values) == spark_row["total_cnt"]
        )

        checks.append({
            "hour": hour,
            "observations": len(values),
            "total_cnt": sum(values),
            "spark_avg": spark_avg,
            "python_avg": python_avg,
            "matched": matched
        })

        print(f"Hour {hour}:")
        print(f"Spark average: {spark_avg:.6f}")
        print(f"Python average: {python_avg:.6f}")
        print(f"Verification: {matched}")

        assert matched

    verify_file = ROOT / "reports/lab1_e2_verify.json"

    verify_file.write_text(
        json.dumps(checks, indent=2),
        encoding="utf-8"
    )

    print("E2 completed successfully.")

finally:
    spark.stop()
