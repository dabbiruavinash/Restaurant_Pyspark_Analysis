# SCENARIO 22: Payment Gateway Failover and Retry Logic
# Smart payment routing based on success rates

payment_routing = payments.alias("p") \
    .groupBy("payment_provider", "payment_method") \
    .agg(
        count("*").alias("total_transactions"),
        sum(when(col("status") == "SUCCESS", 1).otherwise(0)).alias("success_count"),
        avg(when(col("status") == "SUCCESS", 
                 col("processing_time"))).alias("avg_success_time")
    ) \
    .withColumn("success_rate", 
                col("success_count") / col("total_transactions")) \
    .withColumn("reliability_score",
                col("success_rate") * 
                when(col("avg_success_time") < 5, 1.2)
                .when(col("avg_success_time") < 10, 1.0)
                .otherwise(0.8)) \
    .withColumn("priority",
                row_number().over(
                    Window.partitionBy("payment_method")
                          .orderBy(col("reliability_score").desc())
                ))