# SCENARIO 16: Promotion Abuse Detection
# Detect users abusing promotions

promo_abuse = orders.alias("o") \
    .filter(size("promo_applied") > 0) \
    .select("user_id", "order_id", "promo_applied", "order_timestamp") \
    .withColumn("promo", explode("promo_applied")) \
    .join(promotions.alias("p"), col("promo") == col("p.promo_code")) \
    .groupBy("user_id", "promo") \
    .agg(
        count("order_id").alias("usage_count"),
        min("order_timestamp").alias("first_use"),
        max("order_timestamp").alias("last_use"),
        collect_list("order_id").alias("orders_used")
    ) \
    .join(promotions.alias("p"), col("promo") == col("p.promo_code")) \
    .filter(
        (col("usage_count") > col("p.usage_limit_per_user")) |
        (datediff(col("last_use"), col("first_use")) < 1) & (col("usage_count") > 3)
    ) \
    .withColumn("abuse_score", 
                col("usage_count") / col("p.usage_limit_per_user") * 10)