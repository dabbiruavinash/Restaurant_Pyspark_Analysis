# SCENARIO 28: Restaurant Churn Prediction Indicators
# Identify restaurants at risk of churning

restaurant_health = orders.alias("o") \
    .join(ratings.alias("r"), col("o.order_id") == col("r.order_id"), "left") \
    .groupBy("o.restaurant_id", 
             window("o.order_timestamp", "7 days").alias("week")) \
    .agg(
        count("o.order_id").alias("weekly_orders"),
        avg("o.total_amount").alias("weekly_avg_value"),
        avg(when(col("r.entity_type") == "RESTAURANT", col("r.rating"))).alias("weekly_rating"),
        countDistinct("o.user_id").alias("weekly_unique_customers")
    ) \
    .withColumn("prev_week_orders",
                lag("weekly_orders").over(
                    Window.partitionBy("restaurant_id").orderBy("week"))) \
    .withColumn("order_decline", 
                (col("prev_week_orders") - col("weekly_orders")) / 
                col("prev_week_orders")) \
    .withColumn("churn_risk_score",
                (col("order_decline") * 0.5) +
                (when(col("weekly_rating") < 3.5, 0.3).otherwise(0)) +
                (when(col("weekly_unique_customers") < 
                     lag("weekly_unique_customers").over(
                         Window.partitionBy("restaurant_id").orderBy("week")) * 0.7, 0.2)
                 .otherwise(0))) \
    .filter(col("churn_risk_score") > 0.6)