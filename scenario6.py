# SCENARIO 6: Fraud Detection in Orders
# Detect fraudulent orders based on patterns

fraud_indicators = orders.alias("o") \
    .join(payments.alias("p"), col("o.order_id") == col("p.order_id")) \
    .groupBy(col("o.user_id"), col("o.order_source")) \
    .agg(
        count("o.order_id").alias("order_count"),
        sum("o.total_amount").alias("total_spent"),
        collect_list("p.status").alias("payment_statuses"),
        collect_list("o.order_timestamp").alias("order_timestamps")) \
    .withColumn("fraud_score", 
                when(col("order_count") > 10, col("order_count") * 2)
                .when(array_contains(col("payment_statuses"), "FAILED"), 5)
                .when(size(col("order_timestamps")) > 5, 
                      expr("transform(order_timestamps, (x,i) -> unix_timestamp(x) - unix_timestamp(order_timestamps[i-1]))")) \
                .otherwise(0)) \
    .filter(col("fraud_score") > 20)