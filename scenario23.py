# SCENARIO 23: Restaurant Kitchen Capacity Planning
# Analyze kitchen throughput and capacity

kitchen_analysis = orders.alias("o") \
    .filter(col("order_status").isin(["PREPARING", "READY", "COMPLETED"])) \
    .withColumn("prep_time_minutes",
                unix_timestamp(col("status_history")[1]["timestamp"]) -
                unix_timestamp(col("status_history")[0]["timestamp"])) \
    .withColumn("order_hour", hour("order_timestamp")) \
    .withColumn("day_of_week", date_format("order_timestamp", "E")) \
    .groupBy("restaurant_id", "order_hour", "day_of_week") \
    .agg(
        count("order_id").alias("orders_per_hour"),
        avg("prep_time_minutes").alias("avg_prep_time"),
        percentile_approx("prep_time_minutes", 0.95).alias("p95_prep_time"),
        sum("total_amount").alias("revenue_per_hour")
    ) \
    .withColumn("capacity_utilization",
                col("orders_per_hour") / 
                get_kitchen_capacity_udf("restaurant_id", "order_hour"))