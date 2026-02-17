# SCENARIO 19: Customer Lifetime Value Prediction
# Calculate CLV based on order patterns and demographics

customer_value = orders.alias("o") \
    .join(payments.alias("p"), col("o.order_id") == col("p.order_id")) \
    .groupBy("o.user_id") \
    .agg(
        min("o.order_timestamp").alias("first_order"),
        max("o.order_timestamp").alias("last_order"),
        count("o.order_id").alias("total_orders"),
        sum("o.total_amount").alias("total_spent"),
        avg("o.total_amount").alias("avg_order_value"),
        collect_set("p.payment_method").alias("payment_methods")
    ) \
    .withColumn("customer_tenure_days", 
                datediff(col("last_order"), col("first_order"))) \
    .withColumn("order_frequency",
                col("total_orders") / when(col("customer_tenure_days") == 0, 
                                           1).otherwise(col("customer_tenure_days"))) \
    .withColumn("clv_score",
                (col("avg_order_value") * col("order_frequency") * 365) * 
                when(col("customer_tenure_days") > 180, 1.5)
                .when(col("customer_tenure_days") > 90, 1.2)
                .otherwise(1.0))