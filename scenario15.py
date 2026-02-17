# SCENARIO 15: Restaurant Performance Dashboard with Multiple KPIs
# Comprehensive restaurant performance metrics

restaurant_performance = orders.alias("o") \
    .join(ratings.alias("r"), col("o.order_id") == col("r.order_id"), "left") \
    .join(payments.alias("p"), col("o.order_id") == col("p.order_id")) \
    .groupBy(col("o.restaurant_id")) \
    .agg(
        countDistinct("o.user_id").alias("unique_customers"),
        count("o.order_id").alias("total_orders"),
        sum("o.total_amount").alias("revenue"),
        avg("o.total_amount").alias("avg_order_value"),
        avg(when(col("r.entity_type") == "RESTAURANT", col("r.rating"))).alias("avg_rating"),
        sum(when(col("p.status") == "FAILED", 1).otherwise(0)).alias("failed_payments"),
        sum(when(col("o.order_status") == "CANCELLED", 1).otherwise(0)).alias("cancelled_orders"),
        approx_count_distinct("o.order_timestamp").alias("active_days")
    ) \
    .withColumn("conversion_rate", 
                col("total_orders") / col("unique_customers")) \
    .withColumn("cancellation_rate",
                col("cancelled_orders") / col("total_orders"))