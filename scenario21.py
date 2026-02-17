# SCENARIO 21: Menu Item Popularity Decay Analysis
# Analyze item popularity trends with time decay

item_popularity = orders \
    .select(explode("items").alias("item"), "order_timestamp") \
    .withColumn("days_ago", 
                datediff(current_date(), to_date("order_timestamp"))) \
    .withColumn("decay_factor",
                exp(-col("days_ago") / 30)) \  # Exponential decay over 30 days
    .groupBy("item.item_id") \
    .agg(
        sum(col("item.quantity") * col("decay_factor")).alias("weighted_popularity"),
        avg("item.unit_price").alias("avg_price"),
        count("*").alias("raw_order_count")
    ) \
    .withColumn("trend_score",
                col("weighted_popularity") / col("raw_order_count")) \
    .orderBy(col("trend_score").desc())